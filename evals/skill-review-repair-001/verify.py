"""Read-only static audit for SR-001; no model, installation, network or CI."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def need(ok, reason):
    if not ok:
        raise SystemExit(reason)


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def main():
    manifest = json.loads((HERE / "candidate-manifest.json").read_text(encoding="utf-8"))
    registry = json.loads((ROOT / "registry/skills.json").read_text(encoding="utf-8"))["skills"]
    rows = manifest["entries"]
    regressions = manifest["registered_regressions"]
    regression_names = {r["name"] for r in regressions}
    originals = {r["name"]: r for r in registry}
    names = {r["name"] for r in rows}
    need(len(originals) == 38 and len(rows) == len(names) == 16 and names <= originals.keys(), "registry/candidate counts")
    need(len(regressions) == len(regression_names) == 3 and names.isdisjoint(regression_names) and regression_names <= originals.keys(), "registered regression scope")
    need({p.relative_to(ROOT).as_posix() for p in (HERE / "candidates").rglob("SKILL.md")} == {r["candidate_path"] for r in rows}, "candidate disk/manifest set")
    need({f for r in rows + regressions for f in r["findings"]} == {"H01", "M01", "M02", "M03", "M04", "L01", "L02", "L03"}, "finding scope")
    def fixed_blob(path):
        result = subprocess.run(["git", "rev-parse", manifest["baseline_commit"] + ":" + path], cwd=ROOT, capture_output=True, text=True)
        need(result.returncode == 0, "missing fixed baseline: " + path)
        return result.stdout.strip()

    need(blob(ROOT / "registry/skills.json") == fixed_blob("registry/skills.json"), "fixed registry bytes")
    for r in regressions:
        need(r["target_kind"] == "registered-regression" and not any("candidate" in k for k in r), r["name"] + ": no candidate")
        registered = originals[r["name"]]
        need(registered["path"] == r["registered_path"] and registered["version"] == r["registered_version"], r["name"] + ": registered binding")
        need(blob(ROOT / r["registered_path"]) == fixed_blob(r["registered_path"]) == r["registered_blob"], r["name"] + ": registered bytes")
    for r in rows:
        old, new = ROOT / r["baseline_path"], ROOT / r["candidate_path"]
        need(old.is_file() and new.is_file() and new.resolve().is_relative_to(HERE / "candidates"), r["name"] + ": path")
        need(originals[r["name"]]["path"] == r["baseline_path"] and originals[r["name"]]["version"] == r["baseline_version"], r["name"] + ": registry binding")
        need(blob(old) == fixed_blob(r["baseline_path"]) == r["baseline_blob"] and blob(new) == r["candidate_blob"] and blob(old) != blob(new), r["name"] + ": bytes")
        need(new.read_text(encoding="utf-8").startswith("---\nname: " + r["name"] + "\n"), r["name"] + ": frontmatter")
        need(re.fullmatch(r"\d+\.\d+\.\d+", r["candidate_version"]) is not None and tuple(map(int, r["candidate_version"].split("."))) > tuple(map(int, r["baseline_version"].split("."))), r["name"] + ": version")
        need((new.parent / "README.md").is_file() and r["original_test_paths"] and all((ROOT / p).is_file() for p in r["original_test_paths"]), r["name"] + ": docs/tests")
        for resource in r["supporting_resources"]:
            need(blob(ROOT / resource["path"]) == resource["blob"], r["name"] + ": resource bytes")
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
    rubric = json.loads((HERE / "rubric.json").read_text(encoding="utf-8"))["criteria"]
    need(len(cases) == len(rubric) == len({x["id"] for x in cases}) == len({x["id"] for x in rubric}) == 58 and {x["id"] for x in cases} == {x["id"] for x in rubric}, "case/rubric mapping")
    need({x["skill"] for x in cases} == names | regression_names and all(sum(x["skill"] == n for x in cases) >= 2 for n in names | regression_names), "case coverage")
    need(all(x["target_kind"] == ("registered-regression" if x["skill"] in regression_names else "candidate-comparison") for x in cases), "case target kind / no candidate for registered regressions")
    need(sum(x["target_kind"] == "candidate-comparison" for x in cases) == 50 and sum(x["target_kind"] == "registered-regression" for x in cases) == 8, "case cohorts")
    supplemental = [f"DCH{i:02}" for i in range(1, 9)] + [f"{prefix}{i:02}" for prefix in ("SCM", "SDM") for i in range(1, 5)]
    sources = [source for x in cases for source in x["source_case_ids"]]
    need(all(sources.count(source) == 1 for source in supplemental), "16 supplemental cases must each map once")
    old_blob = "941415bca8304530568417925e1477c5e7b5e329"
    result = subprocess.run(["git", "rev-parse", "fbc449f29b83f37ccbf9bb151237474ed57d00f8:skills/domain/sales-conversation/SKILL.md"], cwd=ROOT, capture_output=True, text=True)
    need(result.returncode == 0 and result.stdout.strip() == old_blob, "M01 history missing or mismatched; use complete trusted checkout")
    for p in ("skills/domain/sales-conversation/tests/relationship-cases.md", "research/analyses/sales-conversation-002.md"):
        need(old_blob in (ROOT / p).read_text(encoding="utf-8"), "M01 unresolved: " + p)
    print(f"SR-001 static audit: {len(rows)} candidates, {len(regressions)} registered regressions (no candidates), {len(cases)} cases, all 8 findings mapped; behavior NOT RUN")


if __name__ == "__main__":
    main()
