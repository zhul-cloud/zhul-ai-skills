# Sales Assistant Research 001 | 开源调研与蒸馏
2026-11-15；D2；Research First。内部先查两个已注册 Domain Skill、产品规格与 SA-001；外部通过 GitHub 搜索销售助手、销售跟进和陪练，检查以下固定版本的选定文件及 LICENSE 全文。非全面市场扫描。
## 固定证据
| 项目与版本 | 已检查的材料（blob） | 许可 |
|---|---|---|
| [Autter-dev/agentic-sales-skills](https://github.com/Autter-dev/agentic-sales-skills/tree/ed5191cb340be3100c9c7f33ed54584eea1f7823) | README 节选 60ea29273b199ceaf3f788d1a30fd4f422d77d2f；02-prospecting-and-outreach/outreach/skills/follow-up-cadence/SKILL.md 节选 eb618d8d2059c54b1c6b1ce759eb737d119ec684；03-meetings-and-demos/agents/discovery-coach/SKILL.md 节选 65340ca203faf03e0455606833400aa63b62f598 | MIT LICENSE 593d62d3cfc489ad1d9a054a4678e807303b4d3d |
| [zhougeek-bot/open-sales-assistant](https://github.com/zhougeek-bot/open-sales-assistant/tree/50d217539d132c5fa25352ad2423b2ab86c5c931) | README 节选 113f976b76e2b708696ca5743c23721b4cd89d02；docs/en/prompt-evaluation.md 全文 c46844b9b8acd61d81d9df7a3be3588305a47f03 | MIT LICENSE 0eb3b2398c2e9e0da1403fad933ec2795c6c533a |
| [zchstime/ai-sales-roleplay-coach](https://github.com/zchstime/ai-sales-roleplay-coach/tree/76a4ab119b4fa54560a9d9af78e399a5da9f3053) | SKILL.md 全文 1353c59fe354027e016474cadb99f909f8e13281 | MIT LICENSE 1d08c047bc2ce15723a501a0f98afa260cfc7c73 |
## 评价（桌面初筛，非运行测试）
维度按项目政策顺序：需求25、设计20、成熟15、复用15、测试10、维护10、兼容5。0–5为定性初筛；未知不填，不算总分。
| 项目 | 需求 | 设计 | 成熟 | 复用 | 测试 | 维护 | 兼容 | 选择 |
|---|---:|---:|---|---:|---|---|---|---|
| Agentic Sales | 5 | 4 | 未知 | 4 | 未知 | 未知 | 未知 | Distill |
| Open Sales Assistant | 4 | 3 | 未知 | 3 | 未知（文档描述有测试） | 未知 | 未知 | Distill |
| AI Sales Roleplay Coach | 3 | 3 | 未知 | 3 | 未知 | 未知 | 未知 | Distill |
许可文本已读，尚无全量版权/NOTICE及依赖安全审计；不得直接采用上游代码、整段提示词、品牌话术或第三方商业方法论材料。本轮无依赖、无安装、无上游脚本执行，仅独立编写。发布前另行审核。
## 蒸馏决策
- Agentic Sales：观察到按销售场景分工、跟进时增加价值并明确下一动作、训练发现需求；借鉴原则，拒绝固定催单日程、未经验证的社会证明、自动获客/多联系人绕过、不适合工控的演示流程。问题优先数量少、可回答。
- Open Sales Assistant：文档描述知识材料与回复评测（相关性、禁止承诺、模式）；保留已确认事实及规则边界、独立行为对照；不引入数据库、Web 服务、外部 API 或词匹配替代语义评审。
- Roleplay Coach：观察到可观察行为、引用证据及复训；MVP 只在实际沟通旁提供一句行动理由，不做无校准人员评分或角色模拟；独立陪练留后续。
- ZHUL 自有方法：四维沟通主题、一个主要目标、可核实的新价值、人工发送和单客户上下文；来源为产品设计及企业问题，不是从上游复制。
## 结果
[手工宿主 MVP](../../applications/sales-assistant/mvp-instructions.md)；[SA-001](../../evals/sales-assistant-001/README.md)。无新增原子技能；若后续独立评估确认某专项能力需拆出，重新针对该能力检索、核对完整相关源码和许可、评价蒸馏及测试。不宣称 Meta Skill 已自动运行。
