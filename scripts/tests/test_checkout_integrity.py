"""Real local Git checkout and offline entry points; no user Git config or network."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class CheckoutIntegrityTests(unittest.TestCase):
    def test_autocrlf_checkout_preserves_pins_and_entrypoints(self):
        self.assertIsNotNone(shutil.which("git"), "Git is required for checkout regression")
        env = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
               "GIT_TERMINAL_PROMPT": "0", "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
        pins = []
        paths = {".gitattributes", "registry/skills.json", "hosts/chatgpt/native_sales.py",
                 "applications/knowledge-assistant/preview.py",
                 "applications/knowledge-assistant/mvp-instructions.md",
                 "evals/datasets/first-principles.json", "skills/core/first-principles/SKILL.md"}
        for name, key in (("applications/sales-assistant/frozen-assets.json", "assets"),
                          ("evals/sales-integration-001/freeze.json", "assets"),
                          ("applications/knowledge-assistant/asset-pins.json", "skills")):
            paths.add(name)
            rows = json.loads((ROOT / name).read_text(encoding="utf-8"))[key]
            pins.extend(rows)
            paths.update(row["path"] for row in rows)
        paths.update(p.relative_to(ROOT).as_posix() for p in (ROOT / "evals").glob("*.py"))
        paths.update(p.relative_to(ROOT).as_posix() for p in (ROOT / "evals/sales-integration-001").glob("*.json"))
        paths.update(p.relative_to(ROOT).as_posix() for p in (ROOT / "evals/native-pilot").iterdir() if p.is_file())
        with tempfile.TemporaryDirectory(prefix="zhul-checkout-") as tmp:
            base = Path(tmp)
            source = checkout = base / "checkout"
            source.mkdir()
            for name in sorted(paths):
                target = source / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / name).read_bytes())
            binary = b"\x00\r\nsynthetic binary\xff"
            (source / "binary.bin").write_bytes(binary)

            def command(args, cwd=source):
                completed = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True,
                                           encoding="utf-8", timeout=120)
                self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
                return completed.stdout

            command(["git", "init", "--quiet"])
            command(["git", "-c", "core.autocrlf=true", "add", "."])
            command(["git", "-c", "user.name=Offline Test", "-c", "user.email=offline@example.invalid",
                     "-c", "commit.gpgsign=false", "-c", "core.hooksPath=" + str(base / "no-hooks"),
                     "commit", "--quiet", "-m", "Synthetic checkout fixture"])
            # Remove only files created above, then exercise real checkout conversion.
            # A local commit is enough; no remote, clone process or upstream history.
            for name in paths | {"binary.bin"}:
                (checkout / name).unlink()
            command(["git", "-c", "core.autocrlf=true", "checkout", "--force", "HEAD", "--", "."])
            self.assertEqual(command(["git", "-c", "core.autocrlf=true", "config", "--get", "core.autocrlf"]).strip(), "true")
            self.assertEqual((checkout / "binary.bin").read_bytes(), binary)
            for row in pins:
                with self.subTest(pin=row["path"]):
                    data = (checkout / row["path"]).read_bytes()
                    self.assertNotIn(b"\r\n", data)
                    actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
                    self.assertEqual(actual, row["blob"])
            calls = (
                ["evals/sales_integration.py", "verify"],
                ["hosts/chatgpt/native_sales.py", "pack", "--allow-draft", "--out", str(base / "sales.zip")],
                ["hosts/chatgpt/native_sales.py", "verify", "--bundle", str(base / "sales.zip")],
                ["applications/knowledge-assistant/preview.py", "--app", "knowledge-assistant", "--allow-draft",
                 "--intent", "evaluate", "--category", "knowledge", "--source-status", "provided",
                 "--read-scope", "confirmed", "--derive-scope", "confirmed", "--prompt"],
                ["evals/native.py", "phone", "--out", str(base / "phone"), "--model", "offline-fixture", "--effort", "fixture"],
            )
            for args in calls:
                with self.subTest(entrypoint=args[:2]):
                    output = command([sys.executable, *args], cwd=checkout)
                    if args[0].endswith("preview.py"):
                        self.assertIn("name: knowledge-evaluator", output)
            self.assertTrue((base / "sales.zip").is_file())
            manifest = json.loads((base / "phone/manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["expected"], 12)
            self.assertEqual(manifest["host_trigger"], "not-run")
