# vNext 能力复用与增量差距审计

状态：Draft；本审计只覆盖设计候选，不代表已加载、已集成或行为通过。

## 直接复用

| 资产 | 复用方式 | 约束 |
|---|---|---|
| `sales-conversation` | 五维话题 Product / People / Company / Customer / Relationship 与七类沟通目的 | 只选相关主话题/目的；不强制凑全 |
| `sales-discovery` | 事实提取、需求类别、最小验证问题 | 不把关联需求写成事实，不做成交概率 |
| `sales-follow-up` | 时间线、接触门禁、hold/stop、反馈分支 | 沉默不等于心理结论，不无限跟进 |
| `customer-message-analysis` | 原文、明示需求、推断和未知分离 | 不做身份背调或实际发送 |
| `business-english-reply` | 已确认意图到渠道适配英文表达 | 不新增价格、交期、资质或承诺 |
| `sales-coaching` | 证据范围、可观察行为、一个改善动作 | 不以模型陪练代替业务效果 |
| HCQC | 真实性、语义保真、自然、渠道适配、非强推 | 需要人工/独立评审 |
| Capability Permission Model | 生命周期、Sandbox/Practice、L0-L3 和撤回规则 | 文档不构成宿主强制权限 |

## 轻量增强

| 增强点 | 最小变更候选 | 不做的事情 |
|---|---|---|
| 统一决策语言 | `Next Best Action` Framework 与 `DecisionPacket` 字段 | 不新增编排器或自治 Agent |
| 证据价值检查 | Evidence-Based Value Selling 方法论与 Evidence Card 模板 | 不导入企业案例、CRM 或知识运行时 |
| 业务教学 | 输出一条可观察成长建议 | 不评分、不做员工管理决策 |
| 上下文隔离 | 复用现有 handoff/personalization 设计，明确客户/商机切换时重置 | 不启用持久化记忆 |

## 确实缺失

1. 统一 NBA 的实际宿主执行接口和结构化回执。
2. 证据卡的企业来源登记、分享授权和失效复核流程。
3. 跨模型/宿主的独立行为与 HCQC 盲评证据。
4. 经批准的企业知识、客户记忆和事实来源适配器。
5. 业务效果对照数据；不能用模型自评或工程通过替代。

## 采用判断

当前选择 **Adapt / Distill**：内部复用现有 Skill 与知识，蒸馏一个小型证据方法和决策框架。暂不 Build 新运行时；若后续真实验收证明需要统一接口，再以独立 ADR、固定版本、回滚和全量复测为前提进入最小实现。
