import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import launch

class ApplicationTests(unittest.TestCase):
    def test_registry(self):
        apps,names=launch.index()
        self.assertEqual(len(apps),1)
        self.assertEqual(apps[0]["id"],"customer-due-diligence")
    def test_aliases(self):
        for name in ("烛龙客户背调","客户背调","客户背景调查","客户调查","背调客户","customer-due-diligence","ZHUL Customer Due Diligence"):
            with self.subTest(name=name):
                self.assertEqual(launch.resolve(name)["id"],"customer-due-diligence")
    def test_normalized(self):
        self.assertEqual(launch.resolve(" ＺＨＵＬ   CUSTOMER DUE DILIGENCE ")["id"],"customer-due-diligence")
    def test_no_fuzzy(self):
        for name in ("请帮我客户背调","分析","客户解读",""):
            with self.subTest(name=name),self.assertRaises(ValueError):launch.resolve(name)
    def test_draft_blocked(self):
        with patch.object(launch.subprocess,"run") as call:
            with self.assertRaises(ValueError):launch.start("客户背调","text","dummy","dummy")
            call.assert_not_called()
    def test_dispatch(self):
        with patch.object(launch.subprocess,"run") as call:
            call.return_value.returncode=0
            self.assertEqual(launch.start("客户背调","text","source","out",True),0)
            args=call.call_args.args[0]
            self.assertIn("--allow-draft",args)
            self.assertEqual(args[1],str(launch.ROOT/"workflows/customer-due-diligence/engine.py"))
    def test_actual_start(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);source=root/"input.txt";source.write_text("Example Automation Ltd.",encoding="utf-8")
            out=root/"run"
            self.assertEqual(launch.start("客户背调","text",source,out,True),0)
            state=json.loads((out/"state.json").read_text(encoding="utf-8"))
            self.assertEqual(state["stage"],"needs-input-review")
            self.assertEqual(state["execution"],"manual-not-verified")
    def test_duplicate_names(self):
        app=copy.deepcopy(launch.resolve("客户背调"))
        app["aliases"].append(" ＺＨＵＬ Customer Due Diligence ")
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/"registry").mkdir()
            (root/"registry/applications.json").write_text(json.dumps({"schema_version":1,"applications":[app]}))
            for key in ("path","workflow","input_contract","output_contract","profile","entrypoint"):
                path=root/app[key];path.parent.mkdir(parents=True,exist_ok=True);path.touch()
            with self.assertRaises(ValueError):launch.index(root)
