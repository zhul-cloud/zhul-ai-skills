# ZHUL Sales | Customer Research pilot v0.1.0
Legacy source and changes: [CR-001](../research/analyses/customer-research-001.md).
## workflow
Customer research (fact collection) -> customer qualification (judgment) -> report rendering by host. Explicit manual handoff; no automated calling, data access or CRM updates. Both skills are independent draft entries, not a mandatory chain.
## Legacy compatibility
Company-only: modules 1–2, skip inquiry conclusions. Inquiry-only: module 3, identity unverified and low confidence on payment evidence. Both: full. For all routes, prioritize conclusion and evidence, list unavailable fields truthfully; render final recommendations and PDF if supported. Preserve original two-level summary (decision + findings), sections 1–5 and bilingual proper names.
## Profile
[Proposed Fouwell industrial-control profile](../profiles/enterprise/fouwell/customer-research-v0.1.json) preserves authenticity weights 40/20/40, follow-up weights 20/20/35/25. Not an approved firm policy. Weighted score = sum(score × weight)/100, all dimensions required, no implicit imputation or rounding. Proposed fractional thresholds resolve legacy integer ambiguity; owner approval and calibration required. Original legacy file required PDF and desktop location/font; no host-specific path/font copied. PDF report generation is provided by a draft reference renderer, not integrated with the host; report is incomplete when required renderer unavailable. No claim of official risk clearance.
## evaluation
12 synthetic planned cases, no real customer data. Compare legacy, direct baseline and refactored workflow on same input; check factual accuracy, evidence coverage, unsupported claims, prioritization, handoff, report completeness, time. Real-world success measures: business research time and verified-contact/qualified-opportunity rates, not yet measured. No external profile distribution or formal release.

## Output contract v1.0.0 (draft)
Manual handoff uses [report contract](../outputs/customer-due-diligence/README.md); preserve legacy sections and explicit skip markers. Reference assembly from validated JSON and PDF rendering are available as a draft CLI; no automatic assembly from raw skill outputs or host integration yet. No real customer execution. Contract validates data assertions, not external facts.

## Input contract v1.0.0 (draft)
Use [customer due diligence input](../inputs/customer-due-diligence/README.md) before manual skill handoff. The reference CLI validates normalized candidate JSON and produces advisory full/company_only/inquiry_only or needs-input routing; no automatic host invocation, semantic extraction or research authorization. Output contract route must match the actual authorized execution path; never convert a plan into proof of execution.

## P0 intake adapter (draft)
[Text/JSON adapter](../inputs/customer-due-diligence/README.md) accepts explicit text patterns or mapped JSON and stores a candidate plus review manifest. Needs-review blocks the advisory skill plan; manual confirmation is required. This is not automatic semantic extraction or host execution.

## Semantic intake (draft)
For complex inquiry use the [semantic adapter](../docs/semantic-input-adapter.md) packet/import workflow. All imported candidates remain needs-review with no permitted skill execution. Model extraction, human review authorization and host invocation remain external; technical parameters stay in raw message until a typed contract is designed.

## Local workflow MVP
[Workflow CLI](../workflows/customer-due-diligence/README.md) now links adapter, operator review, pinned skill handoff, report import/validation, rendering and operator receipt. Manual external skill execution is not verified; no automatic network/model/CRM activity. Proposed policy remains blocked. See [protocol](workflow-engine-protocol.md).

## User-facing entry
[烛龙客户背调](../applications/customer-due-diligence/README.md) adds exact-name local launch over the same workflow. No natural-language host trigger or real business validation yet.
