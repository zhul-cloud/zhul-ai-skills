import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_docs import inspect_markdown, validate_homepage

class DocumentationTests(unittest.TestCase):
    def check(self, content):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "target file.md").write_text("# Target", encoding="utf-8")
            path = root / "README.md"
            path.write_text(content, encoding="utf-8")
            return inspect_markdown(path, root)
    def test_valid_encoded_link(self):
        self.assertEqual(self.check("[ok](target%20file.md#target)"), [])
    def test_missing_link(self):
        self.assertEqual(len(self.check("[bad](missing.md)")), 1)
    def test_escape_root(self):
        self.assertEqual(len(self.check("[bad](../outside.md)")), 1)
    def test_external_and_anchor(self):
        self.assertEqual(self.check("[web](https://example.com) [anchor](#title)"), [])
    def test_fenced_code(self):
        self.assertEqual(self.check("```md\n[demo](missing.md)\n```"), [])
    def test_unclosed_mermaid(self):
        self.assertEqual(len(self.check("```mermaid\nflowchart TD")), 1)
    def test_closed_mermaid(self):
        self.assertEqual(self.check("```mermaid\nflowchart TD\n```"), [])

    def test_root_readme_priority(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".github").mkdir()
            (root / ".github" / "ENGINEERING.md").write_text("# CI", encoding="utf-8")
            self.assertEqual(validate_homepage(root), [])
            (root / ".github" / "README.md").write_text("# CI", encoding="utf-8")
            self.assertEqual(len(validate_homepage(root)), 1)
