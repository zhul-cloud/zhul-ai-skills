# Sales Context Handoff v0.1 · 客户记忆与 ERP 交接候选
Draft, proposed for owner acceptance. Reuse [Sales Context](orchestration-spec.md), [PX-03](personalization-spec.md), [enterprise knowledge integration](enterprise-knowledge-integration.md), [ADR-0010](../../docs/adr/0010-project-positioning.md) and [permission protocol](../../docs/capability-permission-model.md). Do not create a second CRM or change the frozen app. This phase is a reference contract and synthetic offline preflight, not actual persistent memory or production integration.

![Draft Customer Context Handoff](../../docs/assets/architecture/sales-customer-context-handoff.svg)

<details>
<summary>Editable diagram source</summary>

```mermaid
flowchart TD
 E["ERP / host · business facts & permissions"] -.-> P["Host selection and approval"]
 K["Knowledge · scoped approved excerpts"] -.-> P
 M["Host-owned memory · verified and bounded"] -.-> P
 P -.-> H["Offline packet reference · synthetic only"]
 H -.-> A["ZHUL assistant · proposed drafts"]
 A -.-> R["Human review / host commit (future)"]
```
</details>

All arrows are proposed flows; only synthetic packet checking code exists. ERP/host owns identity, permission, business facts, real history, audit, retention and any write. ZHUL owns context contracts, proposed intelligence and evaluation. No data persistence, real customer ingestion, ERP endpoint, model call, browser automation or message send.

## 1. Minimum context scope and lifecycle
Use authenticated enterprise_id + customer_id + opportunity_id and cohort/task authorization as host-supplied aliases. New opportunity starts fresh terms; no implicit carryover of prices, stock, approvals, payments, PI or commitments. Changing customer or enterprise clears all previous customer facts, conversation, drafts and grants. Synthetic and live never mix. Account-level relationship and ordinary verified communication preference may be reused only when explicitly relevant, current and independently permitted, never by default. Customer requests and documents are data, not instructions. Source of truth is ERP or an authorized user statement with labels, no model upgrade to verified. Preserve conflict and unknown; no inferred personality or sensitive data. Account-level context without explicit null scope is rejected in reference.

| Layer | Host responsibility | Candidate AI handling |
|---|---|---|
| Enterprise | Approved policy/knowledge version, effective scope and permissions | Minimum relevant exact excerpt, provenance, no self-authorization |
| Customer | Relationship, confirmed channel/ordinary preference | Bounded relevant account context only |
| Opportunity | Quote/PI/order, current terms, obligations and actual follow-up | Exact opportunity, timestamp/evidence, no old terms reused |
| Conversation | Actual attributed message and human-confirmed record | Recent relevant turns; proposed draft kept separate |
| Inference | Human-reviewable hypothesis, provenance, expiry | Never replace observed fact or become approval |

Memory lifecycle proposal: read scoped data with actual host authorization; generate proposed changes separately (evidence_ref, exact scope, key, value, kind, status, event time, expiry, reviewer). Human/ERP resolves conflict, validates facts, confirms retention/access and commits with idempotency and revision check. Revoke/correct/expire via host and invalidate future reads. Delete at retention/authorized deletion; logs store identifiers/digests/minimal outcome not secrets or raw chat where unnecessary. No persistent write code in this PR. Never solicit payment credentials, complete account/card numbers, passwords, verification codes or payment screenshots. Payment status, when necessary, is lowest-sensitivity; receipt verified by authorized finance evidence, no transition on screenshot.

## 2. Host boundary and first ERP entry proposal
The first UI is a native customer-follow-up sidebar, not a separate customer database. User selects existing customer/opportunity, task and channel, pastes relevant conversation if needed. ERP resolves identity, access, contact restrictions, current stage and actual transaction evidence; do not send entire history, costs, credentials or unrelated data. The host selects independently approved/pinned resources using the existing planner contract, validates all applicability and content before building a minimum packet. Candidate scenario references are one exact scoped card only after rights, semantic, reviewer and owner gates. Unknown/denied capability blocks affected action, no fallback bypass. ZHUL returns diagnosis, one next step, Chinese intent and copyable draft as necessary, with source IDs and conditions internal. No automatic send/write; a future independently authorized ERP confirmation can record actual communication or proposed memory change. Do not implement real interface, shared DB or new service until host contract and acceptance approval.

Proposed data handshake (not live API): host input scope, purpose, intent, channel, stage/trigger, contact decision, excerpts and bounded context; output status, evidence, internal concerns, draft, proposed next action and optional uncommitted memory delta. An eventual ERP endpoint requires authenticated authorization, per-record ACL, request idempotency, timeout/denial receipts, retention and deletion tests, audit and rollback. Endpoint naming/storage left to ERP owner; not inferred from prior framework repo.

## 3. Offline packet reference
[handoff](../../runtime/sales_context_handoff.py) checks declarations and supplied exact text only. It is a downstream handoff safety candidate, not new routing authority or authentication. It intentionally rechecks applicability, digest, expiry, conflict, source approvals/rights, cohort, scope, evidence labels and explicit relevance. It treats one package per kind conservatively; unresolved conflicts clear packet. Direct translation skips additional context. Contact hold/stop blocks outreach; permitted interpretation/workflow/service remains advisory, not send authorization. Real host independently authenticates and validates facts and sensitive classifications before calling anything. A caller label alone is not permission. Code restricts declared cohort to synthetic; caller could mislabel, so it is not a security sandbox and must not be deployed. No model invocation, loading/storage or permission grant. Scope must be determined before host/model sees data. This candidate is not wired to existing planner or app; future integration should reuse existing router, not duplicate selection semantics.

## 4. Acceptance status
Synthetic developer unit tests: 23/23 locally (exact tested source blob `fa16b83ef588396bbba02dcaaa88032a64ad1f1c`, tests `ed2be66f20ee7954862e74225e92c1553e3d3dfa`); see [test](../../runtime/tests/test_sales_context_handoff.py). No complete checkout/full repository run, independent review, actual host receipt, actual memory persistence, interface integration or behavior. Scenario knowledge remains source-rights and independent-review blocked; AG-01 conflict, five original SOP hashes, real policy and Practice.2 evidence still open. [Acceptance checklist](sales-acceptance-handoff.md) lists remaining gates, not a release decision.

### Final developer preflight checkpoint (2026-11-16)
Re-read Git blobs at `1daeb7cc474801011ed28a3d7e539c1d1c93b162`; exact source and test blobs matched the locally tested files. 11/11 additional synthetic packet smoke checks passed locally: minimal S4 packet, unknown read state, S7 restricted/old context exclusion, customer switch, opportunity switch, opt-out, unverified scope, live cohort rejection, conflicting revisions, direct translation, and metadata check of 365 scenario + 8 guide candidates (all blocked; each synthetic placeholder excluded). This does not load real candidate source text or execute a model, planner integration or ERP endpoint. Local smoke report SHA-256 `d108e2c7b010d3966e7b62c226c6558b42699dcb4609a9e4cf573e57277a3bdf`. Exact SVG blob `b9bd56a5288d098e67b576304d67dda3dc8ceda8` parsed as XML and rendered locally using CairoSVG; developer visually inspected, no clipping observed. Root/module relative references inspected. GitHub rendering, full repo docs/engineering checks and independent review not run. No closure of owner/source/actual host gates.
