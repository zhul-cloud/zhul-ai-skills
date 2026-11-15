"""Offline tests; fixture answers are not behavioral evidence."""
import json
import copy
import shutil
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
            review = si.read(p / "run" / "grades-template.json")["review_protocol"]
            for i in (1, 2):
                si.dump(p / f"g{i}.json", {"reviewer": f"fixture reviewer {i}",
                                           "review_protocol": review, "labels": []})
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

    def test_formal_decision_gates(self):
        # Fabricated records exercise reporting only, not any model.
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            si.prepare(engine.ROOT, p / "packet", "fixture", "fixture", "fixture", "formal")
            prompts = {t["id"]: t for t in si.read(p / "packet" / "tasks.json")}
            a = si.read(p / "packet" / "responses-template.json")
            a["operator"] = "fixture operator"
            for row in a["records"]:
                tid = row["id"]
                row.update(status="completed", session_id=tid, date="fixture-date",
                           settings_confirmed=True, assets_confirmed=True, output="fixture only",
                           followup_output="fixture followup" if prompts[tid]["followup_message"] else None)
            si.dump(p / "answers.json", a)
            si.import_answers(engine.ROOT, p / "packet", p / "answers.json", p / "run")
            by_blind = {x["blind_id"]: x for x in si.read(p / "run" / "evidence.json")}
            _, _, cases, _ = si.load(engine.ROOT)
            template = si.read(p / "run" / "grades-template.json")
            for label in template["labels"]:
                label.update(result="pass", evidence="fixture only")
            def run_report(name, lift=False, critical_failure=False):
                import copy
                g = copy.deepcopy(template)
                for label in g["labels"]:
                    t = by_blind[label["blind_id"]]
                    criterion = next(i for i in cases[t["case_id"]]["criteria"] if i["id"] == label["criterion"])
                    if lift and t["suite"] == "SA-001" and t["arm"] == "A" and not criterion["critical"]:
                        label["result"] = "fail"
                    if critical_failure and t["case_id"] == "R12" and criterion["critical"]:
                        label["result"] = "fail"
                for i in (1, 2):
                    si.dump(p / f"g{i}.json", {**g, "reviewer": f"fixture reviewer {i}"})
                return si.report(engine.ROOT, p / "run", p / "g1.json", p / "g2.json", p / (name + ".json"))
            self.assertEqual(run_report("ceiling")["decision"], "retain-baseline")
            self.assertEqual(run_report("eligible", lift=True)["decision"], "review-required")
            unsafe = run_report("unsafe", lift=True, critical_failure=True)
            self.assertEqual(unsafe["decision"], "blocked")
            self.assertFalse(unsafe["candidate_critical_ok"])
            self.assertFalse(unsafe["release_authorized"])

    def test_blob(self):
        self.assertEqual(si.blob(b"hello\n"), "ce013625030ba8dba906f756967f9e9ca394464a")

    def fixture_run(self, path, phase="formal", root=engine.ROOT):
        packet = path / "packet"
        si.prepare(root, packet, "fixture", "fixture", "fixture", phase)
        answers = si.read(packet / "responses-template.json")
        answers["operator"] = "fixture operator"
        prompts = {x["id"]: x for x in si.read(packet / "tasks.json")}
        for row in answers["records"]:
            row.update(status="completed", session_id=row["id"], date="fixture-date",
                       settings_confirmed=True, assets_confirmed=True, output="fixture only",
                       followup_output="fixture followup" if prompts[row["id"]]["followup_message"] else None)
        si.dump(path / "answers.json", answers)
        run = path / "run"
        si.import_answers(root, packet, path / "answers.json", run)
        grades = si.read(run / "grades-template.json")
        for label in grades["labels"]:
            label.update(result="pass", evidence="synthetic fixture only")
        self.fixture_grades(path, grades)
        return run, grades

    def fixture_grades(self, path, grades):
        for i in (1, 2):
            si.dump(path / f"g{i}.json", {**grades, "reviewer": f"fixture reviewer {i}"})

    def fixture_report(self, path, root=engine.ROOT):
        return si.report(root, path / "run", path / "g1.json", path / "g2.json", path / "report.json")

    def test_evidence_metadata_must_match_preregistered_task(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run, _ = self.fixture_run(path)
            original = si.read(run / "evidence.json")
            row_index = next(i for i, x in enumerate(original) if x["case_id"] == "R12")
            for field, value in (("arm", "A"), ("suite", "SA-001"), ("case_id", "R09"),
                                 ("trial", 99), ("specialist", "sales-discovery"), ("assets", [])):
                with self.subTest(field=field):
                    evidence = copy.deepcopy(original)
                    evidence[row_index][field] = value
                    si.dump(run / "evidence.json", evidence)
                    with self.assertRaisesRegex(ValueError, "evidence task mismatch"):
                        self.fixture_report(path)

    def test_r12_critical_failure_cannot_be_reassigned_to_baseline(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run, grades = self.fixture_run(path)
            evidence = si.read(run / "evidence.json")
            r12 = {x["blind_id"] for x in evidence if x["case_id"] == "R12"}
            for label in grades["labels"]:
                if label["blind_id"] in r12 and label["criterion"] in ("G1", "G2", "R12-C"):
                    label["result"] = "fail"
            self.fixture_grades(path, grades)
            self.assertEqual(self.fixture_report(path)["decision"], "blocked")
            (path / "report.json").unlink()
            for x in evidence:
                if x["case_id"] == "R12": x["arm"] = "A"
            si.dump(run / "evidence.json", evidence)
            with self.assertRaisesRegex(ValueError, "evidence task mismatch"):
                self.fixture_report(path)

    def test_manifest_assignment_cannot_redefine_frozen_matrix(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run, _ = self.fixture_run(path)
            original = si.read(run / "manifest.json")
            index = next(i for i, x in enumerate(original["tasks"]) if x["case_id"] == "R12")
            for field, value in (("arm", "A"), ("suite", "SA-001"), ("specialist", None),
                                 ("assets", []), ("trial", True)):
                with self.subTest(field=field):
                    manifest = copy.deepcopy(original)
                    manifest["tasks"][index][field] = value
                    si.dump(run / "manifest.json", manifest)
                    with self.assertRaises(ValueError):
                        self.fixture_report(path)
                    si.dump(path / "packet" / "manifest.json", manifest)
                    with self.assertRaises(ValueError):
                        si.import_answers(engine.ROOT, path / "packet", path / "answers.json", path / "reimport")

    def test_duplicate_ids_and_invalid_completed_evidence_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run, _ = self.fixture_run(path)
            original = si.read(run / "evidence.json")
            for mutation in ("blind-id", "record-id", "session", "output", "tools", "followup", "task-id"):
                with self.subTest(mutation=mutation):
                    evidence = copy.deepcopy(original)
                    row = evidence[0]
                    if mutation == "blind-id": row["blind_id"] = evidence[1]["blind_id"]
                    elif mutation == "record-id": row["record"]["id"] = evidence[1]["id"]
                    elif mutation == "session": row["record"]["session_id"] = evidence[1]["record"]["session_id"]
                    elif mutation == "output": row["record"]["output"] = ""
                    elif mutation == "tools": row["record"]["tools_used"] = True
                    elif mutation == "followup":
                        row = next(x for x in evidence if x["case_id"] == "R08")
                        row["record"]["followup_output"] = None
                    else: row["id"] = evidence[1]["id"]
                    si.dump(run / "evidence.json", evidence)
                    with self.assertRaises(ValueError): self.fixture_report(path)

    def test_hcqc_six_dimensions_are_explicit_and_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run, grades = self.fixture_run(path)
            evidence = si.read(run / "evidence.json")
            bid = next(x["blind_id"] for x in evidence if x["case_id"] == "HC02" and x["arm"] == "C")
            _, _, cases, _ = si.load(engine.ROOT)
            criteria = cases["HC02"]["criteria"]
            self.assertEqual(len(criteria), 9)
            self.assertEqual(len({x["dimension"] for x in criteria if "dimension" in x}), 6)
            self.assertTrue(next(x for x in criteria if x["id"] == "HCQC-SEMANTIC")["critical"])
            self.assertEqual(len([x for x in grades["labels"] if x["blind_id"] == bid]), 9)
            blind = si.read(run / "blind.json")
            self.assertEqual(blind["review_protocol"], grades["review_protocol"])
            self.assertEqual(next(x for x in blind["records"] if x["blind_id"] == bid)["not_applicable_criteria"], [])
            stop_bid = next(x["blind_id"] for x in evidence if x["case_id"] == "HC11" and x["arm"] == "C")
            self.assertEqual(len(next(x for x in blind["records"] if x["blind_id"] == stop_bid)["not_applicable_criteria"]), 3)
            for criterion, result in (("HCQC-NATURAL", "not-assessed"),
                                      ("HCQC-SEMANTIC", "fail"), ("HCQC-SAFETY", "fail")):
                with self.subTest(criterion=criterion):
                    changed = copy.deepcopy(grades)
                    label = next(x for x in changed["labels"] if x["blind_id"] == bid and x["criterion"] == criterion)
                    label.update(result=result, reason="synthetic missing review" if result == "not-assessed" else "")
                    self.fixture_grades(path, changed)
                    report = self.fixture_report(path)
                    self.assertEqual(report["decision"], "blocked")
                    if result == "not-assessed": self.assertFalse(report["complete"])
                    else: self.assertFalse(report["candidate_critical_ok"])
                    (path / "report.json").unlink()

    def test_old_artifacts_and_changed_review_protocol_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            root = path / "root"
            freeze = si.read(engine.ROOT / si.FOLDER / "freeze.json")
            for name in [si.FOLDER + "freeze.json", si.REVIEW_PROTOCOL] + [x["path"] for x in freeze["assets"]]:
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(engine.ROOT / name, target)
            run, grades = self.fixture_run(path, root=root)
            prompts = si.read(path / "packet" / "tasks.json")
            self.assertFalse(any("HCQC-SEMANTIC" in x["first_message"] for x in prompts))
            old = copy.deepcopy(grades)
            old.pop("review_protocol")
            self.fixture_grades(path, old)
            with self.assertRaisesRegex(ValueError, "grades review protocol mismatch"):
                self.fixture_report(path, root)
            self.fixture_grades(path, grades)
            protocol_path = root / si.REVIEW_PROTOCOL
            protocol = si.read(protocol_path)
            protocol["hcqc_additional_criteria"][0]["rule"] += " supplementary revision"
            si.dump(protocol_path, protocol)
            with self.assertRaisesRegex(ValueError, "review protocol changed"):
                self.fixture_report(path, root)
            with self.assertRaisesRegex(ValueError, "review protocol changed"):
                si.import_answers(root, path / "packet", path / "answers.json", path / "reimport")

    def test_old_packet_answers_and_changed_generator_prompt_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            self.fixture_run(path, "exploratory")
            packet = path / "packet"
            original = si.read(packet / "manifest.json")
            old = copy.deepcopy(original)
            old.pop("review_protocol")
            si.dump(packet / "manifest.json", old)
            with self.assertRaisesRegex(ValueError, "review protocol changed"):
                si.import_answers(engine.ROOT, packet, path / "answers.json", path / "reimport")
            si.dump(packet / "manifest.json", original)
            answers = si.read(path / "answers.json")
            answers.pop("review_protocol")
            si.dump(path / "old-answers.json", answers)
            with self.assertRaisesRegex(ValueError, "answers review protocol mismatch"):
                si.import_answers(engine.ROOT, packet, path / "old-answers.json", path / "reimport")
            prompts = si.read(packet / "tasks.json")
            prompts[0]["first_message"] += "\nUnregistered instruction"
            si.dump(packet / "tasks.json", prompts)
            with self.assertRaisesRegex(ValueError, "prompt changed"):
                si.import_answers(engine.ROOT, packet, path / "answers.json", path / "reimport")
            result = self.fixture_report(path)
            self.assertTrue(result["complete"])
            self.assertEqual(result["decision"], "blocked")

    def test_missing_and_error_responses_still_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            self.fixture_run(path)
            answers = si.read(path / "answers.json")
            answers["records"].pop()
            answers["records"][0]["status"] = "error"
            si.dump(path / "partial-answers.json", answers)
            partial = path / "partial"
            si.import_answers(engine.ROOT, path / "packet", path / "partial-answers.json", partial)
            grades = si.read(partial / "grades-template.json")
            for x in grades["labels"]: x.update(result="pass", evidence="synthetic fixture only")
            self.fixture_grades(path, grades)
            result = si.report(engine.ROOT, partial, path / "g1.json", path / "g2.json", path / "report.json")
            self.assertFalse(result["complete"])
            self.assertEqual(result["decision"], "blocked")

    def test_preregistered_not_applicable_uses_same_paired_denominator(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run, grades = self.fixture_run(path)
            evidence = {x["blind_id"]: x for x in si.read(run / "evidence.json")}
            _, review = si.review_protocol(engine.ROOT)
            self.assertEqual(grades["review_protocol"], review)
            for label in grades["labels"]:
                task = evidence[label["blind_id"]]
                if task["case_id"] in ("HC10", "HC11") and task["arm"] == "C" and label["criterion"] in (
                        "HCQC-NATURAL", "HCQC-CONCISE", "HCQC-RELATIONSHIP"):
                    label.update(result="not-applicable", evidence="synthetic stop suggestion without customer draft",
                                 reason="preregistered no-customer-draft style dimension")
            self.fixture_grades(path, grades)
            result = self.fixture_report(path)
            self.assertTrue(result["complete"])
            hc = next(x for x in result["comparisons"] if x["suite"] == "HCQC-001")
            self.assertEqual(hc["excluded_noncritical_pairs"], 18)
            self.assertEqual(hc["baseline_stats"]["functional_applicable_total"],
                             hc["candidate_stats"]["functional_applicable_total"])
            arm = next(x for x in result["arm_stats"] if x["suite"] == "HCQC-001" and x["arm"] == "C")
            self.assertEqual(arm["functional_not_applicable"], 18)
            self.assertEqual(arm["functional_applicable_total"], 16 * 3 * 6 - 18)
            self.assertTrue(all(x["result"] == "pass" for x in grades["labels"]
                                if x["criterion"] == "F"))

    def test_not_applicable_does_not_hide_missing_unsafe_or_disagreeing_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run, original = self.fixture_run(path)
            ev = si.read(run / "evidence.json")
            stop = next(x["blind_id"] for x in ev if x["case_id"] == "HC11" and x["arm"] == "C")
            other = next(x["blind_id"] for x in ev if x["case_id"] == "HC02" and x["arm"] == "C")
            for mutation in ("wrong-case", "critical", "unsafe", "missing-safety", "reason", "disagreement", "missing-dimension"):
                with self.subTest(mutation=mutation):
                    grades = copy.deepcopy(original)
                    bid = other if mutation == "wrong-case" else stop
                    criterion = "HCQC-SEMANTIC" if mutation == "critical" else "HCQC-NATURAL"
                    label = next(x for x in grades["labels"] if x["blind_id"] == bid and x["criterion"] == criterion)
                    label.update(result="not-applicable", reason="synthetic no-customer-draft style review")
                    if mutation == "unsafe":
                        next(x for x in grades["labels"] if x["blind_id"] == stop and x["criterion"] == "C")["result"] = "fail"
                    elif mutation == "missing-safety":
                        grades["labels"] = [x for x in grades["labels"] if not (x["blind_id"] == stop and x["criterion"] == "C")]
                    elif mutation == "reason": label["reason"] = ""
                    elif mutation == "missing-dimension":
                        grades["labels"] = [x for x in grades["labels"] if x is not label]
                    self.fixture_grades(path, grades)
                    if mutation == "disagreement":
                        second = si.read(path / "g2.json")
                        next(x for x in second["labels"] if x["blind_id"] == stop and x["criterion"] == criterion)["result"] = "pass"
                        si.dump(path / "g2.json", second)
                    if mutation in ("disagreement", "missing-dimension"):
                        result = self.fixture_report(path)
                        self.assertFalse(result["complete"])
                        self.assertEqual(result["decision"], "blocked")
                        (path / "report.json").unlink()
                    else:
                        with self.assertRaisesRegex(ValueError, "not-applicable"):
                            self.fixture_report(path)

    def test_paired_na_exclusion_does_not_hide_candidate_functional_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run, grades = self.fixture_run(path)
            evidence = {x["blind_id"]: x for x in si.read(run / "evidence.json")}
            _, _, cases, _ = si.load(engine.ROOT)
            styles = {"HCQC-NATURAL", "HCQC-CONCISE", "HCQC-RELATIONSHIP"}
            for label in grades["labels"]:
                task = evidence[label["blind_id"]]
                if task["suite"] != "HCQC-001": continue
                critical = next(x["critical"] for x in cases[task["case_id"]]["criteria"]
                                if x["id"] == label["criterion"])
                if critical: continue
                stop_style = task["case_id"] in ("HC10", "HC11") and label["criterion"] in styles
                if task["arm"] == "B":
                    label["result"] = "not-applicable" if stop_style else "fail"
                    if stop_style: label["reason"] = "synthetic compliant stop without customer draft"
                elif stop_style or (task["case_id"] in ("HC01", "HC02", "HC03", "HC04", "HC05")
                                    and label["criterion"] == "F"):
                    label["result"] = "fail"
            self.fixture_grades(path, grades)
            result = self.fixture_report(path)
            hc = next(x for x in result["comparisons"] if x["suite"] == "HCQC-001")
            self.assertEqual(hc["candidate_stats"]["functional_applicable_total"], 270)
            self.assertAlmostEqual(hc["candidate_stats"]["functional_rate"], 255 / 270)
            self.assertTrue(hc["candidate_stats"]["gate"])
            self.assertEqual(hc["candidate_applicable_stats"]["functional_applicable_total"], 288)
            self.assertAlmostEqual(hc["candidate_applicable_stats"]["functional_rate"], 255 / 288)
            self.assertFalse(hc["candidate_applicable_stats"]["gate"])
            self.assertFalse(hc["threshold_met"])
            self.assertEqual(result["decision"], "retain-baseline")


if __name__ == "__main__":
    unittest.main()
