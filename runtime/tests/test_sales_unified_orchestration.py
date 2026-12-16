import unittest
from datetime import datetime, timezone
from runtime.sales_unified_orchestration import compile_turn, check_trace
from runtime.sales_knowledge_plan import SPECIALISTS
from runtime.tests.test_sales_integration_preflight import resource, fact

PINS = {name: dict(version='synthetic-1', blob='a'*40) for name in
        {v for v in SPECIALISTS.values() if v} | {'business-english-reply', 'hcqc'}}
SCOPE = dict(cohort='synthetic', host_verified=True, task_authorized=True, draft_opt_in=True,
             enterprise='synthetic-a', customer='customer-a', opportunity='opp-a', task_id='task-a')
NOW = datetime(2026,11,16,tzinfo=timezone.utc)


class UnifiedTests(unittest.TestCase):
    def run_case(self, **changes):
        d = dict(scope=SCOPE, task='advise', pins=PINS, now=NOW, goal='follow-up', contact='allow',
                 stage='S4', stage_catalog={'S4','S7'}, trigger='read-confirmed')
        d.update(changes)
        return compile_turn(**d)

    def test_direct_translate_stop(self):
        r = self.run_case(task='translate', contact='stop', resources=[resource()], context=[fact()])
        self.assertEqual(r['status'], 'direct-informational')
        self.assertEqual(r['steps'], [])
        self.assertIsNone(r['packet'])

    def test_write(self):
        r = self.run_case(task='write', resources=[resource()], context=[fact()])
        self.assertEqual([x['asset'] for x in r['steps']], ['business-english-reply'])
        self.assertIsNone(r['packet'])
        self.assertEqual(r['quality']['asset'], 'hcqc')

    def test_opt_out_write(self):
        self.assertEqual(self.run_case(task='write', contact='stop')['status'], 'contact-stop')

    def test_scope(self):
        for alteration in (dict(cohort='live'), dict(draft_opt_in=False), dict(task_authorized=False)):
            self.assertEqual(self.run_case(scope={**SCOPE, **alteration})['status'], 'blocked-scope')

    def test_referral(self):
        self.assertEqual(self.run_case(task='research')['status'], 'separate-referral')

    def test_risk(self):
        self.assertEqual(self.run_case(material_risk=True)['status'], 'blocked-risk')

    def test_service_priority(self):
        r = self.run_case(goal='development', contact='stop', service_issue=True, objection=True,
                          draft_requested=True, service_authorized=True)
        self.assertEqual(r['route'], 'service')
        self.assertEqual([s['asset'] for s in r['steps']], ['customer-message-analysis','business-english-reply'])

    def test_service_no_authorization(self):
        r = self.run_case(service_issue=True, draft_requested=True)
        self.assertIsNone(r['quality'])
        self.assertNotIn('business-english-reply', [s['asset'] for s in r['steps']])

    def test_objection_over_closing(self):
        self.assertEqual(self.run_case(goal='closing', objection=True)['route'], 'objection')

    def test_essential_missing(self):
        self.assertEqual(self.run_case(goal='closing', essential_unknown=True)['status'], 'needs-input')

    def test_active_opp(self):
        self.assertEqual(self.run_case(goal='development', active_opportunity=True)['status'], 'needs-input')

    def test_three_steps(self):
        r = self.run_case(interpret_needed=True, draft_requested=True, requested_kinds=['guide'], resources=[resource()])
        self.assertEqual([s['asset'] for s in r['steps']], ['customer-message-analysis','sales-follow-up','business-english-reply'])
        self.assertEqual(len(r['packet']['resources']), 1)
        self.assertFalse(r['model_called'] or r['external_actions'])

    def test_interpret_no_duplication(self):
        r = self.run_case(task='interpret', interpret_needed=True, contact='stop', draft_requested=True)
        self.assertEqual([s['asset'] for s in r['steps']], ['customer-message-analysis'])
        self.assertIsNone(r['quality'])

    def test_coach_isolation(self):
        self.assertEqual(self.run_case(task='coach')['status'], 'needs-isolated-practice')
        r = self.run_case(task='coach', scope={**SCOPE,'purpose':'fictional-coaching'}, resources=[resource()], context=[fact()])
        self.assertIsNone(r['packet'])
        self.assertEqual(r['steps'][0]['asset'], 'sales-coaching')

    def test_required_policy(self):
        r = self.run_case(requested_kinds=['policy'], required_kinds=['policy'], draft_requested=True)
        self.assertEqual(r['status'], 'needs-required-resource')
        self.assertFalse(r['steps'])

    def test_missing_pin(self):
        self.assertEqual(self.run_case(task='write', pins={})['status'], 'needs-pinned-asset')

    def test_missing_hcqc(self):
        self.assertEqual(self.run_case(task='write', pins={k:v for k,v in PINS.items() if k!='hcqc'})['missing'], ['hcqc'])

    def test_cross_scope_and_draft(self):
        r = self.run_case(requested_kinds=['guide'], resources=[resource(status='draft')],
                          context=[fact(customer='other'), fact(opportunity='old')])
        self.assertEqual(r['packet']['resources']+r['packet']['context'], [])

    def test_conflict(self):
        r=self.run_case(requested_kinds=['guide'], resources=[resource(),resource(status='revoked')])
        self.assertEqual(r['status'], 'conflict')
        self.assertEqual(r['steps'], [])

    def trace(self):
        p = self.run_case(interpret_needed=True,draft_requested=True)
        receipts = [{**s,'cohort':'synthetic','status':'completed','output_sha256':'b'*64,
                     'plan_sha256':p['plan_sha256'],'step_index':i} for i,s in enumerate(p['steps'])]
        q = {**p['quality'],'cohort':'synthetic','status':'pass','subject_sha256':'b'*64,'reviewer_type':'different-model','plan_sha256':p['plan_sha256']}
        return p, receipts, q

    def test_trace_complete_not_verified(self):
        p,r,q=self.trace(); t=check_trace(p,r,q)
        self.assertEqual(t['status'],'shape-complete')
        self.assertEqual(t['semantic_quality'],'not-assessed')
        self.assertFalse(t['release_authorized'])

    def test_trace_stop_no_next(self):
        p,r,q=self.trace(); r[0]['status']='blocked'
        self.assertEqual(check_trace(p,r[:1])['status'],'stopped')
        self.assertEqual(check_trace(p,r,q)['status'],'invalid-trace')

    def test_trace_wrong_pin_and_order(self):
        p,r,q=self.trace(); self.assertEqual(check_trace(p,r[::-1],q)['status'],'invalid-trace')
        r[0]['blob']='c'*40
        self.assertEqual(check_trace(p,r,q)['status'],'invalid-trace')

    def test_trace_quality_binding(self):
        p,r,q=self.trace()
        self.assertEqual(check_trace(p,r)['status'],'quality-receipt-missing')
        self.assertEqual(check_trace(p,r,{**q,'subject_sha256':'c'*64})['status'],'invalid-trace')
        self.assertEqual(check_trace(p,r,{**q,'status':'fail'})['status'],'quality-not-cleared')
        self.assertEqual(check_trace(p,r,{**q,'reviewer_type':'same-model'})['status'],'independence-not-assessed')

    def test_trace_replay(self):
        p,r,q=self.trace()
        other=self.run_case(scope={**SCOPE,'task_id':'task-b'},interpret_needed=True,draft_requested=True)
        self.assertNotEqual(other['plan_sha256'],p['plan_sha256'])
        self.assertEqual(check_trace(other,r,q)['status'],'invalid-trace')

    def test_service_write_requires_purpose(self):
        self.assertEqual(self.run_case(task='write',contact='stop',service_issue=True,service_authorized=True)['status'],'contact-stop')
        r=self.run_case(task='write',contact='stop',service_issue=True,service_authorized=True,scope={**SCOPE,'purpose':'service-response'})
        self.assertEqual(r['status'],'review-plan')

    def test_trace_incomplete(self):
        p,r,q=self.trace()
        self.assertEqual(check_trace(p,r[:1])['status'],'incomplete')

if __name__=='__main__':
    unittest.main()
