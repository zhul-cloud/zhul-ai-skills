# Sales Lifecycle Knowledge Map v0.1.0
Phase 4-K02 · Draft training/design reference, 2026-11-15. ID K-SALES-003. 来源仅为本仓库已有候选设计与执行参考，详见末尾固定输入。非 Fouwell 已批准 SOP、CRM 阶段、强制流程或运行指令；实际维护人 unknown，独立验证 not-run，企业授权 not-applicable（通用设计，不授予业务权限）。

## Overview
客户旅程比单一商机更长：开发 → 接待与需求 → 报价 → 跟进/谈判 → 成交交接 → 履约/售后 → 客户经营与新商机。实际可从任一场景进入，阶段不是强制顺序；关系与交易双轨持续判断。服务问题优先，不把客户友好、付款截图或历史交易视为当前成交事实。
```mermaid
flowchart LR
 D["Development<br/>客户开发"] --> I["Inquiry & Discovery<br/>接待 / 需求"] --> Q["Quotation<br/>报价"] --> N["Follow-up & Negotiation<br/>跟进 / 异议"] --> C["Closing<br/>成交交接"] --> F["Fulfillment & Service<br/>履约 / 售后"] --> G["Growth<br/>客户经营"]
 G -.->|真实新需求| I
 N -.->|证据变化| I
```
教学场景图，非交易状态机；人确认实际状态与下一步，拒绝/约定/无新价值时可停止或待办，不假设调度或执行业务操作。

## 场景知识导航
| ID | 场景/价值 | 证据与判断 | 现有权威参考 | 输出与边界 |
|---|---|---|---|---|
| J01 | 客户开发 | 有相关客户线索、联系许可、真实供应价值 | [客户开发指南](../../skills/domain/customer-development/references/development-playbook.md) | 合适接触建议或停止，不自动外发 |
| J02 | 新询盘接待 | 先回应明确问题，识别重要未知 | [客户解读](../../skills/domain/customer-message-analysis/README.md)、[主动询盘旅程](methodology/proactive-inquiry-journey.md) | 真诚接待；不虚构公司资质 |
| J03 | 需求确认 | 型号、数量、用途、需求约束未知则核实 | [需求挖掘](../../skills/domain/sales-discovery/SKILL.md) | 一次解决关键缺口；不猜兼容性 |
| J04 | 报价沟通 | 经授权和核实的价格、库存、交期及交易条件 | [英文表达](../../skills/domain/business-english-reply/README.md) | 保真草稿；内部未核实项分离 |
| J05 | 跟进 | 实际触达、回复、约定和新价值 | [双轨模型](frameworks/follow-up-dual-track.md)、[主动询盘旅程](methodology/proactive-inquiry-journey.md) | 条件化下一步、等待或停止；无固定节奏自动执行 |
| J06 | 异议谈判 | 明示顾虑、证据和可比性 | [异议冰山](frameworks/objection-iceberg.md)、[长期价值谈判](methodology/value-negotiation.md) | 诊断真实障碍，授权条件内选择；不自动让价 |
| J07 | 成交交接 | 就绪条件、真实到账及待办分离 | [成交就绪](frameworks/closing-readiness.md)、[成交指南](../../skills/domain/deal-closing/references/closing-playbook.md) | 人工核实与交接；不将 PI/付款截图当到账 |
| J08 | 履约售后 | 实际授权状态、投诉与证据 | [JY-02 产品走查](../../applications/sales-assistant/user-journey.md) | 先解决问题，不编造发货、退款或保修；完整领域 SOP/技能仍为缺口 |
| J09 | 客户经营 | 经确认的合作历史、真实相关需求与许可 | [价值匹配模型](frameworks/customer-value-match.md)、[客户开发指南](../../skills/domain/customer-development/references/development-playbook.md) | 新机会重新核实商业条件；不自动续用旧价格/库存 |
贯穿全程：[沟通模型](frameworks/README.md)、[HCQC](../../docs/human-communication-standard.md)、[案例库](cases/README.md)。陪练与客户实操隔离；简短翻译及低风险明确任务不强制套用表格。

## 动作、质量、证据分离（教学设计）
动作：本轮最小必要工作。质量：有没有准确回应需求、带来真实价值、遵守授权，保持自然表达。证据：可以支持何种下一步，不能以完成动作或客户态度替代真实证明。每次选择一个关键下一步，未实际完成的事情明确标为计划；保留必要未知。该教学结构不改变外部 CRM 阶段定义、触达规则或企业业务权限。

合成示例：询问 AX-7 后库存未知，即使已发送回复也只代表沟通已完成，不能确认库存或报价就绪。客户发付款截图，说明收到一项待核实证据，须等财务确认再判断后续；旧机会价格不跨机会复用。案例来自设计推演，不是实测。

## Fixed design sources
在 K01 分支快照 a95b00bc6511cc618d391b50410972d27ddbef56 中回读：PX-02 user-journey.md blob 4c16e1330d79478401b0994529a072544242f952；proactive-inquiry-journey.md blob 853753e7c6ca51cf8de256457fa523aed4bea189；proactive-sales.md blob 23978ffca866c00977158c5654750cbc0b6a1ffe；PX-03 personalization-spec.md blob 59f154741079538f7d18c42b333d76d6a51995a4。以上为编辑来源固定记录，不是实际 Skill 加载；其他链接仅为导航。后续按独立知识增益评估与企业实际 SOP 审批验证，不改 SA/SAI 冻结。

## 企业实践引用（Fouwell）
[负责人确认的 Fouwell 五套 SOP v1.0](../../profiles/enterprise/fouwell/sales-sop-authority.md) 是企业业务权威源；本通用 J01–J09 场景不是企业 Stage，不覆盖 D/S/F/A/G 阶段编号及实际 Gate。SOP 内部差异需负责人澄清，候选运行映射和实测另行评审。保持通用 Skill 与企业流程独立。

权威优先级更新：负责人确认五份详细 Excel 为准，简洁总图仅供展示；企业详细 D/S/F/A/G 阶段编号优先于简图。通用 J 场景与企业阶段仍保持区分。
