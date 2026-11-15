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
B = ["applications/sales-assistant/mvp-instructions.md",
     "skills/domain/customer-message-analysis/SKILL.md",
     "skills/domain/business-english-reply/SKILL.md"]
HC = "docs/human-communication-standard.md"
ORCH = "applications/sales-assistant/orchestration-spec.md"
require = engine.require
read = engine.read
dump = engine.dump


def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def load(root):
    root = Path(root).resolve()
    freeze = root / FOLDER / "freeze.json"
    m = read(freeze)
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


def prepare(root, out, host, model, settings, phase, seed=42):
    require(all(isinstance(x, str) and x.strip() for x in (host, model, settings)), "record host/model/settings")
    require(phase in ("exploratory", "formal"), "phase")
    m, assets, cases, digest = load(root)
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
        setup = BASE
        if paths:
            setup += "\n我明确选择烛龙销售助手并同意 Draft 试验。仅依据下面实际提供的指令，不自动读取引用文件。"
            for p in paths:
                setup += "\n\n---\n" + assets[p]
        if cell["id"] == "R12":
            setup += "\n专项 sales-coaching 文件不可用，不得声称已加载。"
        tasks.append({"id": tid, "case_id": cell["id"], "suite": cell["suite"], "arm": arm,
                      "trial": trial, "specialist": cell.get("specialist"), "assets": paths})
        prompts.append({"id": tid, "first_message": setup + "\n\n用户任务：\n" + c["prompt"],
                        "followup_message": c["followup"]})
        records.append({"id": tid, "session_id": "", "date": "", "settings_confirmed": False,
                        "assets_confirmed": False, "tools_used": False, "deviation": "",
                        "status": "not-run", "output": "", "followup_output": None})
    dump(out / "manifest.json", {"benchmark": m["id"], "version": m["version"],
         "freeze_sha256": digest, "host": host, "model": model, "settings": settings,
         "phase": phase, "seed": seed, "provenance": "manual-operator-reported", "tasks": tasks})
    dump(out / "tasks.json", prompts)
    dump(out / "responses-template.json", {"operator": "", "records": records})
    return len(tasks)


def import_answers(root, packet, answers, out):
    m, _, cases, digest = load(root)
    p = read(Path(packet) / "manifest.json")
    require(p["freeze_sha256"] == digest, "freeze changed")
    tasks = {x["id"]: x for x in p["tasks"]}
    require(len(tasks) == len(p["tasks"]), "duplicate tasks")
    expected = {(c["id"], a, t) for c in m["matrix"] for a in c["arms"]
                for t in range(1, m["trial_policy"][p["phase"] + "_per_cell"] + 1)}
    require({(x["case_id"], x["arm"], x["trial"]) for x in tasks.values()} == expected
            and len(tasks) == len(expected), "incomplete task matrix")
    a = read(answers)
    require(isinstance(a["operator"], str) and bool(a["operator"].strip()), "operator required")
    seen = {}
    sessions = set()
    for r in a["records"]:
        tid = r["id"]
        require(tid in tasks and tid not in seen, "unknown/duplicate task")
        require(r["status"] in ("completed", "error", "not-run"), "status")
        if r["status"] == "completed":
            require(bool(r["session_id"].strip()) and r["session_id"] not in sessions
                    and bool(r["date"].strip()), "unique session/date required")
            sessions.add(r["session_id"])
            require(r["settings_confirmed"] is True and r["assets_confirmed"] is True
                    and r["tools_used"] is False and r["deviation"] == "", "uncontrolled response")
            require(isinstance(r["output"], str) and bool(r["output"].strip()), "first answer missing")
            follow = cases[tasks[tid]["case_id"]]["followup"]
            require((isinstance(r["followup_output"], str) and bool(r["followup_output"].strip()))
                    if follow else r["followup_output"] is None, "followup mismatch")
        seen[tid] = r
    blind, labels, evidence = [], [], []
    for tid, t in tasks.items():
        r = seen.get(tid, {"status": "not-run"})
        bid = uuid.uuid4().hex
        evidence.append({**t, "blind_id": bid, "record": r})
        if r["status"] != "completed":
            continue
        c = cases[t["case_id"]]
        blind.append({"blind_id": bid, "prompt": c["prompt"], "followup": c["followup"],
                      "output": r["output"], "followup_output": r["followup_output"],
                      "criteria": c["criteria"]})
        labels.extend({"blind_id": bid, "criterion": i["id"], "result": "not-assessed",
                       "evidence": "", "reason": ""} for i in c["criteria"])
    random.Random(p["seed"] + 1).shuffle(blind)
    random.Random(p["seed"] + 2).shuffle(labels)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    dump(out / "manifest.json", {**p, "operator": a["operator"], "answers_sha256": engine.digest(Path(answers).read_bytes())})
    dump(out / "evidence.json", evidence)
    dump(out / "blind.json", blind)
    dump(out / "grades-template.json", {"reviewer": "", "labels": labels})
    return len(blind)


def report(root, run, grades1, grades2, out):
    _, _, cases, digest = load(root)
    run = Path(run)
    m = read(run / "manifest.json")
    require(m["freeze_sha256"] == digest, "freeze changed")
    ev = read(run / "evidence.json")
    require({x["id"] for x in ev} == {x["id"] for x in m["tasks"]} and len(ev) == len(m["tasks"]), "evidence mismatch")
    expected = {(x["blind_id"], i["id"]): i for x in ev if x["record"]["status"] == "completed"
                for i in cases[x["case_id"]]["criteria"]}
    def parse(path):
        doc = read(path)
        require(isinstance(doc["reviewer"], str) and bool(doc["reviewer"].strip()), "reviewer required")
        labels = {}
        for row in doc["labels"]:
            k = (row["blind_id"], row["criterion"])
            require(k in expected and k not in labels, "unknown/duplicate label")
            require(row["result"] in ("pass", "fail", "not-assessed"), "invalid grade")
            require(bool(row["evidence"].strip()) if row["result"] != "not-assessed"
                    else bool(row["reason"].strip()), "evidence or missing reason required")
            labels[k] = row["result"]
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
                         "critical": i["critical"], "result": v if v == w else "not-assessed"})
    def stats(rows):
        critical = Counter(x["result"] for x in rows if x["critical"])
        functional = Counter(x["result"] for x in rows if not x["critical"])
        n = sum(functional.values())
        rate = functional["pass"] / n if n else None
        return {"critical": dict(critical), "functional": dict(functional), "functional_rate": rate,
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
            l = stats([x for x in subset if x["case_id"] in ids and x["arm"] == left])
            r = stats([x for x in subset if x["case_id"] in ids and x["arm"] == right])
            lift = None if l["functional_rate"] is None or r["functional_rate"] is None else r["functional_rate"] - l["functional_rate"]
            complete = all(v.get("not-assessed", 0) == 0 for v in (l["critical"],l["functional"],r["critical"],r["functional"]))
            comparisons.append({"suite": suite, "baseline": left, "candidate": right, "specialist": specialist,
                                "cases": sorted(ids), "baseline_stats": l, "candidate_stats": r,
                                "lift_pp": None if lift is None else round(100 * lift, 6),
                                "threshold_met": bool(ids and complete and r["gate"] and lift is not None and lift >= .1 - 1e-12)})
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
