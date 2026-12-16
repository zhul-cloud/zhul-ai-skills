import unittest
from datetime import datetime, timezone
from hashlib import sha256
from runtime.sales_context_handoff import handoff

NOW=datetime(2026,11,16,tzinfo=timezone.utc)
SCOPE=dict(cohort='synthetic',host_verified=True,enterprise='org-a',customer='customer-a',opportunity='opp-a')
EXP='2026-12-01T00:00:00+00:00'
def resource(**kw):
    d=dict(kind='guide',resource_id='synthetic-guide',revision='0',content='Synthetic: confirm actual obstacle.',cohort='synthetic',enterprise='org-a',intent='follow-up',stage='S4',trigger='read-confirmed',host_verified=True,status='approved',rights='approved',expires_at=EXP)
    d['sha256']=sha256(d['content'].encode()).hexdigest();d.update(kw);return d

def fact(**kw):
    d=dict(cohort='synthetic',host_verified=True,enterprise='org-a',customer='customer-a',opportunity='opp-a',kind='business_fact',key='quote',value='synthetic quote',evidence_ref='synthetic-ref',status='verified',sensitivity='ordinary',relevant=True,expires_at=EXP);d.update(kw);return d
class Handoff(unittest.TestCase):
    def run_case(self, **kw):
        d=dict(scope=SCOPE,intent='follow-up',contact='allow',stage='S4',trigger='read-confirmed',resources=[resource()],context=[fact()],now=NOW);d.update(kw);return handoff(**d)
    def test_exact(self):
        r=self.run_case();self.assertEqual(r['status'],'review-packet');self.assertEqual(len(r['resources']),1);self.assertEqual(len(r['context']),1);self.assertFalse(r['external_actions'])
    def test_direct(self):self.assertEqual(self.run_case(intent='direct')['resources'],[])
    def test_draft(self):self.assertEqual(self.run_case(resources=[resource(status='draft')])['resources'],[])
    def test_rights(self):self.assertEqual(self.run_case(resources=[resource(rights='unknown')])['resources'],[])
    def test_hash(self):self.assertEqual(self.run_case(resources=[resource(content='tampered')])['resources'],[])
    def test_expired(self):self.assertEqual(self.run_case(resources=[resource(expires_at='2026-01-01T00:00:00+00:00')])['resources'],[])
    def test_wrong_tenant(self):self.assertEqual(self.run_case(resources=[resource(enterprise='org-b')])['resources'],[])
    def test_wrong_trigger(self):self.assertEqual(self.run_case(trigger='read-unknown')['resources'],[])
    def test_no_stage(self):self.assertEqual(self.run_case(stage=None)['resources'],[])
    def test_stopped(self):self.assertEqual(self.run_case(contact='stop')['status'],'contact-stop')
    def test_unknown_authority(self):self.assertEqual(self.run_case(scope={**SCOPE,'host_verified':False})['status'],'blocked')
    def test_live_blocked(self):self.assertEqual(self.run_case(scope={**SCOPE,'cohort':'live'})['status'],'blocked')
    def test_revoked_conflict(self):self.assertEqual(self.run_case(resources=[resource(),resource(status='revoked')])['status'],'conflict')
    def test_cross_customer(self):self.assertEqual(self.run_case(context=[fact(customer='customer-b')])['context'],[])
    def test_old_opportunity(self):self.assertEqual(self.run_case(context=[fact(opportunity='opp-b')])['context'],[])
    def test_account_level(self):self.assertEqual(len(self.run_case(context=[fact(opportunity=None,kind='relationship')])['context']),1)
    def test_missing_opportunity(self):
        f=fact(kind='relationship');f.pop('opportunity');self.assertEqual(self.run_case(context=[f])['context'],[])
    def test_sensitive(self):self.assertEqual(self.run_case(context=[fact(sensitivity='restricted')])['context'],[])
    def test_inference(self):self.assertEqual(self.run_case(context=[fact(kind='inference',status='inferred')])['context'][0]['status'],'inferred')
    def test_conflicting_facts(self):self.assertEqual(self.run_case(context=[fact(),fact(value='different')])['status'],'conflict')
    def test_unverified_context(self):self.assertEqual(self.run_case(context=[fact(host_verified=False)])['context'],[])
    def test_service_not_outreach(self):self.assertEqual(self.run_case(intent='service',contact='stop',resources=[resource(intent='service')])['resources'],[])
    def test_generic_knowledge(self):self.assertEqual(len(self.run_case(resources=[resource(kind='knowledge',enterprise=None,stage=None,trigger=None)])['resources']),1)
if __name__=='__main__':unittest.main()
