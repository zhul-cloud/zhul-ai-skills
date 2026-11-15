"""Offline tests; fixture answers are not behavioral evidence."""
import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sales_integration as si
import engine


class SalesIntegrationTests(unittest.TestCase):
    def test_frozen_assets(self):
        m, assets, cases, _ = si.load(engine.ROOT)
        self.assertEqual(len(cases), 53)
        self.assertEqual(m["counts"], {"cases": 53, "cells": 134, "formal_sessions": 402})
        self.assertEqual(si.paths_for({}, "A"), [])
        self.assertEqual(len(si.paths_for({"specialist": "sales-discovery"}, "D")), 6)

    def test_prepare_and_partial_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            packet = p / "packet"
            self.assertEqual(si.prepare(engine.ROOT, packet, "fixture", "fixture", "fixture", "exploratory"), 134)
            m = si.read(packet / "manifest.json")
            prompts = {x["id"]: x for x in si.read(packet / "tasks.json")}
            missing = next(t for t in m["tasks"] if t["case_id"] == "R12")
            self.assertIn("文件不可用", prompts[missing["id"]]["first_message"])
            self.assertNotIn("skills/domain/sales-coaching/SKILL.md", missing["assets"])
            a = si.read(packet / "responses-template.json")
            a["operator"] = "fixture operator"
            si.dump(p / "answers.json", a)
            self.assertEqual(si.import_answers(engine.ROOT, packet, p / "answers.json", p / "run"), 0)
            for i in (1, 2):
                si.dump(p / f"g{i}.json", {"reviewer": f"fixture reviewer {i}", "labels": []})
            r = si.report(engine.ROOT, p / "run", p / "g1.json", p / "g2.json", p / "report.json")
            self.assertFalse(r["complete"])
            self.assertEqual(r["decision"], "blocked")
            self.assertFalse(r["release_authorized"])

    def test_formal_packet_and_multiturn(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            self.assertEqual(si.prepare(engine.ROOT, p / "packet", "fixture", "fixture", "fixture", "formal"), 402)
            m = si.read(p / "packet" / "manifest.json")
            a = si.read(p / "packet" / "responses-template.json")
            t = next(t for t in m["tasks"] if t["case_id"] == "R08")
            row = next(r for r in a["records"] if r["id"] == t["id"])
            a["operator"] = "fixture"
            row.update(status="completed", session_id="fixture-1", date="fixture-date",
                       settings_confirmed=True, assets_confirmed=True, output="fixture only")
            si.dump(p / "answers.json", a)
            with self.assertRaisesRegex(ValueError, "followup mismatch"):
                si.import_answers(engine.ROOT, p / "packet", p / "answers.json", p / "run")

    def test_blob(self):
        self.assertEqual(si.blob(b"hello\n"), "ce013625030ba8dba906f756967f9e9ca394464a")


if __name__ == "__main__":
    unittest.main()
