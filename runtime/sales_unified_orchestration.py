"""Synthetic-only turn compiler and trace shape check. No model, I/O or authorization."""
import re
import json
from hashlib import sha256
from runtime.sales_integration_preflight import preflight
from runtime.sales_knowledge_plan import SPECIALISTS, KINDS

TASKS = ('translate', 'write', 'interpret', 'advise', 'coach', 'research')
WRITER = 'business-english-reply'
INTERPRETER = 'customer-message-analysis'
HCQC = 'hcqc'


def _pin(pins, name):
    p = pins.get(name)
    if not isinstance(p, dict) or not isinstance(p.get('version'), str) or not p['version'].strip():
        return None
    if not isinstance(p.get('blob'), str) or not re.fullmatch(r'[0-9a-f]{40}', p['blob']):
        return None
    return dict(asset=name, version=p['version'], blob=p['blob'])


def compile_turn(*, scope, task, pins, now, goal=None, contact='unknown',
                 stage=None, stage_catalog=(), trigger=None, requested_kinds=(),
                 required_kinds=(), resources=(), context=(), draft_requested=False,
                 interpret_needed=False, service_issue=False, service_authorized=False,
                 objection=False, essential_unknown=False, material_risk=False,
                 active_opportunity=False):
    """Consume caller-classified synthetic signals, not raw language or actual auth.

    A plan is not execution; all draft generation and semantic review remain external.
    """
    def result(status, *, route=None, steps=(), packet=None, missing=(), quality=None):
        return dict(status=status, route=route, steps=list(steps), packet=packet,
                    missing=list(missing), quality=quality, readiness='not-assessed',
                    draft_status='not-generated', model_called=False, external_actions=False)

    if (not isinstance(scope, dict) or scope.get('cohort') != 'synthetic'
            or scope.get('host_verified') is not True or scope.get('task_authorized') is not True
            or scope.get('draft_opt_in') is not True
            or not all(isinstance(scope.get(k), str) and scope[k].strip()
                       for k in ('enterprise', 'customer', 'opportunity', 'task_id'))):
        return result('blocked-scope')
    flags = (draft_requested, interpret_needed, service_issue, service_authorized,
             objection, essential_unknown, material_risk, active_opportunity)
    if (task not in TASKS or not isinstance(pins, dict)
            or contact not in ('allow', 'hold', 'stop', 'unknown')
            or any(type(flag) is not bool for flag in flags)
            or not isinstance(requested_kinds, (tuple, list))
            or not isinstance(required_kinds, (tuple, list))
            or any(k not in KINDS for k in (*requested_kinds, *required_kinds))
            or any(k not in requested_kinds for k in required_kinds)):
        return result('needs-input')
    if task == 'translate':
        return result('direct-informational', route='direct')
    if task == 'research':
        return result('separate-referral', route='independent-referral')
    if material_risk:
        return result('blocked-risk')
    if task == 'coach':
        # Explicit fictional practice; do not carry customer context or enterprise knowledge.
        if scope.get('purpose') != 'fictional-coaching':
            return result('needs-isolated-practice')
        route, names, packet, wants_draft = 'coaching', ['sales-coaching'], None, False
    elif task == 'write':
        if contact != 'allow' and not (service_issue and service_authorized and scope.get('purpose') == 'service-response'):
            return result('contact-' + contact)
        if essential_unknown or required_kinds:
            return result('needs-input')
        route, names, packet, wants_draft = 'direct-writing', [WRITER], None, True
    else:
        if task == 'interpret':
            route = 'interpret'
        elif service_issue:
            route = 'service'
        elif contact != 'allow':
            return result('contact-' + contact)
        elif objection:
            route = 'objection'
        elif essential_unknown:
            return result('needs-input')
        elif (not isinstance(goal, str) or goal not in SPECIALISTS
              or goal in ('interpret', 'coaching', 'service')
              or goal == 'development' and active_opportunity):
            return result('needs-input')
        else:
            route = goal
        wants_draft = draft_requested and (contact == 'allow' or
                                           route == 'service' and service_authorized)
        if route == 'service' and not service_authorized:
            wants_draft = False
        if essential_unknown and wants_draft:
            return result('needs-input', route=route)
        packet = preflight(scope=scope, intent=route, contact=contact, stage=stage,
                           stage_catalog=stage_catalog, trigger=trigger,
                           requested_kinds=requested_kinds, resources=resources,
                           context=context, now=now)
        if packet['status'] not in ('review-only-ready', 'review-only-partial'):
            return result(packet['status'], route=route)
        missing = packet['missing']
        if any(k in missing for k in required_kinds):
            return result('needs-required-resource', route=route, missing=missing)
        primary = packet['specialist'] or (INTERPRETER if route == 'service' else None)
        names = [INTERPRETER] if interpret_needed and primary != INTERPRETER else []
        if primary:
            names.append(primary)
        if wants_draft:
            names.append(WRITER)
    steps = [_pin(pins, name) for name in names]
    quality = _pin(pins, HCQC) if wants_draft else None
    if any(p is None for p in steps) or wants_draft and quality is None:
        missing = [name for name, p in zip(names, steps) if p is None]
        if wants_draft and quality is None:
            missing.append(HCQC)
        return result('needs-pinned-asset', route=route, missing=missing)
    compiled = result('review-plan', route=route, steps=steps, packet=packet,
                      missing=packet['missing'] if packet else (), quality=quality)
    compiled['plan_sha256'] = sha256(json.dumps(
        {'scope': {k: scope[k] for k in ('enterprise', 'customer', 'opportunity', 'task_id')},
         'task': task, 'contact': contact, 'plan': compiled},
        sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()
    return compiled


def check_trace(plan, receipts, quality_receipt=None):
    """Validate only synthetic receipt sequence/pins; never verify real execution/HCQC."""
    def result(status):
        return dict(status=status, actual_execution='not-assessed',
                    semantic_quality='not-assessed', release_authorized=False)
    if (not isinstance(plan, dict) or plan.get('status') != 'review-plan'
            or not isinstance(receipts, (list, tuple))):
        return result('not-applicable')
    steps = plan.get('steps')
    plan_digest = plan.get('plan_sha256')
    if (not isinstance(steps, list) or len(steps) > 3
            or not isinstance(plan_digest, str) or not re.fullmatch(r'[0-9a-f]{64}', plan_digest)
            or any(not isinstance(s, dict) or not all(k in s for k in ('asset', 'version', 'blob')) for s in steps)):
        return result('invalid-trace')
    if len(receipts) > len(steps):
        return result('invalid-trace')
    for index, receipt in enumerate(receipts):
        if (not isinstance(receipt, dict) or receipt.get('cohort') != 'synthetic'
                or receipt.get('plan_sha256') != plan_digest or receipt.get('step_index') != index
                or any(receipt.get(k) != steps[index][k] for k in ('asset', 'version', 'blob'))
                or receipt.get('status') not in ('completed', 'blocked', 'needs-input')):
            return result('invalid-trace')
        if receipt['status'] != 'completed':
            return result('stopped' if index == len(receipts) - 1 and quality_receipt is None else 'invalid-trace')
    if len(receipts) < len(steps):
        return result('incomplete' if quality_receipt is None else 'invalid-trace')
    quality = plan.get('quality')
    if quality is None:
        return result('shape-complete' if quality_receipt is None else 'invalid-trace')
    if quality_receipt is None:
        return result('quality-receipt-missing')
    digest = receipts[-1].get('output_sha256') if receipts else None
    if (not isinstance(quality_receipt, dict) or quality_receipt.get('cohort') != 'synthetic'
            or quality_receipt.get('plan_sha256') != plan_digest
            or not isinstance(quality, dict) or not all(k in quality for k in ('asset', 'version', 'blob'))
            or any(quality_receipt.get(k) != quality[k] for k in ('asset', 'version', 'blob'))
            or not isinstance(digest, str) or not re.fullmatch(r'[0-9a-f]{64}', digest)
            or quality_receipt.get('subject_sha256') != digest
            or quality_receipt.get('status') not in ('pass', 'fail', 'not-assessed')):
        return result('invalid-trace')
    if quality_receipt['status'] != 'pass':
        return result('quality-not-cleared')
    if quality_receipt.get('reviewer_type') not in ('human', 'different-model'):
        return result('independence-not-assessed')
    return result('shape-complete')
