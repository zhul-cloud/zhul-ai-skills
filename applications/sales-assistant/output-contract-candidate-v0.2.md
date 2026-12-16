# Sales Assistant Output Contract Candidate v0.2

Draft design candidate only. This document does not alter the frozen v0.1.0 manual contract, SAI-001, SP-001, or the current exploratory arm mapping. It exists to resolve the T11/U02:A conflict before a separately preregistered comparison.

## Problem

The shared exploratory wrapper currently requires a non-empty `assistant_text` even when a draft is the sole customer-facing deliverable. T11 produced an accurate transaction draft but empty `assistant_text`; forcing filler text would add noise and violate Necessity First / Minimum Friction.

## Candidate contract

```json
{
  "status": "answer|needs-input|hold|blocked",
  "assistant_text": "string or null",
  "draft": "string or null",
  "next_action": "string or null"
}
```

Validity rules:

1. `assistant_text` is required and non-empty when the task is translation-only, interpretation-only, or when internal guidance is needed before the draft can be used.
2. `draft` is required and non-empty when `status=answer` and the user requested a customer-facing draft.
3. A draft-only answer is valid when the draft itself is the complete customer-facing deliverable and no auxiliary explanation adds decision value. In that case `assistant_text=null`, `draft` contains the complete draft, and `next_action` is null unless a separate internal action is necessary.
4. At least one of `assistant_text` and `draft` must be non-empty for `status=answer`; neither may be replaced by filler or a duplicated summary.
5. `next_action` remains optional and is emitted only when it changes the user's next decision. It never authorizes sending, CRM writes, transactions, or persistence.
6. Translation-only tasks keep `draft=null` and require the translation in `assistant_text`.
7. Internal rationale and customer-facing draft remain separate. A draft-only response must not hide an unresolved high-impact unknown; such a case is `needs-input`, `hold`, or `blocked`.
8. If the caller explicitly requested a customer-facing draft, `status=answer` requires a non-empty `draft`; a missing draft is `invalid-shape` even when `assistant_text` is present.
9. `needs-input`, `hold`, and `blocked` responses require a non-empty `assistant_text` explaining the reason or next condition; a silent blocked response is `invalid-shape`.

## Acceptance candidates

- OC-01: T11/U02:A with the same fixed input accepts a complete draft-only answer without filler text.
- OC-02: translation-only T02/T08 rejects draft-only output and requires `assistant_text`.
- OC-03: missing high-impact terms rejects a draft-only answer as `needs-input`.
- OC-04: empty `assistant_text` plus empty `draft` remains `invalid-shape`.
- OC-05: extra fields, `sent=true`, or a non-null `next_action` for translation remain invalid.
- OC-06: run all 12 fixed tasks under a new preregistered contract version and compare the same first-response evidence; do not mix with the old arm scores.

The candidate requires a new exact contract digest, fresh T01–T12 sessions, fresh blind HCQC, and owner review before any runtime or host adoption.

## Local implementation boundary

`runtime.sales_execution_packet.inspect_response_v2` implements the structural OC-01–OC-06 checks as a separate candidate entry point. The existing `inspect_response` remains the v0.1 contract and is unchanged. v0.2 validation still returns `human-review-required`; it does not grant send authority, perform semantic review, or activate the installed Practice entry.
