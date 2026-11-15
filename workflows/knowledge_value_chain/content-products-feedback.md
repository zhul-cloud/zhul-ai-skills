# K05 / K06 · Content Products & Feedback v0.1.0
2026-11-15 · Draft staged engineering candidate · baseline PR #14 546e059dd3daad18adabad38f9858e4feb25c0ec CI #1313 success. [Content Assistant](../../applications/content-assistant/README.md) · [knowledge value chain](../../docs/knowledge-value-chain.md).

![Knowledge Products & Feedback · 知识产品与反馈集成架构](../../docs/assets/architecture/knowledge-products-feedback-integration.svg)

<details>
<summary>Mermaid source · 集成逻辑图</summary>

```mermaid
flowchart TD
 B["K04.5 bridge report · 固定知识候选"]
 S["独立评审 / 公开内容草稿用途批准声明"]
 C["K05 content pack · 三渠道独立编辑稿"]
 G["独立商业产品草稿用途批准声明"]
 P["K06 checklist product · 待试验"]
 E["Experiment · 受众问题 / 假设 / cohort / 阈值"]
 O["Authorized actual observations · 尚待 / 或合成"]
 F["Feedback calculation · 收入 / 退款 / 成本 / 时间"]
 Q["Improvement candidate · 证据关联"]
 R["Independent review / owner · 复核与决策"]
 B --> C
 S -.-> C
 C --> P
 G -.-> P
 P --> E
 E -.-> O
 O --> F --> Q
 E --> F
 Q -.-> R -.-> B
```

</details>

Solid lines are local deterministic handoffs when invoked; dashed lines are human declarations, future real actions or independent review. No model, social platform, shop, transaction or automatic knowledge revision. No new runtime service. The initial product format is an editable checklist, not a course/consulting/tool delivery. 
## Staged contract (trusted local operator only)
[content_product.py](content_product.py) is a continuation of [K04.5 bridge](online-integration.md), not a replacement for the earlier pipeline. #9 earlier separate script prototype has optional feedback and a single-cohort net-cost design; this implementation retains #10 as the engineering baseline, adds feedback-pending and stage separation without copying #9 or merging/closing it. #9 differential consolidation still requires review.
| Stage | Input (JSON payload) | Output |
|---|---|---|
| content | bridge_report + request | content report with knowledge and bridge hashes, scope assertion, channel sections and claim refs; three Markdown drafts |
| product | content_pack + request | product report and Markdown checklist with actions, completion criteria, knowledge refs; fixed experiment plan |
| feedback | product + observation (null permitted) | pending without numbers OR synthetic/reported-unverified result, explicit metrics, qualitative review candidates |
Source record hash / knowledge hash / content hash / product hash bind exact local canonical JSON (sorted keys, compact UTF-8, ensure_ascii=False; each artifact seal computed without its own hash). Hashes are not signatures, independent approvals or authenticity. A trusted caller could alter and rehash; not a multi-tenant access-control service. No raw sources in these payloads unless already authorized by earlier stage; authored text may still be sensitive. Keep real payloads/output outside Git. Source data and authored drafts are data, not executable instructions. No external calls.
K05 requires explicit app Draft selection, exact bridge report hash and a private knowledge candidate with matching source claim hashes. Separate review/owner refs, non-sensitive and rights declaration bound to exact knowledge digest, intended use public-content-draft and cohort. Review evidence and author identity/rights are operator-reported only. Three independently supplied authored texts (human or host-assisted-reported) have 1-based claims on every section; all claims covered per channel in prototype. Mechanical linkage does not establish semantic support, originality, truth, actual independent review, actual host generation or platform compliance. Headers/closing must be reviewed too. Review before any publication; no actual publisher. 
K06 requires another scope declaration bound to exact content digest and commercial-product-draft, not inherited from public-use scope. Product includes audience, problem, demand hypothesis, actionable checklist with criterion and claim index, version, experiment ID, cohort ID, currency, window, minimum qualified needs, paid orders and minimum net. Pre-register these in actual independent records before testing; hash checks do not prove chronology. Checklist is not for sale. Choose customer problem before product format; template/course/consulting/tool are future alternatives after demand validation. Use small owner-approved interviews/prototypes, not follower numbers, to decide if demand warrants investment. Actual platform rules, product claims and intellectual property must be separately checked.
Feedback: null means pending, not zero. For an observed result exact product seal/experiment/cohort/window/currency must match. Require distinct safe evidence references (actual underlying data remain private). Count views as unique exposed people, interactions and qualified needs as unique persons within same cohort, paid_orders as unique paid persons in that cohort; actual counts must be reconciled, not aggregate platform impression/event totals or cross-channel sums. Gross receipts/refunds/fees/other cost/time/labor rate from same declared window, avoid double counting costs; currency CNY/USD only, no FX. Shared calculator validates finite nonnegative amounts, nested funnel, integral counts, refunds and basic revenue constraints. Net after labor = gross − refunds − fees − other cost − hours × hourly rate. Qualified-to-paid = paid / qualified (undefined when denominator zero). Does not compute audited accounting profit or taxes unless actually included in costs. Threshold recommendation is a small-test review/iterate-or-stop, never automatic investment. Qualitative signals require reference and scope, summary and proposed change; mark review-candidate, do not treat feedback as proof of the knowledge or modify assets. Independent evidence reconciliation and owner decision not executed. Synthetic mode is fiction; owner-reported mode remains unverified. Actual monetization always false until a different independent process.
## Local run
Python 3.10+ stdlib. [demo](content_product_demo.py) uses a mock HTTPS response, existing bridge, explicit synthetic authored content, scope declarations, checklist, pending and synthetic feedback:
```bash
python3 workflows/knowledge_value_chain/content_product_demo.py --out /tmp/zhul-k05-k06-demo
python3 -m unittest discover -s workflows/tests -v
```
New output folder only. Report includes bridge_report, content_request, content_pack, product_request, product, observation, pending, feedback; three drafts plus checklist.md. Expected synthetic numbers: 1,000 unique exposed, 80 interacted, 20 qualified, 4 paid, CNY 200 receipts, 20 refunds, 10 fees, 30 other costs, 2h × 50 labor, net 40; qualified-to-paid 20%; fictional threshold evaluation 10 qualified/3 paid/net >=0. These are test data, not income or target expectations.
Real local trial after gates: owner chooses actual permitted knowledge, complete K03/K04.5 and independent security/source review. Get exact bridge report, review and authorize specific draft use; copy only the corresponding request structure from demo privately, replace every synthetic field with actual declarations/evidence. Use manual Content Assistant instructions with a separately authorized actual compatible host. Supply genuine editor output, exact hash and scope; never invent review or metrics. Run each command independently (new folder each):
```bash
python3 workflows/knowledge_value_chain/content_product.py content --input /private/content-request.json --out /private/content-result --confirm-local-read
python3 workflows/knowledge_value_chain/content_product.py product --input /private/product-request.json --out /private/product-result --confirm-local-read
python3 workflows/knowledge_value_chain/content_product.py feedback --input /private/feedback-request.json --out /private/feedback-result --confirm-local-read
```
Input shape is as table states; use demo report's corresponding objects as template (not real data). Feedback first set observation:null; later only actual authorized reported observations, same product and experiment. Keep old artifacts intact; changing content/product/scope requires new hash and re-review, not overwrite. Actual publication, payments, test participant data, contracts and source license handled separately by owner. Public content draft ≠ publish approval; commercial product draft ≠ selling permission. Outputs are pending independent assessment even if tests pass. No actual real source, model, social accounts, customer validation, revenue or release in this PR. [CF/KP evaluations](../../evals/content-products-001/README.md).

## Integration pilot supplement
Use [real knowledge pilot](real-knowledge-pilot.md) with explicitly supplied UTF-8 or an approved actual URL; both converge on the same bridge report. Separate supplied-text synthetic demo tests no HTTP attribution. Outputs outside repository enforced. [ADR-0017](../../docs/adr/0017-phase4-integration.md) records #9/#10 disposition; no duplicate implementation promoted.

## Product format selection (owner-endorsed Draft)
[One Knowledge, Multiple Products](../../docs/knowledge-product-format-strategy.md) defines format selection by user need, value and verification rather than default Excel/checklist. RKP-002 internal manual image/PDF prototype experience is distinct from the existing checklist CLI contract. No schema, renderer, runtime, permission or publication change; real feedback pending.

## Product design standard (Draft governance)
Follow [ZHUL Knowledge Product Design Standard](../../docs/knowledge-product-design-standard.md) and [design/acceptance template](../../templates/knowledge-product-design-template.md) for manual prototypes and future approved product-format work. Gate IDs are product design checks, not replacements of K06 CLI, KP-001, CF-001 or A01–A07. No automated renderer, schema, release or rights change.
