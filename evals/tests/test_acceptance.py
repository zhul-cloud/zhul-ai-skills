"""Exercise the repository switch without network access or real credentials."""
import argparse
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import engine
import lab


class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.config = self.root / "zhul.config.json"
        override = patch.object(engine, "ROOT", self.root)
        override.start()
        self.addCleanup(override.stop)

    def test_missing_or_malformed_config_is_an_error(self):
        with self.assertRaises(FileNotFoundError):
            engine.acceptance_enabled()
        for raw in ('{', '{}', 'null', '{"acceptance":{"enabled":"false"}}',
                    '{"acceptance":{"enabled":0}}', '{"acceptance":{"enabled":false,"enabled":true}}'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                self.config.write_text(raw, encoding="utf-8")
                engine.acceptance_enabled()

    def test_disabled_skips_both_before_inputs_outputs_or_requests(self):
        engine.dump(self.config, {"acceptance": {"enabled": False}})
        out = self.root / "out"
        request = Mock()
        with patch("builtins.print") as log:
            self.assertEqual(engine.run(argparse.Namespace(mode="live", out=out), request), 0)
            self.assertEqual(lab.judge(None, out, "model", 1, True, request), 0)
        self.assertEqual([json.loads(c.args[0])["acceptance"] for c in log.call_args_list],
                         ["skipped", "skipped"])
        self.assertFalse(out.exists())
        request.assert_not_called()

    def test_toggle_reloads_and_restores_authorization(self):
        engine.dump(self.config, {"acceptance": {"enabled": False}})
        self.assertFalse(engine.acceptance_enabled())
        engine.dump(self.config, {"acceptance": {"enabled": True}})
        self.assertTrue(engine.acceptance_enabled())
        blind = self.root / "blind.json"
        engine.dump(blind, [{"criteria": ["one"]}])
        with self.assertRaisesRegex(ValueError, "explicit API authorization"):
            lab.judge(blind, self.root / "out", "model", 1, False)
