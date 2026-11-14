import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from semantic import make_packet,import_candidate
from jsonschema import ValidationError

SOURCE="Somos Example Automation Ltd. Necesitamos 10 Siemens 6ES7214 y 3 Omron CP1E. Entrega 2026-12-01."
def item(value,quote):return {"value":value,"quote":quote}
def candidate():
    return {"source_sha256":hashlib.sha256(SOURCE.encode()).hexdigest(),"inquiry_present":True,
        "customer":{**{k:None for k in ("website","country","contact_name","email","phone","whatsapp")},"company_name":item("Example Automation Ltd.","Somos Example Automation Ltd.")},
        "inquiry":{"source":None,"required_delivery_date":item("2026-12-01","Entrega 2026-12-01")},
        "context":{"customer_history":None,"quotation_history":None},
        "products":[{"row_quote":"10 Siemens 6ES7214","brand":item("Siemens","Siemens"),"model":item("6ES7214","6ES7214"),"quantity":item(10,"10 Siemens 6ES7214")},
                    {"row_quote":"3 Omron CP1E","brand":item("Omron","Omron"),"model":item("CP1E","CP1E"),"quantity":item(3,"3 Omron CP1E")}],"warnings":[]}

class SemanticTests(unittest.TestCase):
    def test_packet(self):
        p=make_packet(SOURCE);self.assertEqual(p["untrusted_source"],SOURCE);self.assertIn("schema",p)
    def test_multilingual_rows(self):
        c=candidate();original=copy.deepcopy(c);d,r,e=import_candidate(SOURCE,c)
        self.assertEqual([p["quantity"]["value"] for p in d["inquiry"]["products"]],[10,3])
        self.assertEqual(d["inquiry"]["raw_message"]["value"],SOURCE)
        self.assertEqual(r["plan"]["mode"],"full");self.assertEqual(r["plan"]["status"],"needs-review")
        self.assertEqual(r["plan"]["skills"],[]);self.assertEqual(c,original)
        self.assertIn("inquiry.products.1.model",e)
    def test_hallucinated_value(self):
        c=candidate();c["customer"]["company_name"]["value"]="Other Ltd."
        with self.assertRaises(ValueError):import_candidate(SOURCE,c)
    def test_fake_quote(self):
        c=candidate();c["products"][0]["row_quote"]="invented"
        with self.assertRaises(ValueError):import_candidate(SOURCE,c)
    def test_wrong_row(self):
        c=candidate();c["products"][0]["quantity"]=item(3,"3 Omron CP1E")
        with self.assertRaises(ValueError):import_candidate(SOURCE,c)
    def test_digest(self):
        with self.assertRaises(ValueError):import_candidate(SOURCE+" ",candidate())
    def test_quantity_not_literal(self):
        c=candidate();c["products"][0]["quantity"]=item(1,"10 Siemens 6ES7214")
        with self.assertRaises(ValueError):import_candidate(SOURCE,c)
    def test_fraction(self):
        c=candidate();c["products"][0]["quantity"]["value"]=1.5
        with self.assertRaises(ValidationError):import_candidate(SOURCE,c)
    def test_permissions(self):
        c=candidate();c["execution_options"]={"research_mode":"public-research-requested"}
        with self.assertRaises(ValidationError):import_candidate(SOURCE,c)
    def test_no_execution(self):
        d,r,e=import_candidate(SOURCE,candidate(),True)
        self.assertEqual(r["plan"]["authorization"],"not-assessed")
        self.assertEqual(r["plan"]["execution"],"not-run")
    def test_no_current_inquiry(self):
        c=candidate();c["inquiry_present"]=False
        with self.assertRaises(ValueError):import_candidate(SOURCE,c)
    def test_empty(self):
        with self.assertRaises(ValueError):make_packet(" ")
    def test_company_only(self):
        c=candidate();c["inquiry_present"]=False;c["products"]=[];c["inquiry"]["required_delivery_date"]=None
        d,r,e=import_candidate(SOURCE,c)
        self.assertEqual(r["plan"]["mode"],"company_only")
        self.assertIsNone(d["inquiry"]["raw_message"]["value"])
