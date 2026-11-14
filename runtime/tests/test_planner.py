import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import planner

class PlannerTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        shutil.copytree(planner.ROOT/"registry",self.root/"registry")
        shutil.copytree(planner.ROOT/"skills/core",self.root/"skills/core")
    def edit(self,name,fn):
        p=self.root/"registry"/name;d=json.loads(p.read_text());fn(d);p.write_text(json.dumps(d))
    def test_direct(self):
        self.assertEqual(planner.compile_plan("direct",root=self.root)["steps"],[])
    def test_draft_blocked(self):
        with self.assertRaises(ValueError):planner.compile_plan("diagnose",root=self.root)
    def test_single(self):
        for intent,name in (("diagnose","socratic-questioning"),("redesign","first-principles")):
            a=planner.compile_plan(intent,True,self.root)
            self.assertEqual(a["steps"][0]["skill"],name)
            self.assertEqual(len(a["steps"][0]["sha256"]),64)
            self.assertEqual(a["execution"],"not-run")
    def test_thinking_pack_routes(self):
        for intent,name in (("verify-claim","critical-thinking"),("analyze-system","systems-thinking"),("investigate-cause","root-cause-analysis"),("choose-option","decision-making")):
            self.assertEqual(planner.compile_plan(intent,True,self.root)["steps"][0]["skill"],name)
            with self.assertRaises(ValueError):planner.compile_plan(intent,root=self.root)
    def test_mao_atomic_routes(self):
        for intent, name in [["analyze-contradictions","contradiction-analysis"],["gather-evidence","investigation-research"],["test-in-practice","practice-driven-thinking"],["plan-strategy","strategic-thinking"],["focus-resources","resource-concentration"],["correct-judgment","self-correction"]]:
            self.assertEqual(planner.compile_plan(intent,True,self.root)["steps"][0]["skill"],name)
            with self.assertRaises(ValueError):planner.compile_plan(intent,root=self.root)
    def test_mao_compositions(self):
        for intent, expected in [("plan-from-investigation",["investigation-research","contradiction-analysis","strategic-thinking"]),("implement-and-review",["resource-concentration","practice-driven-thinking","self-correction"])]:
            plan=planner.compile_plan(intent,True,self.root)
            self.assertEqual([s["skill"] for s in plan["steps"]],expected)
            self.assertEqual(plan["execution"],"not-run")
            self.assertLessEqual(len(plan["steps"]),3)
            with self.assertRaises(ValueError):planner.compile_plan(intent,root=self.root)
    def test_composition_order(self):
        a=planner.compile_plan("diagnose-and-redesign",True,self.root)
        self.assertEqual([x["skill"] for x in a["steps"]],["socratic-questioning","first-principles"])
    def test_version_mismatch(self):
        self.edit("compositions.json",lambda d:d["compositions"][0]["steps"][0].update(version="9.9.9"))
        with self.assertRaises(ValueError):planner.compile_plan("diagnose-and-redesign",True,self.root)
    def test_dependencies_not_supported(self):
        self.edit("skills.json",lambda d:next(x for x in d["skills"] if x["name"]=="first-principles").update(dependencies=["socratic-questioning"]))
        with self.assertRaises(ValueError):planner.compile_plan("redesign",True,self.root)
    def test_repeat_blocked(self):
        self.edit("compositions.json",lambda d:d["compositions"][0]["steps"].append(d["compositions"][0]["steps"][0]))
        with self.assertRaises(ValueError):planner.compile_plan("diagnose-and-redesign",True,self.root)
    def test_deprecated_blocked(self):
        self.edit("skills.json",lambda d:next(x for x in d["skills"] if x["name"]=="first-principles").update(status="deprecated"))
        with self.assertRaises(ValueError):planner.compile_plan("redesign",True,self.root)
    def test_path_escape(self):
        self.edit("skills.json",lambda d:next(x for x in d["skills"] if x["name"]=="first-principles").update(path="../SKILL.md"))
        with self.assertRaises(ValueError):planner.compile_plan("redesign",True,self.root)
if __name__=="__main__":unittest.main()
