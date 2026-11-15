# P3-01 — Sales Capability Audit v1.0
2026-11-15. Remote source/design review completed; repository-wide static validation and independent behavior tests not-run. No changes to frozen assets, skills, registry or deployment.

## Evidence and scope
Reviewed 11 registered sales Domain SKILL.md files, existing frozen MVP instructions, integration-plan.md (asset pins), skill-specification v1.2, HCQC, worldview reference standard and sales knowledge map. Remote checks: 11/11 readable, frontmatter present, name matches registry and folder, kebab-case <=64 characters, nonempty description <=1024, registry draft, declared dependencies empty. Previous freeze check: 6/6 blobs match. This is a limited metadata check, not full YAML or repository validator execution. README/test/link completeness not established (batch query exceeded tool limit); run scripts/validate_docs.py and applicable tests in a trusted checkout.

## Capability coverage and proposed ownership
| Skill | Minimum input | Primary output | Boundary |
|---|---|---|---|
| customer-research | company identifier or inquiry | facts/evidence/unknowns | independent due diligence; no score |
| customer-qualification | research or inquiry | qualitative priority and next action | no unapproved scoring/credit |
| customer-message-analysis | customer text | translation, interpretation, response intent | no mandatory strategy for translation |
| business-english-reply | confirmed intent/draft | faithful sendable-for-review text | does not decide terms |
| sales-conversation | relationship or situation | topic/purpose and one natural action | not cadence or forced CTA |
| sales-discovery | procurement signal | evidence-linked need hypotheses and verification | not technical equivalence |
| sales-follow-up | situation/history | timing, contact gate, conditional next action | no automatic reminders |
| objection-handling | explicit concern | obstacle, viable options, resolution state | no automatic concession |
| deal-closing | deal signal | readiness, minimum next action, handoff | PI/payment claim not confirmed transaction |
| customer-development | offer and target context | ICP/value match, first approach | no contact scraping or auto outreach |
| sales-coaching | learning goal or authorized evidence | roleplay/review/training | separate from live response, no HR evaluation |

No design evidence currently justifies merging/deleting skills or adding a new atomic capability. Fulfillment, technical verification, after-sales approvals and CRM remain human/external boundaries; complaint response can use existing safe workflows without inventing a full fulfillment application. Coverage is design-only, not observed efficacy.

## Integration risks and next gates
- GAP-001 shared handoff: statuses and output shapes vary. Propose lightweight application-level logical context with customer/opportunity scope, source-tagged facts/unknowns, user intent, goal, permissions, main blocker, primary capability, recommended action and output mode. Distinguish contact decision, draft status, and business readiness; do not silently convert one to another. No database or new runtime.
- GAP-002 precedence: explicit direct writing/translation retains scope; contact stop, unresolved conflict and approvals constrain marketing output; mandatory service/complaint first, then explicit objection before closing, missing need before recommendation, cadence vs topic by intended output, development vs follow-up by existing opportunity, coaching only by explicit learning intent. Customer research is independent opt-in; no default external lookup. Choose one primary capability plus necessary optional handoff; avoid repeated analysis. Candidate design, P3-02 to freeze conflict matrix.
- GAP-003 knowledge: HCQC is common standard; customer-interest-alignment and value-negotiation RP-001 optional candidate reference for objection/closing; five topics/seven purposes are current sales-conversation reference rather than replacing frozen four topics; coaching loop and closing-readiness remain their existing sources. Worldview optional design reference; if runtime adopted, pin commit/blob/loading scope and compare independently. Do not duplicate knowledge or treat RP-001 simulated outcome as evidence.
- GAP-004 verification: SA-001 and HCQC-001 are prepared, not-run. Add preregistered conflict/negative cases: direct translation vs objection, discount-conditioned PI, unpaid payment screenshot, hold vs social greeting, opt-out vs outreach, complaint vs upsell, customer switch, training vs live message, injected customer instruction, absent knowledge/tool, unrelated task. Define expected primary route and forbidden routes/actions, evidence-linked criteria, no generator access to rubrics; run A/B/C/D as integration plan. Separate semantic fidelity, naturalness, route correctness and business outcome. No numerical gains claimed.

## Disposition
Remote semantic and metadata audit complete within scope; P3-01 formal static gate remains open. P3-02 design and P3-03 preregistration may proceed without changing frozen baseline. Do not integrate, register or release candidate until evidence supports decision. Existing BB-001/BP-001 obligations unchanged.
