# Sales Conversation Research 001
日期：2026-11-15。专项研究，Draft。内部先查 customer-message-analysis、business-english-reply、销售助手 MVP、SA-001；目前没有独立行为结果证明必须拆分。本次按负责人授权编写隔离候选，验证后才决定是否接入应用。
## 固定来源
[Autter-dev/agentic-sales-skills](https://github.com/Autter-dev/agentic-sales-skills/tree/ed5191cb340be3100c9c7f33ed54584eea1f7823) 固定 commit ed5191cb340be3100c9c7f33ed54584eea1f7823。本轮完整读取：
- 01-preparation/positioning/skills/positioning-messaging/SKILL.md，blob 94d62ef76a46ed83099aa17422e050c296fd2f78。
- 02-prospecting-and-outreach/outreach/skills/follow-up-cadence/SKILL.md，blob eb618d8d2059c54b1c6b1ce759eb737d119ec684。
- 03-meetings-and-demos/skills/discovery-call-prep/SKILL.md，blob 81fe4d931d954c4dc3386158b05f282779ba3e09。
- LICENSE 全文，MIT，blob 593d62d3cfc489ad1d9a054a4678e807303b4d3d；上游 registry 已登记。
本轮定向代码检索未返回结果，继而核查已知项目树及全文；不是全面开源市场调研。
## 定性初筛（0–5）
| 对象 | 需求25 | 设计20 | 成熟15 | 复用15 | 测试10 | 维护10 | 兼容5 |
|---|---:|---:|---|---:|---|---|---|
| positioning-messaging | 4 | 4 | 未知 | 4 | 未知 | 未知 | 未知 |
| follow-up-cadence | 5 | 4 | 未知 | 4 | 未知 | 未知 | 未知 |
| discovery-call-prep | 3 | 3 | 未知 | 3 | 未知 | 未知 | 未知 |
观察：定位技能将不同受众阶段与价值、证明、行动关联；跟进技能强调新角度、前次交互和停止；发现技能按优先次序选择问题。未运行，无综合评分。许可证已读，不代表完整版权/依赖审计；不复制上游提示词、例子、代码或第三方商业框架材料，不执行上游工具。Distill（独立重写），正式发布前仍需审核。
## 蒸馏及边界
采用用户原有四维主题（产品、自己、公司、客户），基于已确认信息选择当轮最相关话题、检查可证实价值或尚未回答的决策问题、选择低摩擦行动；新技能聚焦“聊什么、为什么、期待得到什么”。不承担整套市场定位、全面需求诊断、多日触达计划、价格谈判审批、语言生成或实际发信。拒绝照搬固定天数、未经核实社会证明、主动查CRM/联系人、夸大痛点。无价值、约定未到、拒绝时等待/停止。
## 验证计划
10个独立合成场景，比较相同模型及设置下无技能、销售助手原MVP、专项候选（MVP+明确手工加载本技能）三个条件。先探索每案一次，正式每案每条件至少三次；独立评审逐条引用证据，关键100%、功能≥90%，并比较候选是否实际减少无价值/重复提问、改善可执行性；不预设增益已证实。旧应用冻结不变；尚无模型会话、CI或商业结果。
[技能](../../skills/domain/sales-conversation/SKILL.md) · [案例](../../skills/domain/sales-conversation/tests/cases.md)
