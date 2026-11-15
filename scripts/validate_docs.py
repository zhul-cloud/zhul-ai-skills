"""Offline lightweight README and Markdown link checks (not a full parser)."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("knowledge/worldview/README.md", "evals/worldview-001/README.md", "knowledge/README.md", "knowledge/sales/README.md", "knowledge/sales/frameworks/README.md", "knowledge/sales/playbooks/README.md", "knowledge/sales/cases/README.md", "hosts/workbuddy/README.md", "distribution/README.md", "distribution/tests/README.md", "hosts/claude-code/README.md", "hosts/codex/README.md", "hosts/tests/README.md", "hosts/README.md", "hosts/chatgpt/README.md", "hosts/chatgpt/tests/README.md", "applications/README.md", "applications/customer-due-diligence/README.md", "applications/knowledge-assistant/README.md", "applications/content-assistant/README.md", "evals/content-products-001/README.md", "evals/knowledge-assistant-001/README.md", "applications/tests/README.md", "workflows/README.md", "workflows/customer-due-diligence/README.md", "workflows/customer-due-diligence/tests/README.md", "inputs/README.md", "inputs/customer-due-diligence/README.md", "inputs/customer-due-diligence/tests/README.md", "outputs/README.md", "outputs/customer-due-diligence/README.md", "outputs/customer-due-diligence/tests/README.md", "README.md", "skills/README.md", "skills/core/README.md",
    "skills/domain/README.md", "skills/enterprise/README.md", "skills/meta/README.md",
    "docs/README.md", "docs/adr/README.md", "research/README.md",
    "research/analyses/README.md", "research/distillations/README.md",
    "research/evaluations/README.md", "evals/README.md", "evals/datasets/README.md",
    "evals/native-pilot/README.md", "evals/benchmarks/README.md",
    "runtime/README.md", "registry/README.md", "profiles/README.md",
    "profiles/enterprise/README.md", "profiles/enterprise/fouwell/README.md",
    "templates/README.md", "scripts/README.md", ".github/ENGINEERING.md")
LINK = re.compile(r"(?<!\\)\[[^\]\n]+\]\(([^\s()]+)\)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")

def inspect_markdown(path, root):
    errors = []
    fence = None
    mermaid = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = FENCE.match(line)
        if match:
            token, tail = match.groups()
            if fence is None:
                fence = token
                mermaid = tail.strip().split()[:1] == ["mermaid"]
            elif token[0] == fence[0] and len(token) >= len(fence) and not tail.strip():
                fence = None
                mermaid = False
            continue
        if fence is not None:
            continue
        line = re.sub(r"`+[^`]*`+", "", line)
        for match in LINK.finditer(line):
            target = match.group(1)
            try:
                parsed = urlsplit(target)
            except ValueError:
                continue
            if parsed.scheme or parsed.netloc or target.startswith("/") or not parsed.path:
                continue
            dest = (path.parent / unquote(parsed.path)).resolve()
            if not dest.is_relative_to(root.resolve()) or not dest.exists():
                errors.append(f"{path.relative_to(root)}:{number}: invalid local link {target}")
    if mermaid:
        errors.append(f"{path.relative_to(root)}: unclosed Mermaid fence")
    return errors

def validate_homepage(root):
    directory = root / ".github"
    return [".github/" + p.name + ": shadows root project README"
            for p in directory.iterdir()
            if p.name.lower() == "readme" or p.name.lower().startswith("readme.")] if directory.is_dir() else []

def validate(root=ROOT):
    errors = validate_homepage(root)
    registry = json.loads((root / "registry/skills.json").read_text(encoding="utf-8"))
    required = set(REQUIRED)
    required.update(str(Path(s["path"]).parent / "README.md") for s in registry["skills"])
    for name in sorted(required):
        path = root / name
        if not path.is_file():
            errors.append(f"{name}: missing README")
        elif not re.search(r"^#\s+\S", path.read_text(encoding="utf-8"), re.M):
            errors.append(f"{name}: missing H1")
        elif not any(line.strip() and not line.lstrip().startswith("#") for line in path.read_text(encoding="utf-8").splitlines()):
            errors.append(f"{name}: missing body")
    for name in sorted(required):
        path = root / name
        if path.is_file():
            errors.extend(inspect_markdown(path, root))
    return errors

if __name__ == "__main__":
    problems = validate()
    for problem in problems:
        print(problem)
    if problems:
        raise SystemExit(1)
    print("Required README files and supported local links validated (static checks only).")
