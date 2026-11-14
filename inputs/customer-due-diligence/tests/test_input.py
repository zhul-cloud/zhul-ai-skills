import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from normalize import normalize,write_new
from validate import route,check
from jsonschema import ValidationError
def f(value,source="S1",status="provided"):
    return {"value":value,"source_ids":[source],"status":status}
def raw(**kwargs):
    return {"schema_version":"1.0.0","scenario":"customer-due-diligence","sources":[{"id":"S1","kind":"text","reference":"synthetic"}],**kwargs}
class InputTests(unittest.TestCase):
    def test_full(self):
        data=normalize(json.loads((ROOT/"examples/full.json").read_text(encoding="utf-8")))
        self.assertEqual(route(data)["skills"],["customer-research","customer-qualification"])
        self.assertEqual(route(data)["authorization"],"not-assessed")
    def test_company(self):
        self.assertEqual(route(normalize(raw(customer={"company_name":f("Example")})))["mode"],"company_only")
    def test_inquiry(self):
        self.assertEqual(route(normalize(raw(inquiry={"raw_message":f(" quote please ")})))["mode"],"inquiry_only")
    def test_insufficient(self):
        self.assertEqual(route(normalize(raw(inquiry={"products":[{"quantity":f(2)}]})))["status"],"needs-input")
    def test_conflict(self):
        a=raw(customer={"company_name":{"value":None,"status":"conflict","source_ids":["S1","S2"]}})
        a["sources"].append({"id":"S2","kind":"structured","reference":"synthetic second"})
        self.assertEqual(route(normalize(a))["mode"],"conflict")
    def test_reference(self):
        with self.assertRaises(ValueError):normalize(raw(customer={"company_name":f("Example","fake")}))
    def test_no_provenance(self):
        with self.assertRaises(ValueError):normalize(raw(customer={"company_name":{"value":"X","status":"provided","source_ids":[]}}))
    def test_cleaning(self):
        a=raw(customer={"email":f(" Sales@EXAMPLE.COM "),"website":f(" https://EXAMPLE.COM/a?q=X "),"company_name":f(" B&R ")},inquiry={"raw_message":f("  quote\nplease  ")})
        old=copy.deepcopy(a);d=normalize(a)
        self.assertEqual(d["customer"]["email"]["value"],"Sales@example.com")
        self.assertEqual(d["customer"]["website"]["value"],"https://example.com/a?q=X")
        self.assertEqual(d["inquiry"]["raw_message"]["value"],"  quote\nplease  ")
        self.assertEqual(a,old)
        self.assertEqual(normalize(d),d)
    def test_bad_url(self):
        for url in ["file:///tmp/test","https://user:pass@example.com","https://example.com:bad","https://exa mple.com"]:
            with self.subTest(url=url),self.assertRaises(ValueError):normalize(raw(customer={"website":f(url)}))
    def test_quantity(self):
        for q in [0,-1,1.5,"2",True]:
            with self.subTest(q=q),self.assertRaises(ValidationError):normalize(raw(inquiry={"products":[{"quantity":f(q)}]}))
    def test_date(self):
        for value in ["tomorrow","2026-02-30"]:
            with self.assertRaises(ValueError):normalize(raw(inquiry={"required_delivery_date":f(value)}))
    def test_unknown_key(self):
        with self.assertRaises(ValueError):normalize(raw(customer={"invented":f("x")}))
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"input.json";write_new(p,normalize(raw()))
            with self.assertRaises(FileExistsError):write_new(p,normalize(raw()))
    def test_scope(self):
        a=normalize(raw(customer={"website":f("https://example.com")},execution_options={"research_mode":"public-research-requested"}))
        self.assertTrue(route(a)["research_requested"])
        self.assertEqual(route(a)["authorization"],"not-assessed")
        self.assertEqual(route(a)["execution"],"not-run")
