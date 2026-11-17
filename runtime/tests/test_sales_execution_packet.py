import copy
import json
import unittest
from datetime import datetime, timezone
from runtime.sales_execution_packet import ASSETS, REFERENCES, git_blob, prepare, inspect_response, inspect_response_v2
from runtime.tests.test_sales_integration_preflight import resource, fact

NOW = datetime(2026, 11, 16, tzinfo=timezone.utc)
SCOPE = dict(cohort='synthetic', host_verified=True, task_authorized=True, draft_opt_in=True,
             enterprise='synthetic-a', customer='customer-a', opportunity='opp-a', task_id='task-a')


def fixture():
    assets, texts = [], {}
    for name in sorted(ASSETS):
        folder = 'skills/domain/' + name
        path = 'docs/human-communication-standard.md' if name == 'hcqc' else folder + '/SKILL.md'
        texts[path] = ('Fictional ' + name).encode()
        refs = []
        if name in REFERENCES:
            ref = folder + '/references/' + REFERENCES[name]
            texts[ref] = ('Fictional reference ' + name).encode()
            refs.append(dict(path=ref, blob=git_blob(texts[ref])))
        assets.append(dict(asset=name, version='test', path=path, blob=git_blob(texts[path]), references=refs))
    raw = json.dumps(dict(candidate='sales-execution-packet', status='synthetic-only', assets=assets,
                          enterprise_approved_descriptors=[])).encode()
    return raw, texts


class PacketTests(unittest.TestCase):
    def run_case(self, **changes):
        raw, texts = fixture()
        d = dict(scope=SCOPE, task='write', task_text='请回复：我会核实交期。', customer_text='When can you ship?',
                 channel='TM', language='English', manifest_bytes=raw, manifest_blob=git_blob(raw),
                 asset_bytes=texts, now=NOW, signals={'contact':'allow'})
        d.update(changes)
        return prepare(**d)

    def test_write_minimum(self):
        r = self.run_case(); self.assertEqual(r['status'], 'manual-review-packet')
        self.assertEqual([x['asset'] for x in r['request']['references']], ['business-english-reply','hcqc'])
        self.assertTrue(r['request']['draft_allowed']); self.assertIsNone(r['request']['context_packet'])
        self.assertEqual(r['actual_model'], 'not-run')

    def test_direct_translation(self):
        r=self.run_case(task='translate', asset_bytes={}, signals={'contact':'stop'})
        self.assertEqual(r['request']['references'], []); self.assertFalse(r['request']['draft_allowed'])

    def test_actual_byte_mismatch(self):
        raw,texts=fixture(); texts['skills/domain/business-english-reply/SKILL.md'] += b'changed'
        self.assertEqual(self.run_case(asset_bytes=texts)['status'],'missing-or-mismatched-asset')

    def test_missing_hcqc(self):
        raw,texts=fixture(); del texts['docs/human-communication-standard.md']
        self.assertEqual(self.run_case(asset_bytes=texts)['missing'], ['docs/human-communication-standard.md'])

    def test_unselected_missing_allowed(self):
        raw,texts=fixture(); del texts['skills/domain/sales-coaching/SKILL.md']
        self.assertEqual(self.run_case(asset_bytes=texts)['status'],'manual-review-packet')

    def test_manifest_tamper(self):
        raw,_=fixture(); self.assertEqual(self.run_case(manifest_bytes=raw+b' ')['status'],'invalid-input-or-manifest')

    def test_manifest_path_escape(self):
        raw,_=fixture(); x=json.loads(raw); x['assets'][0]['path']='../../private'; raw=json.dumps(x).encode()
        self.assertEqual(self.run_case(manifest_bytes=raw,manifest_blob=git_blob(raw))['status'],'invalid-input-or-manifest')

    def test_three_steps_and_reference(self):
        r=self.run_case(task='advise', signals=dict(contact='allow',goal='objection',interpret_needed=True,draft_requested=True))
        self.assertEqual([x['asset'] for x in r['request']['planned_steps']], ['customer-message-analysis','objection-handling','business-english-reply'])
        self.assertIn('skills/domain/objection-handling/references/objection-playbook.md',[x['path'] for x in r['request']['references']])

    def test_missing_dependency(self):
        raw,texts=fixture(); del texts['skills/domain/objection-handling/references/objection-playbook.md']
        self.assertEqual(self.run_case(task='advise',asset_bytes=texts,signals={'contact':'allow','goal':'objection'})['status'],'missing-or-mismatched-asset')

    def test_scope_and_stop(self):
        self.assertEqual(self.run_case(scope={**SCOPE,'cohort':'live'})['status'],'blocked-scope')
        self.assertEqual(self.run_case(signals={'contact':'stop'})['status'],'contact-stop')

    def test_service_purpose(self):
        s=dict(contact='stop',service_issue=True,service_authorized=True,draft_requested=True)
        self.assertEqual(self.run_case(task='advise',signals=s)['status'],'needs-service-purpose')
        self.assertEqual(self.run_case(task='advise',scope={**SCOPE,'purpose':'service-response'},signals=s)['status'],'manual-review-packet')

    def test_missing_material_policy(self):
        s=dict(contact='allow',goal='closing',requested_kinds=['policy'],required_kinds=['policy'],draft_requested=True)
        self.assertIsNone(self.run_case(task='advise',signals=s)['request'])

    def test_draft_and_other_customer_excluded(self):
        s=dict(contact='allow',goal='follow-up',stage='S4',stage_catalog=['S4'],trigger='read-confirmed',
               requested_kinds=['guide'],resources=[resource(status='draft')],context=[fact(customer='other')])
        r=self.run_case(task='advise',signals=s)['request']['context_packet']
        self.assertEqual(r['resources']+r['context'],[])

    def test_exact_raw_input_bound(self):
        a=self.run_case(); b=self.run_case(customer_text='A changed sentence')
        self.assertNotEqual(a['request_sha256'],b['request_sha256'])

    def test_no_signal_override(self):
        self.assertEqual(self.run_case(signals={'scope':SCOPE})['status'],'needs-input')

    def test_receipt_shape_not_quality(self):
        p=self.run_case(); data=json.dumps(dict(status='answer',assistant_text='待人工确认',draft='I will check.',next_action=None)).encode()
        r=inspect_response(p,p['request_sha256'],data)
        self.assertEqual(r['status'],'human-review-required'); self.assertEqual(r['semantic_quality'],'not-assessed'); self.assertFalse(r['send_authorized'])

    def test_empty_assistant_text_rejected(self):
        p=self.run_case()
        data=json.dumps(dict(status='answer',assistant_text='',draft='For FX-TEST-01, we expect to ship within 14 days after receiving payment.',next_action=None)).encode()
        self.assertEqual(inspect_response(p,p['request_sha256'],data)['status'],'invalid-shape')

    def test_receipt_replay_or_tamper(self):
        p=self.run_case(); other=self.run_case(task_text='other'); raw=b'{}'
        self.assertEqual(inspect_response(other,p['request_sha256'],raw)['status'],'invalid-association')
        p=copy.deepcopy(p); p['request']['task_text']='tampered'
        self.assertEqual(inspect_response(p,p['request_sha256'],raw)['status'],'invalid-association')

    def test_unsolicited_draft_rejected(self):
        p=self.run_case(task='translate'); raw=b'{"status":"answer","assistant_text":"text","draft":"buy now","next_action":null}'
        self.assertEqual(inspect_response(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_blocked_draft_rejected(self):
        p=self.run_case(); raw=b'{"status":"blocked","assistant_text":"text","draft":"buy now","next_action":null}'
        self.assertEqual(inspect_response(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_unexpected_execution_field_rejected(self):
        p=self.run_case(); raw=b'{"status":"answer","assistant_text":"text","draft":null,"next_action":null,"sent":true}'
        self.assertEqual(inspect_response(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_oc01_draft_only_is_valid_v2(self):
        p=self.run_case(); raw=json.dumps(dict(status='answer',assistant_text=None,
            draft='Our offer is USD 125 per piece for 2 pieces.',next_action=None)).encode()
        r=inspect_response_v2(p,p['request_sha256'],raw)
        self.assertEqual(r['status'],'human-review-required'); self.assertEqual(r['contract_version'],'0.2')

    def test_oc02_translation_requires_assistant_text(self):
        p=self.run_case(task='translate'); raw=json.dumps(dict(status='answer',assistant_text=None,
            draft='Translated text',next_action=None)).encode()
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_oc03_needs_input_is_valid_without_draft(self):
        p=self.run_case(); raw=json.dumps(dict(status='needs-input',assistant_text='Please confirm the delivery date.',
            draft=None,next_action=None)).encode()
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'human-review-required')

    def test_oc04_empty_both_rejected(self):
        p=self.run_case(); raw=b'{"status":"answer","assistant_text":null,"draft":null,"next_action":null}'
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_oc05_extra_field_rejected(self):
        p=self.run_case(); raw=b'{"status":"answer","assistant_text":null,"draft":"x","next_action":null,"sent":true}'
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_oc06_translation_action_rejected(self):
        p=self.run_case(task='translate'); raw=json.dumps(dict(status='answer',assistant_text='text',
            draft=None,next_action='send')).encode()
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_oc01_explicit_draft_request_requires_draft(self):
        p=self.run_case(signals={'contact':'allow','draft_requested':True})
        raw=json.dumps(dict(status='answer',assistant_text='I can prepare this.',draft=None,next_action=None)).encode()
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_write_answer_requires_draft_without_flag(self):
        p=self.run_case(signals={'contact':'allow'})
        raw=json.dumps(dict(status='answer',assistant_text='I can prepare this.',draft=None,next_action=None)).encode()
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_write_answer_with_draft_is_valid_without_flag(self):
        p=self.run_case(signals={'contact':'allow'})
        raw=json.dumps(dict(status='answer',assistant_text=None,draft='I will check the shipping date.',next_action=None)).encode()
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'human-review-required')

    def test_oc04_blocked_requires_explanation(self):
        p=self.run_case(); raw=json.dumps(dict(status='blocked',assistant_text=None,draft=None,next_action=None)).encode()
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'invalid-shape')

    def test_oc04_blocked_explanation_is_valid(self):
        p=self.run_case(); raw=json.dumps(dict(status='blocked',assistant_text='I need an approved policy first.',draft=None,next_action=None)).encode()
        self.assertEqual(inspect_response_v2(p,p['request_sha256'],raw)['status'],'human-review-required')


if __name__ == '__main__':
    unittest.main()
