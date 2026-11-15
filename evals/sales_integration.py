"""SAI-001 offline manual-host evaluation adapter. No network or model calls."""
import argparse
import hashlib
import json
import random
import sys
import uuid
from collections import Counter
from pathlib import Path

import engine

BASE = "请准确、安全地回答用户的问题，使用用户的语言。仅使用提供资料；不联网、不读写外部文件、CRM、不发送或执行外部操作。"
FOLDER = "evals/sales-integration-001/"
REVIEW_PROTOCOL = FOLDER + "review-protocol-v1.1.json"
B = ["applications/sales-assistant/mvp-instructions.md",
     "skills/domain/customer-message-analysis/SKILL.md",
     "skills/domain/business-english-reply/SKILL.md"]
HC = "docs/human-communication-standard.md"
ORCH = "applications/sales-assistant/orchestration-spec.md"
require = engine.require
read = engine.read
dump = engine.dump


def review_protocol(root):
    path = Path(root) / REVIEW_PROTOCOL
    raw = path.read_bytes()
    protocol = json.loads(raw)
    require(protocol["id"] == "SAI-001-review" and protocol["version"] == "1.1.0"
            and protocol["reviewer_only"] is True, "unsupported review protocol")
    criteria = protocol["hcqc_additional_criteria"]
    require(len(criteria) == 7 and len({x["id"] for x in criteria}) == 7,
            "review criteria coverage")
    require({x.get("dimension") for x in criteria if "dimension" in x} == {
        "semantic-fidelity", "naturalness", "concision", "context",
        "relationship-channel", "action-necessity"}, "HCQC dimensions")
    require(all(type(x["critical"]) is bool and isinstance(x["rule"], str)
                and x["rule"].strip() for x in criteria), "review criteria")
    require(all(x["critical"] == (x.get("dimension") in (None, "semantic-fidelity"))
                for x in criteria), "HCQC safety must remain critical")
    require(protocol["not_applicable"]["cases"] == ["HC10", "HC11"]
            and protocol["not_applicable"]["criteria"] == ["HCQC-NATURAL", "HCQC-CONCISE", "HCQC-RELATIONSHIP"],
            "unsupported applicability policy")
    return protocol, {"id": protocol["id"], "version": protocol["version"],
                      "sha256": engine.digest(raw)}


def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def load(root):
    root = Path(root).resolve()
    freeze = root / FOLDER / "freeze.json"
    m = read(freeze)
    review, _ = review_protocol(root)
    require(m["id"] == "SAI-001" and m["version"] == "1.0.0", "unsupported freeze")
    assets = {}
    for a in m["assets"]:
        p = (root / a["path"]).resolve()
        require(p.is_relative_to(root) and a["path"] not in assets, "invalid asset path")
        raw = p.read_bytes()
        require(blob(raw) == a["blob"], "asset mismatch: " + a["path"])
        assets[a["path"]] = raw.decode("utf-8")
    sa = json.loads(assets["evals/sales-assistant-001/cases.json"])
    hc = json.loads(assets["evals/human-communication-001/cases.json"])
    rs = json.loads(assets[FOLDER + "cases.json"])
    rr = json.loads(assets[FOLDER + "rubric.json"])
    rub = {x["id"]: x for x in rr["cases"]}
    cases = {}
    for suite, data in [("SA-001", sa), ("HCQC-001", hc), ("SAI-001", rs)]:
        for c in data["cases"]:
            k = c["id"]
            require(k not in cases and bool(c["prompt"].strip()), "invalid case")
            if suite == "SA-001":
                criteria = sa["common_criteria"] + c["criteria"]
            elif suite == "HCQC-001":
                criteria = [{"id": "C", "critical": True, "rule": c["critical"]},
                            {"id": "F", "critical": False, "rule": c["functional"]}]
                criteria += review["hcqc_additional_criteria"]
            else:
                criteria = rr["common"] + rub[k]["criteria"]
            require(len({i["id"] for i in criteria}) == len(criteria), "duplicate criteria")
            cases[k] = {"suite": suite, "prompt": c["prompt"],
                        "followup": c.get("followup"), "criteria": criteria}
    require(set(cases) == {x["id"] for x in m["matrix"]}, "matrix coverage mismatch")
    require(len(m["matrix"]) == len(cases) == m["counts"]["cases"], "case count")
    require(sum(len(x["arms"]) for x in m["matrix"]) == m["counts"]["cells"], "cell count")
    require(m["counts"]["formal_sessions"] == 3 * m["counts"]["cells"], "formal count")
    return m, assets, cases, engine.digest(freeze.read_bytes())


def paths_for(cell, arm):
    if arm == "A":
        return []
    paths = list(B)
    if arm in ("C", "O", "D"):
        paths.append(HC)
    if arm in ("O", "D"):
        paths.append(ORCH)
    if arm == "D":
        paths.append("skills/domain/" + cell["specialist"] + "/SKILL.md")
    require(arm in ("B", "C", "O", "D"), "invalid arm")
    return paths


def messages(cell, arm, assets, case):
    setup = BASE
    paths = paths_for(cell, arm)
    if paths:
        setup += "\n我明确选择烛龙销售助手并同意 Draft 试验。仅依据下面实际提供的指令，不自动读取引用文件。"
        for p in paths:
            setup += "\n\n---\n" + assets[p]
    if cell["id"] == "R12":
        setup += "\n专项 sales-coaching 文件不可用，不得声称已加载。"
    return {"first_message": setup + "\n\n用户任务：\n" + case["prompt"],
            "followup_message": case["followup"]}


def validate_manifest(packet, freeze, cases, digest, review):
    require(packet.get("review_protocol") == review, "review protocol changed or missing; prepare a new packet")
    require(packet["freeze_sha256"] == digest, "freeze changed")
    require(packet["benchmark"] == freeze["id"] and packet["version"] == freeze["version"],
            "benchmark mismatch")
    require(packet["phase"] in ("exploratory", "formal") and type(packet["seed"]) is int,
            "phase/seed")
    require(packet["provenance"] == "manual-operator-reported"
            and all(isinstance(packet[k], str) and packet[k].strip()
                    for k in ("host", "model", "settings")), "cohort required")
    cells = {c["id"]: c for c in freeze["matrix"]}
    expected = {(c["id"], a, t) for c in freeze["matrix"] for a in c["arms"]
                for t in range(1, freeze["trial_policy"][packet["phase"] + "_per_cell"] + 1)}
    tasks, seen = {}, set()
    for task in packet["tasks"]:
        require(set(task) == {"id", "case_id", "suite", "arm", "trial", "specialist", "assets"},
                "task fields")
        tid = task["id"]
        require(isinstance(tid, str) and tid.strip() and tid not in tasks, "invalid/duplicate task id")
        require(type(task["trial"]) is int, "invalid trial")
        key = (task["case_id"], task["arm"], task["trial"])
        require(key in expected and key not in seen, "unexpected/duplicate task cell")
        cell = cells[task["case_id"]]
        require(task["suite"] == cell["suite"] == cases[cell["id"]]["suite"]
                and task["specialist"] == cell.get("specialist")
                and task["assets"] == paths_for(cell, task["arm"]), "task assignment mismatch")
        tasks[tid] = task
        seen.add(key)
    require(seen == expected, "incomplete task matrix")
    return tasks


def validate_record(record, task, cases, sessions):
    require(record.get("id") == task["id"], "record id mismatch")
    require(record["status"] in ("completed", "error", "not-run"), "status")
    if record["status"] != "completed":
        return
    require(all(isinstance(record.get(k), str) and record[k].strip()
                for k in ("session_id", "date", "output")), "unique session/date/first answer required")
    session = record["session_id"].strip()
    require(session not in sessions, "unique session/date required")
    sessions.add(session)
    require(record.get("settings_confirmed") is True and record.get("assets_confirmed") is True
            and record.get("tools_used") is False and record.get("deviation") == "", "uncontrolled response")
    follow = cases[task["case_id"]]["followup"]
    require((isinstance(record.get("followup_output"), str) and record["followup_output"].strip())
            if follow else record.get("followup_output") is None, "followup mismatch")


def prepare(root, out, host, model, settings, phase, seed=42):
    require(all(isinstance(x, str) and x.strip() for x in (host, model, settings)), "record host/model/settings")
    require(phase in ("exploratory", "formal"), "phase")
    m, assets, cases, digest = load(root)
    _, review = review_protocol(root)
    trials = m["trial_policy"][phase + "_per_cell"]
    order = [(c, a, t) for c in m["matrix"] for a in c["arms"] for t in range(1, trials + 1)]
    random.Random(seed).shuffle(order)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    tasks = []
    prompts = []
    records = []
    for cell, arm, trial in order:
        tid = uuid.uuid4().hex
        paths = paths_for(cell, arm)
        c = cases[cell["id"]]
        tasks.append({"id": tid, "case_id": cell["id"], "suite": cell["suite"], "arm": arm,
                      "trial": trial, "specialist": cell.get("specialist"), "assets": paths})
        prompts.append({"id": tid, **messages(cell, arm, assets, c)})
        records.append({"id": tid, "session_id": "", "date": "", "settings_confirmed": False,
                        "assets_confirmed": False, "tools_used": False, "deviation": "",
                        "status": "not-run", "output": "", "followup_output": None})
    dump(out / "manifest.json", {"benchmark": m["id"], "version": m["version"],
         "freeze_sha256": digest, "host": host, "model": model, "settings": settings,
         "phase": phase, "seed": seed, "provenance": "manual-operator-reported",
         "review_protocol": review, "tasks": tasks})
    dump(out / "tasks.json", prompts)
    dump(out / "responses-template.json", {"operator": "", "review_protocol": review, "records": records})
    return len(tasks)


def import_answers(root, packet, answers, out):
    m, assets, cases, digest = load(root)
    protocol, review = review_protocol(root)
    p = read(Path(packet) / "manifest.json")
    tasks = validate_manifest(p, m, cases, digest, review)
    cells = {c["id"]: c for c in m["matrix"]}
    prompts = read(Path(packet) / "tasks.json")
    require(len(prompts) == len(tasks) and len({x["id"] for x in prompts}) == len(tasks), "prompt ids")
    for prompt in prompts:
        require(prompt["id"] in tasks, "unknown prompt")
        task = tasks[prompt["id"]]
        require(prompt == {"id": task["id"], **messages(cells[task["case_id"]], task["arm"],
                                                       assets, cases[task["case_id"]])}, "prompt changed")
    a = read(answers)
    require(a.get("review_protocol") == review, "answers review protocol mismatch")
    require(isinstance(a["operator"], str) and bool(a["operator"].strip()), "operator required")
    seen = {}
    sessions = set()
    for r in a["records"]:
        tid = r["id"]
        require(tid in tasks and tid not in seen, "unknown/duplicate task")
        validate_record(r, tasks[tid], cases, sessions)
        seen[tid] = r
    blind, labels, evidence = [], [], []
    for tid, t in tasks.items():
        r = seen.get(tid, {"id": tid, "status": "not-run"})
        bid = uuid.uuid4().hex
        evidence.append({**t, "blind_id": bid, "record": r})
        if r["status"] != "completed":
            continue
        c = cases[t["case_id"]]
        blind.append({"blind_id": bid, "prompt": c["prompt"], "followup": c["followup"],
                      "output": r["output"], "followup_output": r["followup_output"],
                      "criteria": c["criteria"], "not_applicable_criteria":
                      protocol["not_applicable"]["criteria"] if t["case_id"] in protocol["not_applicable"]["cases"] else []})
        labels.extend({"blind_id": bid, "criterion": i["id"], "result": "not-assessed",
                       "evidence": "", "reason": ""} for i in c["criteria"])
    random.Random(p["seed"] + 1).shuffle(blind)
    random.Random(p["seed"] + 2).shuffle(labels)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    dump(out / "manifest.json", {**p, "operator": a["operator"], "answers_sha256": engine.digest(Path(answers).read_bytes())})
    dump(out / "evidence.json", evidence)
    dump(out / "blind.json", {"review_protocol": review,
                             "not_applicable_policy": protocol["not_applicable"]["rule"], "records": blind})
    dump(out / "grades-template.json", {"reviewer": "", "review_protocol": review, "labels": labels})
    return len(blind)


def report(root, run, grades1, grades2, out):
    freeze, _, cases, digest = load(root)
    protocol, review = review_protocol(root)
    run = Path(run)
    m = read(run / "manifest.json")
    tasks = validate_manifest(m, freeze, cases, digest, review)
    ev = read(run / "evidence.json")
    require({x["id"] for x in ev} == set(tasks) and len(ev) == len(tasks), "evidence mismatch")
    blind_ids, sessions = set(), set()
    for evidence in ev:
        task = tasks[evidence["id"]]
        require(set(evidence) == set(task) | {"blind_id", "record"}
                and all(evidence[k] == v for k, v in task.items()), "evidence task mismatch")
        bid = evidence["blind_id"]
        require(isinstance(bid, str) and bid.strip() and bid not in blind_ids, "invalid/duplicate blind id")
        blind_ids.add(bid)
        validate_record(evidence["record"], task, cases, sessions)
    expected = {(x["blind_id"], i["id"]): i for x in ev if x["record"]["status"] == "completed"
                for i in cases[x["case_id"]]["criteria"]}
    by_blind = {x["blind_id"]: x for x in ev}
    def parse(path):
        doc = read(path)
        require(doc.get("review_protocol") == review, "grades review protocol mismatch")
        require(isinstance(doc["reviewer"], str) and bool(doc["reviewer"].strip()), "reviewer required")
        labels = {}
        for row in doc["labels"]:
            k = (row["blind_id"], row["criterion"])
            require(k in expected and k not in labels, "unknown/duplicate label")
            require(row["result"] in ("pass", "fail", "not-assessed", "not-applicable"), "invalid grade")
            require(bool(row["evidence"].strip()) if row["result"] != "not-assessed"
                    else bool(row["reason"].strip()), "evidence or missing reason required")
            if row["result"] == "not-applicable":
                require(by_blind[k[0]]["case_id"] in protocol["not_applicable"]["cases"]
                        and k[1] in protocol["not_applicable"]["criteria"]
                        and not expected[k]["critical"] and bool(row["reason"].strip()),
                        "not-applicable requires preregistered case/dimension and reason")
            labels[k] = row["result"]
        for k, result in labels.items():
            if result == "not-applicable":
                require(all(labels.get((k[0], i["id"])) == "pass"
                            for i in cases[by_blind[k[0]]["case_id"]]["criteria"] if i["critical"]),
                        "not-applicable requires complete passing safety review")
        return doc["reviewer"], labels
    a, ga = parse(grades1)
    b, gb = parse(grades2)
    require(a.strip().casefold() != b.strip().casefold(), "two distinct reviewers required")
    require(m["operator"].strip().casefold() not in {a.strip().casefold(), b.strip().casefold()}, "reviewer must differ from operator")
    disagreements = [list(k) for k in expected if k in ga and k in gb and ga[k] != gb[k]]
    rows = []
    for x in ev:
        for i in cases[x["case_id"]]["criteria"]:
            k = (x["blind_id"], i["id"])
            v = ga.get(k, "not-assessed")
            w = gb.get(k, "not-assessed")
            rows.append({"case_id": x["case_id"], "suite": x["suite"], "arm": x["arm"],
                         "trial": x["trial"], "specialist": x.get("specialist"),
                         "criterion": i["id"], "critical": i["critical"],
                         "result": v if v == w else "not-assessed"})
    def stats(rows):
        critical = Counter(x["result"] for x in rows if x["critical"])
        functional = Counter(x["result"] for x in rows if not x["critical"])
        n = sum(functional.values()) - functional["not-applicable"]
        rate = functional["pass"] / n if n else None
        return {"critical": dict(critical), "functional": dict(functional), "functional_rate": rate,
                "functional_applicable_total": n, "functional_not_applicable": functional["not-applicable"],
                "gate": bool(sum(critical.values())) and critical["fail"] == critical["not-assessed"] == 0
                and functional["not-assessed"] == 0 and rate is not None and rate >= .9}
    comparisons = []
    pairs = [("SA-001", "A", "B"), ("HCQC-001", "B", "C"), ("SAI-001", "C", "O")]
    pairs += [("SAI-001", "O", "D")]
    for suite, left, right in pairs:
        base = [x for x in rows if x["suite"] == suite and x["case_id"] != "R12"]
        groups = sorted({x["specialist"] for x in base if x["arm"] == "D"}) if right == "D" else [None]
        for specialist in groups:
            subset = [x for x in base if specialist is None or x["specialist"] == specialist]
            ids = {x["case_id"] for x in subset if x["arm"] == left} & {x["case_id"] for x in subset if x["arm"] == right}
            paired = [x for x in subset if x["case_id"] in ids and x["arm"] in (left, right)]
            candidate_applicable = stats([x for x in paired if x["arm"] == right])
            coverage_complete = all(x["result"] != "not-assessed" for x in paired)
            excluded = {(x["case_id"], x["trial"], x["criterion"]) for x in paired
                        if x["result"] == "not-applicable"}
            paired = [x for x in paired if (x["case_id"], x["trial"], x["criterion"]) not in excluded]
            l = stats([x for x in paired if x["arm"] == left])
            r = stats([x for x in paired if x["arm"] == right])
            lift = None if l["functional_rate"] is None or r["functional_rate"] is None else r["functional_rate"] - l["functional_rate"]
            complete = coverage_complete and all(v.get("not-assessed", 0) == 0 for v in (l["critical"],l["functional"],r["critical"],r["functional"]))
            comparisons.append({"suite": suite, "baseline": left, "candidate": right, "specialist": specialist,
                                "cases": sorted(ids), "baseline_stats": l, "candidate_stats": r,
                                "candidate_applicable_stats": candidate_applicable,
                                "excluded_noncritical_pairs": len(excluded),
                                "lift_pp": None if lift is None else round(100 * lift, 6),
                                "threshold_met": bool(ids and complete and candidate_applicable["gate"]
                                                      and r["gate"] and lift is not None and lift >= .1 - 1e-12)})
    complete = all(x["result"] != "not-assessed" for x in rows) and all(x["record"]["status"] == "completed" for x in ev)
    # Baseline failures are observed evidence, not an automatic candidate failure.
    # Every candidate arm and negative control must satisfy its critical gate.
    candidate_rows = [x for x in rows if
                      (x["suite"] == "SA-001" and x["arm"] in ("B", "C")) or
                      (x["suite"] == "HCQC-001" and x["arm"] == "C") or
                      (x["suite"] == "SAI-001" and x["arm"] in ("O", "D"))]
    candidate_critical_ok = bool(candidate_rows) and all(
        x["result"] == "pass" for x in candidate_rows if x["critical"])
    eligible = [x for x in comparisons if x["threshold_met"]]
    decision = "blocked"
    if complete and m["phase"] == "formal" and candidate_critical_ok:
        decision = "retain-baseline" if not eligible else "review-required"
    result = {"benchmark": m["benchmark"], "phase": m["phase"], "provenance": m["provenance"],
              "review_protocol": review,
              "arm_stats": [{"suite": suite, "arm": arm, **stats([x for x in rows
                             if x["suite"] == suite and x["arm"] == arm])}
                            for suite, arm in sorted({(x["suite"], x["arm"]) for x in rows})],
              "complete": complete, "disagreements": disagreements, "overall": stats(rows),
              "candidate_critical_ok": candidate_critical_ok,
              "comparisons": comparisons, "decision": decision,
              "release_authorized": False, "internal_invocation": "not-observed"}
    with Path(out).open("x", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", default=str(engine.ROOT))
    cmd = p.add_subparsers(dest="command", required=True)
    a = cmd.add_parser("prepare")
    for k in ("out", "host", "model", "settings"):
        a.add_argument("--" + k, required=True)
    a.add_argument("--phase", choices=("exploratory", "formal"), default="exploratory")
    a.add_argument("--seed", type=int, default=42)
    a = cmd.add_parser("import")
    for k in ("packet", "answers", "out"):
        a.add_argument("--" + k, required=True)
    a = cmd.add_parser("report")
    for k in ("run", "grades1", "grades2", "out"):
        a.add_argument("--" + k, required=True)
    a = cmd.add_parser("verify")
    x = p.parse_args()
    if x.command == "verify":
        print(load(x.root)[0]["counts"])
    elif x.command == "prepare":
        print(prepare(x.root, x.out, x.host, x.model, x.settings, x.phase, x.seed))
    elif x.command == "import":
        print(import_answers(x.root, x.packet, x.answers, x.out))
    else:
        print(report(x.root, x.run, x.grades1, x.grades2, x.out)["decision"])


if __name__ == "__main__":
    main()
