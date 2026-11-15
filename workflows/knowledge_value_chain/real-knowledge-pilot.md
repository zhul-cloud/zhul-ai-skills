# Phase 4 · Owner Real Knowledge Pilot
Draft runbook for Codex/local trusted single-operator workspace. Not executed with actual knowledge. Main integration, source review, real model/host costs and independent approvals are separate gates. No automatic model or source invocation. 
## 0. Engineering smoke test
From approved checkout of the integration revision (or main after verified merge), keep worktree unchanged; record git rev-parse HEAD and git status. Use Python 3.10+ and new private output dirs outside repo (examples under /tmp).
```bash
python3 scripts/validate.py
python3 scripts/validate_docs.py
python3 -m unittest discover -s workflows/tests -v
python3 workflows/knowledge_value_chain/content_product_demo.py --out /tmp/zhul-pilot-mock
python3 workflows/knowledge_value_chain/content_product_demo.py --provided --out /tmp/zhul-pilot-provided
```
Both demos are invented, output includes bridge report, content pack, checklist, pending and fictional feedback. Never reuse the synthetic approval references or metrics in a real pilot.
## 1. Real private source
Choose one self-authored non-sensitive UTF-8 note or lawful excerpt that the owner permits in this workspace; confirm intended use, actual source identity/license and limitations. For real online use independently approve host/URL and security/egress first; see [online integration](online-integration.md). Supplied text is not an HTTP response, OCR or proof of entire source. Store files under a private directory outside Git. No real client/ERP/product/credential records, no bulk Wiki upload.
```bash
python3 workflows/knowledge_value_chain/provided_intake.py --input /private/pilot/note.md --source-id PILOT-01 --confirm-local-read --confirm-knowledge-non-sensitive --out /private/pilot/capture
```
Use actual record and text SHA256 printed by command. This creates partial record 0.1.1 and copied bytes, not an asset or verified rights. URL stays 0.1.0. Manual local source must be screened before flags; no auto permission detection.
## 2. Knowledge Assistant
Use [manual Draft instructions](../../applications/knowledge-assistant/mvp-instructions.md) with actual authorized host; supply only selected actual Skill scaffold and permitted source evidence. Record model/host and observed output locally. For first learning use [bridge request example](bridge-request-example.json), set intent learn, cohort owner-reported, category knowledge, read_authorized true only after actual permission, use exact hashes and explicit consent. Keep derive false, no identity or editorial assertions for learning. Run:
```bash
python3 workflows/knowledge_value_chain/bridge.py --capture /private/pilot/capture --request /private/pilot/request.json --confirm-local-read --out /private/pilot/learning
```
Bridge gives a plan, not automatic reasoning. Compare the candidate to actual current asset(s), document source-supported value/semantic increment and independent evidence. If reuse/conflict/unknown stop or resolve. If actual derivative scope and editor evidence support advance/increment, use another request with identity and editorial claims in [fixture](fixtures/manifest.json) structure, including exact source spans and original insight (never copy fixture content). Same source ID and digests. Output new directory. Only private knowledge candidate. Independently review actual context and source; do not auto-register.

For a separately requested value judgment on the same readable non-sensitive material, use explicit intent evaluate with confirmed read scope. Leave derive false, identity/editorial null and unknown value/comparison unchanged until actually established. This returns only an evaluator plan, including when derivation is unapproved; it cannot execute a model or draft an asset. Compare/distill retain their derivative gate. [Scope decision](../../docs/adr/0021-read-scoped-value-evaluation.md).
## 3. Content Assistant
If actual source and exact candidate are independently reviewed and owner grants public-content-draft use, use [manual AI instructions](../../applications/content-assistant/mvp-instructions.md) with explicit Draft selection, actual authorized source and owner goal. Generate or write independent articles/cards/scripts; retain original claims, verify boundaries, avoid fake experience/metrics. Then build local payload bridge_report + request using [K05/K06 contract](content-products-feedback.md) and actual authored content, separate reported review and owner refs, exact matching scope/hash/cohort. Do not invent approval. Without approval keep private draft and stop. CLI content outputs local report and Markdown only; actual image/video rendering and public posting not included. Review actual contents after generation.
## 4. Product & validation
If separate exact content version has independently checked commercial draft rights and owner approval, prepare a checklist with target user problem, demand hypothesis, action/definition of done, chosen test size, window, unique cohort, currency, predeclared thresholds and cost. Use product stage per contract. No selling yet. Feedback stage observation null until actual evidence. Owner separately approves real distribution/product trial, legal/platform/privacy conditions and risk. Only submit real reported counts/amounts when actual authorized records exist; reconcile independently. Qualitative feedback should point to evidence without copying participant data. Never equate engagement or mock receipts with willingness to pay. Decide revise, stop or another small test; do not automatically edit knowledge.
## Evidence to preserve (private)
Record exact checkout, fixture vs real cohort, source ID/coverage/digests, permissions for each use, draft versions, evaluator roles and independent evidence, real loaded instructions/model/host/time/cost, review issue/decision, product trial preregistration, actual receipts/refunds/costs and qualitative findings or missing status. Only owner-approved non-sensitive summary/derived evidence enters Git. [Acceptance matrix](../../docs/phase4-integration-acceptance.md), [CF/KP](../../evals/content-products-001/README.md), [KE](../../evals/knowledge-engineering-001/README.md), [KA](../../evals/knowledge-assistant-001/README.md). No real execution or release proof from this guide.
