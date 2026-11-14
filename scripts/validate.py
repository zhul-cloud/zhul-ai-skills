"""Validate registered skills with the Python standard library."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def validate():
    data = json.loads((ROOT / "registry/skills.json").read_text(encoding="utf-8"))
    skills = data["skills"]
    names = {s["name"] for s in skills}
    assert len(names) == len(skills), "Duplicate skill names"
    graph = {}
    allowed = {"core": {"core"}, "meta": {"core", "meta"}, "domain": {"core", "domain"}, "enterprise": {"core", "domain", "enterprise"}}
    layers = allowed
    by_name = {s["name"]: s for s in skills}
    registered = set()
    for s in skills:
        name = s["name"]
        assert len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), name
        assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", s["version"]), name
        assert s["status"] in {"draft", "verified", "deprecated"}, name
        assert s["layer"] in layers, name
        p = (ROOT / s["path"]).resolve()
        assert p.is_relative_to(ROOT / "skills" / s["layer"]), name
        assert p.name == "SKILL.md" and p.parent.name == name, name
        registered.add(p)
        content = p.read_text(encoding="utf-8")
        parts = content.split("---", 2)
        assert len(parts) == 3 and not parts[0].strip(), name
        assert re.search(r"^name: " + re.escape(name) + r"$", parts[1], re.M), name
        desc = re.search(r"^description: (\S.*)$", parts[1], re.M)
        assert desc and len(desc.group(1)) <= 1024, name
        assert parts[2].strip(), name
        assert (p.parent / "tests/cases.md").is_file(), name
        graph[name] = s["dependencies"]
        for dep in graph[name]:
            assert dep in names, (name, dep)
            assert by_name[dep]["layer"] in allowed[s["layer"]], (name, dep)
    assert registered == {p.resolve() for p in (ROOT / "skills").rglob("SKILL.md")}, "Unregistered skill"
    visiting, done = set(), set()
    def visit(name):
        assert name not in visiting, f"Cycle: {name}"
        if name in done:
            return
        visiting.add(name)
        for dep in graph[name]:
            visit(dep)
        visiting.remove(name)
        done.add(name)
    for name in names:
        visit(name)
    print(f"Validated {len(skills)} registered skills (static checks only).")

if __name__ == "__main__":
    validate()
