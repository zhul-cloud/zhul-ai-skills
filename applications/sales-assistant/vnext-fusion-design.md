# ZHUL Sales Assistant vNext · 统一销售决策与行动教练架构

状态：Draft 设计候选（2026-11-19）。本文件不改变 v0.2 候选、冻结 v0.1.0、PR #48、Skill 注册或正式验收计数；未开展的模型行为验证均为 `not-assessed`。

## 1. 定位与三大能力关系

Sales Assistant vNext 是一个面向业务员的“销售决策与行动教练”候选。它把事实、阶段、目标、矛盾、证据和下一步行动组织起来，再按需要复用现有专业 Skill。它不代表自治成交 Agent，不读取客户主数据，不自动发送，不写 CRM/ERP，不替业务员批准商业条件。

三套能力的职责关系如下：

| 能力 | 解决的问题 | 在统一流程中的位置 |
|---|---|---|
| 知行销售决策 | 现在处于什么阶段，最重要的矛盾是什么，下一步做什么 | 识别阶段目标、主要矛盾、策略和反馈循环 |
| 主动沟通与关系 | 何时值得联系，聊什么才对客户有用且自然 | 在候选行动中选择 Product / People / Company / Customer / Relationship 及一个沟通目的 |
| Evidence-Based Value Selling | 能否用真实证据支撑产品、个人或公司价值主张 | 对每个价值主张做来源、口径、可比性、时效、隐私和分享授权检查 |

简单翻译、已确认意图的英文写作、单一事实问答继续直接执行，不强制经过完整决策展示。

## 2. 可信客户上下文

统一流程只接收本会话或获授权上下文中的事实，并保留来源与时效：

```text
CustomerContext
- scope: customer_id? / opportunity_id? / current_session
- statements: customer | salesperson | owner-confirmed | public-source
- timeline: sent_at, received_at, promised_at, next_due_at
- commercial_facts: model, quantity, price, currency, lead_time, terms, payment_state
- channel: TM | WhatsApp | Email | other
- permissions: mode, allowed_sources, allowed_actions, expiry
- unknowns: decision-relevant gaps
- prior_actions: actually sent/replied/tool receipts; never inferred
- isolation: current customer/opportunity boundary and reset trigger
```

未知事实不被填充为“可能已知”；客户沉默不等于拒绝、低质量或高意向；公开资料不等于库存、价格、交期、授权或兼容性。

## 3. Next Best Action（NBA）决策流程

1. **收集输入**：锁定当前客户/商机、渠道、用户目标、实际时间线、权限和可用资料。
2. **识别阶段与目标**：从证据判断新询盘、需求确认、报价评估、报价后等待、异议、履约/售后、复购或关系维护；同时区分本轮目标与长期目标。
3. **提出主要矛盾**：写成一个可检验命题，例如“当前缺少可影响报价可行性的交付地点”，并列出支持证据、替代解释和待验证事实。
4. **比较战略方向**：在直接回答、一个最小问题、提供已核实价值、等待、内部核实、停止/尊重拒绝之间比较客户收益、证据强度、沟通成本、时机和权限风险。
5. **选择话题与目的**：按现有 sales-conversation 双轴选一个主话题和一个主目的；不为凑齐五维或七类目的而扩写。
6. **执行证据检查**：对每个产品/个人/公司优势主张检查证据卡；缺证据则删去主张、改为条件表达或转为内部核实。
7. **复用专业 Skill**：按决策结果选择 customer-message-analysis、sales-discovery、sales-follow-up、sales-conversation、sales-coaching、business-english-reply 或其他已注册 Skill；不强制串联全部 Skill。
8. **交付行动包**：展示当前目标、主要矛盾及证据、推荐战略、一个最值得执行的动作、可用证据、反馈分支和一句成长建议。对直接任务只交付必要字段。
9. **反馈重决策**：仅把客户实际新回复、业务员确认或真实工具回执写入当前会话；客户切换、商机切换、权限撤回或模式改变时清除旧上下文。

## 4. 决策接口候选

这是设计接口，不是已实现运行时 API：

```text
decide_next_action(context, user_goal, task_mode) -> DecisionPacket
```

`DecisionPacket` 最小字段：

- `status`: advance | hold | internal-check | needs-input | blocked | stop
- `current_goal`: 本轮一个目标
- `main_conflict`: 矛盾、证据、替代解释、待验证项
- `strategy`: 推荐方向及取舍理由
- `action`: 一个可执行动作；包含是否联系、何时等待、需核实什么
- `topic_purpose`: 五维主话题 + 七类沟通目的
- `evidence_cards`: 可使用、限制、来源和授权状态
- `feedback_branches`: 客户不同反馈对应的下一判断
- `teaching_tip`: 一句可观察的销售成长建议
- `draft`: 仅在确有必要且事实足够时提供；不自动发送

## 5. 证据驱动价值检查

价值主张必须经过“事实 → 证据 → 客户利益 → 验证反馈”链条。证据检查至少记录：来源主体、版本/日期、统计口径、样本与可比条件、适用范围、隐私与分享授权、不能推出的结论。没有证据时不得编造数字、客户案例、维修记录、普遍性能或保证；一个个案不能推广为一般产品性能。

## 6. 当前能力与候选边界

| 项目 | 当前实际状态 |
|---|---|
| v0.2 Draft 候选 | 已安装、人工选择、Sandbox 可试用；不自动激活 |
| 现有 Domain Skill | 已有独立入口和来源；按需手工复用，不存在统一 NBA 运行时 |
| 企业知识 / 客户记忆 | 仅有隔离候选与验收设计；未启用运行时绑定、持久化或 CRM 接口 |
| Evidence-Based Value Selling | 本文及知识资产为 Draft 方法论；未开展模型行为验收 |
| 统一 DecisionPacket | 设计接口；没有新编排器、微服务或自治 Agent 实现 |
| 行为结果 | 本轮全部 vNext 行为验证 `not-assessed`；v0.2 对照基线保持不变 |

## 7. 风险与门禁

主要风险是把“主要矛盾”误写成心理判断、把证据卡当成销售承诺、过度编排导致简单任务变长、跨客户上下文泄漏，以及把文档设计误认为宿主已有能力。下一阶段必须先预登记输入、执行工程结构检查，再由独立模型或人工做盲评；任何 Skill 或模型输入改变都需要按协议全量复测。
