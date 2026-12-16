"""Decide which CI matrix jobs a change needs.

Input: changed file paths on stdin, one per line (as printed by
`git diff --name-only`), and `--event <GitHub event name>`. Output: a JSON
list of `{"os": ..., "python": ...}` matrix entries on stdout; `[]` means the
light job alone is enough. No file, network or Git access; no side effects.

In a private repository GitHub bills every job by the started minute and Windows at
a higher per-minute rate than Linux, so the saving comes from starting fewer jobs, not
from running fewer tests inside one. Develop and main always run everything as the
post-merge safety net.
"""
import argparse
import json
import sys

LINUX_PRIMARY = {"os": "ubuntu-latest", "python": "3.12"}
LINUX_SECONDARY = {"os": "ubuntu-latest", "python": "3.13"}
WINDOWS = {"os": "windows-latest", "python": "3.13"}
FULL = [LINUX_PRIMARY, LINUX_SECONDARY, WINDOWS]

# Documentation that code reads, packages into installable entries or pins by
# Git blob. A change here can break behavior, so it is never narrative.
# scripts/tests/test_ci_change_scope.py fails when code or a pin manifest starts
# referencing a documentation path that is missing from this set.
RUNTIME_DOCS = frozenset({
    "docs/capability-permission-model.md",
    "docs/human-communication-standard.md",
    "docs/skill-lifecycle.md",
    "research/analyses/sales-conversation-002.md",
})
ROOT_NARRATIVE = frozenset({"CHANGELOG.md", "README.md", ".github/ENGINEERING.md"})
NARRATIVE_DIRS = ("docs/", "context/", "research/")
# Text assets whose bytes are identical on every platform (.gitattributes pins
# LF) and that no platform-specific code path interprets differently.
CONTENT_SUFFIXES = (".md", ".json", ".svg")


def narrative(path):
    """True only for documentation that no code path reads."""
    if path in ROOT_NARRATIVE:
        return True
    if path in RUNTIME_DOCS or not path.startswith(NARRATIVE_DIRS):
        return False
    return path.endswith(".md") or path.startswith("docs/assets/")


def content_only(path):
    """True for skills, instructions, knowledge, cases and manifests.

    Everything else (Python, shell, requirements, Git and CI configuration,
    unknown file types) can behave differently on Windows.
    """
    return path.endswith(CONTENT_SUFFIXES) and not path.startswith(".github/")


def level(paths):
    """`none`, `linux` or `all`; an empty or unreadable list is unknown: `all`."""
    paths = [p.strip() for p in paths if p.strip()]
    if not paths:
        return "all"
    if all(narrative(p) for p in paths):
        return "none"
    if all(narrative(p) or content_only(p) for p in paths):
        return "linux"
    return "all"


def plan(paths, event):
    """Matrix entries for one run. Only pull requests are ever reduced."""
    if event != "pull_request":
        return list(FULL)
    decided = level(paths)
    if decided == "none":
        return []
    if decided == "linux":
        return [LINUX_PRIMARY]
    # The second Linux Python version waits for the develop or main run; Windows covers 3.13.
    return [LINUX_PRIMARY, WINDOWS]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--event", required=True)
    args = parser.parse_args()
    print(json.dumps(plan(sys.stdin.read().splitlines(), args.event), separators=(",", ":")))
