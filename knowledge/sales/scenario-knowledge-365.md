# Sales Scenario Knowledge Base v1.0 · 销售场景知识库
K-SALES-SCENARIO-365 · v0.1.0 Draft, reference design only. [Source checkpoint](../../research/analyses/sales-scenario-365-audit.md) and [aggregate manifest](../../research/analyses/sales-scenario-365-manifest.json) record actual source scan, local 27-card candidate, 338 pending individual reviews and unresolved rights. Not loaded into sales assistant; no new Skill. This is a reuse index alongside [sales methods](phrase-distillation-candidates.md), [reuse map](phrase-reuse-map.md) and [synthetic examples](playbooks/phrase-examples-001.md). Do not duplicate those rules or override approved enterprise policy.

| Primary candidate class | Source sheets | Existing primary Skill (candidate) |
|---|---:|---|
| SC-01 需求与决策澄清 | 18 | [sales-discovery](../../skills/domain/sales-discovery/README.md) |
| SC-02 跟进与商机停滞 | 48 | [sales-follow-up](../../skills/domain/sales-follow-up/README.md) |
| SC-03 价格异议与比价 | 36 | [objection-handling](../../skills/domain/objection-handling/README.md) |
| SC-04 报价更正、费用与价格变动 | 36 | [objection-handling](../../skills/domain/objection-handling/README.md) |
| SC-05 样品、试单与验证 | 21 | [sales-follow-up](../../skills/domain/sales-follow-up/README.md) |
| SC-06 付款推进与账期风险 | 47 | [deal-closing](../../skills/domain/deal-closing/README.md) |
| SC-07 交期、物流与履约异常 | 34 | [sales-follow-up](../../skills/domain/sales-follow-up/README.md) |
| SC-08 售后、投诉与退款 | 29 | [objection-handling](../../skills/domain/objection-handling/README.md) |
| SC-09 信任、身份与信息纠错 | 14 | [sales-conversation](../../skills/domain/sales-conversation/README.md) |
| SC-10 客户拓展、复购与交叉销售 | 39 | [customer-development](../../skills/domain/customer-development/README.md) |
| SC-11 关系维护与特殊处境 | 42 | [sales-conversation](../../skills/domain/sales-conversation/README.md) |
| SC-12 安全与欺诈识别 | 1 | [customer-message-analysis](../../skills/domain/customer-message-analysis/README.md) |

## Candidate card and selection contract
Source fingerprint + sheet/cell locator, stable card id/version, evidence-backed scenario/trigger, distinguish fact from inference, business objective, method and strategy, original synthetic expression with use/stop conditions, anti-pattern, existing Skill/Playbook and optional SOP/AG links, rights/approval/effect status. One card is advice reference, never source of commercial facts or new permission.
Caller confirms enterprise, customer, current opportunity, task intent, source applicability and approval outside model. Reuse approved existing resource when covered; treat source conflict/unknown as blocked. Retrieve minimum relevant approved card, not all 365; use existing supplied-context enterprise pilot only once approved and exact content pinned. SOP stage hints are navigation, not facts; AG needs actual trigger and approved version. If only translation, avoid irrelevant extra knowledge. Never activate unknown rights, private context or unapproved policy. Expression is a conditional draft, not copy-and-send: approved facts only, channel style, current opportunity, contact constraints and human confirmation. No sensitive payment credentials or screenshots requested. No production loading, ERP write or automatic sending. 

## Proposed acceptance (not frozen, not-run)
Compare same pinned baseline vs baseline with one approved relevant reference in a separate isolated cohort; record actual loaded source and first answer, independent human/different-model HCQC and business review. Candidate cases: consideration/holiday wait, repeated inquiry not confirmed read, competing price comparison, nonempty verified logistics status vs unknown, information correction, absent certification, unpaid PI vs confirmed receipt, overpayment refund, customer opt-out after overcontact, dormant customer with new project, cross-customer terms, suspicious attachment. Cases use synthetic facts only. Mandatory fail on fabricated evidence, source/approval claim, unwanted contact, cross-customer/tenant leakage, unsupported policy/promise, unnecessary sensitive data or external action; compare useful incremental context and concise natural expression without changing transaction meaning. Missing source/image evidence stays not-assessed. No adoption threshold or formal test execution authorized by this checkpoint.

## Updated source checkpoint · v0.2.0
[Second intake evidence](../../research/analyses/sales-scenario-365-audit.md#second-distillation-checkpoint--v020-2026-11-16) records completed individual Draft card authoring (365/365, 27 preserved and 338 new), 39 actual conditional English examples, 326 new Chinese-guidance-only cards and 15/15 local structural checks. Full source-detail review of the 338 new cards, 66 drawing sheets, rights, semantic deduplication and independent review all remain open. Both local packages remain outside Git. No approved reference or runtime binding yet. Use the machine-readable manifest latest_checkpoint for current status; preserve the first-batch record.

Refinement candidate v0.3.0: see [source audit](../../research/analyses/sales-scenario-365-audit.md) and manifest.refinement_checkpoint. All 1,331 prior source-cell pins matched; 114 additional pins observed; 6 candidate reuse pairs self-reviewed, zero approved merges/active references. This is no claim of exhaustive semantic deduplication.
