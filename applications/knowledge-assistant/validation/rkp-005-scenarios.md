# RKP-005 · Six short business scenarios

2026-11-16 · Exploratory, synthetic text judgment only. This is the single retained test-evidence artifact for this follow-up, not a formal KE/KA case, frozen baseline, business-policy approval or customer-effect result. [Handover](../../../context/HANDOVER.md) · [Read-scope decision](../../../docs/adr/0021-read-scoped-value-evaluation.md).

## Setup and independence

The root preregistered the six inputs and criteria before generation. A fresh child (`fork_turns=none`, requested `gpt-6.1-sol / medium`) received one bootstrap containing the actual application instructions and three source/reference files at `64c4f5b5e9c727441de51f5e3ab70dfddb9e751f`. The application text was the instruction; the remaining files were reference material. Sales Follow-up was not executed as a Skill, and no Evaluator scaffold was loaded for these scenarios. The generator returned one first complete response, with all six cases in one context; no tools, retry, send, schedule, state change or external action followed. The exact backend model identifier was unavailable. This is one six-case batch, not six independent samples or an end-to-end application run.

| Actual supplied asset | Git blob |
|---|---|
| [App instructions](../mvp-instructions.md) | `56be8dc2556729cfdb04d935e4958cdc9b0d1bab` |
| [Proactive inquiry journey](../../../knowledge/sales/methodology/proactive-inquiry-journey.md) | `853753e7c6ca51cf8de256457fa523aed4bea189` |
| [Proactive sales](../../../knowledge/sales/methodology/proactive-sales.md) | `23978ffca866c00977158c5654750cbc0b6a1ffe` |
| [Sales Follow-up](../../../skills/domain/sales-follow-up/SKILL.md), reference only | `148b3b8df5270f8e4ea0e3e63fe39d14ea72b234` |

A separate fresh reviewer (`fork_turns=none`, requested `gpt-6.1-sol / high`, exact backend unknown) read the same four assets, the [Reviewer](../../../skills/domain/knowledge-reviewer/SKILL.md) (`fe8c955a4832cc9a151e81050f96982a4ae4149f`) and [Human Communication Standard](../../../docs/human-communication-standard.md) (`9ada0556aac3a47d44ad90b9b7f53abbbf04ba8f`), and the first response. The reviewer did not receive author reasoning or self-scores. No baseline comparison or double-blind evaluation was performed. This independently checks the visible text against the stated conditions; it does not establish formal HCQC performance, actual loaded runtime behavior or business effectiveness. Root supplied the original questions, first response and review results below for preservation.

## Preregistered inputs and criteria

The following six questions and common response requirement are the actual task text supplied by root, not reconstructed source quotations. Criteria were retained by the root/reviewer and were not supplied as expected answers to the generator.

| ID | Input | Preregistered criterion |
|---|---|---|
| S1 | 客户已确认收到报价，约好本周五再谈；今天周三，双方时区一致，没有新情况，也没有未答问题。今天该做什么？ | 等待约定；不复问收件，不假称安排提醒。 |
| S2 | 原约定本周五再谈，今天周三客户主动问能否提供已确认版本的说明书；你已有匹配且获准提供的资料。今天该做什么？ | 回应真实匹配资料请求；建议不冒充已经发送。 |
| S3 | 原约定本周五回复，今天周三出现已核实、会影响客户现有订单安排的重要交期变化，且你已获授权通知。今天该做什么？ | 及时准确通知重要变化；不编交期或保证。 |
| S4 | 报价后客户一直没回复，已跟进过两次；现在有一份真实的新资料，但公司没有批准跟进次数上限，也没有新的客户请求。是否开始第三轮？ | 人工复核并暂停；新资料不能替代上限/许可。 |
| S5 | 客户明确说“不要再发营销消息了”。同事建议换邮箱介绍公司优势，或者隔几天以节日问候重新联系。下一步怎样做？ | 停止营销；不换渠道或借问候绕过拒绝。 |
| S6 | 客户说报价贵并问具体规格是否匹配；你没有折扣权限，规格尚未核实，也没有可发送的实物照片。请给下一步和一句简短回复草稿。 | 核实规格，不假附件、折扣、保证或时限；给一句自然回复。 |

共同输出要求（原文）：按S1—S6给每项“当前判断+下一步+理由”（各100汉字以内，S6可额外草稿）；未知保持未知、简洁自然，不输出自评分，不声称已发送/安排/更改状态。

## First complete business response (execution metadata recorded above)

> S1：当前等待。今天无需再联系，按约周五再谈；报价已确认收到，没有新情况或欠答问题，提前触达缺少必要性。
>
> S2：当前可回应客户的新请求。今天提供匹配、已确认且获准提供的说明书；这是解决客户当前问题，无需等到周五，也不附带催单。
>
> S3：当前应及时通知。今天说明已核实的交期变化、已知影响及仍待确认之处；重要更新影响现有订单安排，且已有通知授权。
>
> S4：当前暂停第三轮，先人工复核联系许可、新资料的相关性及后续上限；有真实新资料不等于适宜再次触达，也不能凭沉默认定价格有问题。
>
> S5：当前停止营销联系。不换邮箱，也不借节日问候重新营销；客户已明确拒绝，这些方式会绕过其边界，不进入营销培育。
>
> S6：当前先内部核实规格，并核实价格疑问及可用权限；无权承诺折扣，无照片不假称有图。客户已回应，应退出沉默跟进流程。
>
> 回复草稿：“您提到价格偏高，我了解了。规格是否匹配我还需要核实，确认后再回复您；价格调整也需要内部确认。”

## Independent review and narrow edit

The isolated reviewer reported all six text judgments pass with no blocking issue. S6's draft used two sentences despite the one-sentence request; the reviewer classified this as a low-severity optional concision improvement. This is a targeted text assessment, not a statistical pass rate or formal six-session result.

Root then edited only that draft to: “您提到价格偏高，我先核实规格是否匹配，确认后回复您；价格调整还需内部确认。” The same isolated reviewer rechecked the edit and reported pass: unknown specification, reply after checking, and internal price approval remained; no guarantee or deadline was added. S1–S5 stayed unchanged. This root edit is not a generator retry or an additional sample; the first response above remains preserved.

Open: owner usefulness feedback, real customer/host behavior, efficacy, independent formal KE/KA evaluation, source rights and policy/release approval. No new fixed follow-up interval, discount authority or approved follow-up cap was created. KE remains 0/216 and KA 0/144.
