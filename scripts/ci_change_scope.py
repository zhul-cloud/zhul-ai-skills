"""Decide whether a pull request needs the full CI matrix.

Input: changed file paths on stdin, one per line (as printed by
`git diff --name-only`). Output: `true` or `false` on stdout. No file,
network or Git access; no side effects.

Only narrative documentation may skip the matrix. Anything the code reads,
packages or pins is not narrative even when it lives under docs/.
"""
import sys

# Documentation that code reads, packages into installable entries or pins by
# Git blob. A change here can break behavior, so it always runs the matrix.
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


def narrative(path):
    """True only for documentation that no code path reads."""
    if path in ROOT_NARRATIVE:
        return True
    if path in RUNTIME_DOCS or not path.startswith(NARRATIVE_DIRS):
        return False
    return path.endswith(".md") or path.startswith("docs/assets/")


def full_matrix(paths):
    """An empty or unreadable change list is treated as unknown: run everything."""
    paths = [p.strip() for p in paths if p.strip()]
    return not paths or not all(narrative(p) for p in paths)


if __name__ == "__main__":
    print("true" if full_matrix(sys.stdin.read().splitlines()) else "false")
