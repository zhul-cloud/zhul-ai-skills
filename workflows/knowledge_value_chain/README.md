# Knowledge Value Chain · Offline MVP
2026-11-15 · Draft · K04–K06 synthetic engineering lane. Owner authorized continuation with synthetic samples while retaining K03 real-source acceptance and independent behavior / formal release gates. This is an offline prototype, not a registered Skill/application, platform connector, real monetization proof, or autonomous AI distiller.

## Run
From the repository root with Python 3.10+ (standard library only):
```bash
python3 workflows/knowledge_value_chain/pipeline.py workflows/knowledge_value_chain/fixtures/manifest.json --out /tmp/zhul-kvc-synthetic
python3 -m unittest discover -s workflows/tests -v
```
Choose a new output directory each time. Output has report.json and three Markdown drafts for WeChat, Xiaohongshu and Douyin. The fixture is invented. No source files are changed; no network, API, model, scraping, publish, payments, ERP access or Git writes from the program.

## Contract and capabilities
K04: manifest explicitly describes source ID, title, author, origin reference, observed date, version, license, category, sensitivity and separate read/derive/public-draft/commercial-draft authorization. File paths are relative to the manifest folder; product, customer, supplier, transaction, credential and uncleared sources excluded/blocked before opening. Do not put real manifests or outputs in Git; use authorized private workspace. Metadata declarations are not validated permissions/ACLs or automated sensitive-data detection. Sources and editorial text require manual rights/privacy screening. File limits and symlink/traversal checks reduce risk; not a hardened sandbox, only run trusted local invocation. 
| Input | Actual behavior |
|---|---|
| TXT / Markdown | UTF-8 text read |
| HTML | basic visible-text extraction; no page retrieval or script execution |
| SRT / VTT | partial caption text, no audio/video inspection |
| DOCX / PPTX / XLSX | bounded ZIP/XML text-node extraction, partial; formulas, tables/cell mapping, layout, images and embedded objects not understood |
| URL / PDF / image / audio / video | authorized user/host-provided UTF-8 sidecar only; partial; sidecar digest not original-medium digest |
| missing, unreadable, unsupported, excluded | blocked/excluded, no inferred content; referenced blocked source stops downstream |
K05: explicit editorial mapping of a claim to an exact readable evidence span, knowledge version, source/digest, comparison reason and limitations; source viewpoints and inferences separated; no external verified facts. Generates consistent deterministic channel scaffolds from editor-supplied original statements and insight, all draft-only. Source match is a mechanical check, not semantic entailment, independent creative quality, factual truth, plagiarism or rights validation. No automatic AI generation, no platform-ready images or rendered video. All referenced sources must have appropriate draft scopes; public-draft is not publish permission.
K06: derives a draft checklist product from approved draft scope, with audience, problem, demand hypothesis, knowledge digest and restrictions. Computes a declared single-cohort funnel, paid conversion, and net after refunds, fees, other costs and labor cost. Synthetic fixture: 1,000 views, 80 interactions, 20 qualified needs, 4 paid orders, CNY 200 gross, 20 refund, 10 fee, 30 other cost, 2h × 50 labor; expected net 40 and paid conversion 20%. These are fictional test values, not achieved sales. Owner-reported mode is an import/calculation path, not independently authenticated performance; actual monetization is always unverified by this program.

## Real knowledge pilot (not run)
1. Finish K03 source coverage and owner/independent review. Select one genuinely authorized, non-sensitive source, confirm derivation and separate public/commercial draft permissions, store originals outside Git.
2. Copy fixture manifest privately and replace every synthetic field, set mode and feedback evidence_type to owner-reported; provide actual inputs or do not run business-feedback step until evidence exists. Do not invent actual metrics (0 is a reported zero, not unknown). This MVP currently expects all steps at once; phase-only CLI and unknown feedback handling are follow-up improvements.
3. Editor and separate reviewer verify claims against actual source, original insight, current platform requirements and rights; record review and scope. A separate owner action is required for any publication or sale, not performed by this workflow.
4. Enter actual cohort counts and cost from authorized records (or record missing evidence separately); independent reviewer checks demand and money evidence before real validation. Keep private evidence private. No simulated metrics for actual validation.
5. Only after independent content/model/rights/business review and owner decision consider operational adoption. K03, SAI, BP, NS and release gates remain independent.

## Implementation limits
This draft provides the smallest executable contract demonstration; future tasks include reviewed adapters for PDF/OCR/audio/video, independent semantic comparison and originality evaluation, staged workflow for intake-only/feedback-pending, controlled model integration if separately authorized, real publication/feedback evidence, and rights review. Do not confuse Markdown drafts with finished media or a real marketplace. No new runtime service, registered Skill, dependency, external access or automatic publish.

## Online intake extension (Draft)
[Online intake](online-intake.md) provides separate opt-in URL capture and a versioned source record; it does not change this offline command or accept the captured data automatically. Live access, source rights and the manual bridge require actual review. The two overlapping offline prototypes (#9/#10) need consolidation before main integration.

## K04.5 source handoff (Draft)
[Online integration](online-integration.md) provides a bounded local capture-to-preview and optional private editorial draft bridge. Feedback remains pending, no fabricated metrics. Mocked transport/CLI tests separate from real network, security/content/model and registration gates; real validation not-run.

Explicit value evaluation can plan within confirmed read scope without a derivative grant; it produces no knowledge draft. Compare/distill and all downstream gates remain unchanged. See [permission refinement](../../docs/adr/0021-read-scoped-value-evaluation.md); no change to the original synthetic pipeline.

## K05/K06 staged extension (Draft)
[Content Products & Feedback](content-products-feedback.md) uses K04.5 bridge output, explicit editorial authoring and separate draft scopes, generates three Markdown drafts and checklist, then accepts pending or reported/fictional feedback. It resolves the all-steps-at-once limitation for this bridge path; original offline CLI unchanged. Independent content/model/business, real source and formal release gates remain open.

## Phase 4 integration
[Owner real knowledge pilot](real-knowledge-pilot.md) provides the canonical staged local workflow for actual owner-authorized text when source and review gates permit. Keep the original offline synthetic command for regression, not a competing real pilot. [ADR-0017](../../docs/adr/0017-phase4-integration.md) prefers #10–#15 and retains #9 as unmerged alternative. All local workflow outputs must be new directories outside the repository. Known knowledge categories only (knowledge/philosophy/methodology/framework/playbook/case), unresolved license blocked, explicit synthetic boolean matches cohort, bounded amounts (<=10^12, <=6 fractional digits), UTF-8 Office XML only. Actual source rights and semantic effect still unverified.
