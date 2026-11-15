# One Knowledge, Multiple Products · 多形态知识产品策略 v0.1.0
状态：负责人认可产品方向，Draft 规范已随 PR #27 归并，真实产品效果与权利仍待独立验收。2026-11-16。
[现有 K05/K06 工作流](../workflows/knowledge_value_chain/content-products-feedback.md) · [开放能力复用策略](open-capability-strategy.md)。

## 原则
One Knowledge, Multiple Products：先定义受众问题、交付价值、使用场景及验证目标，再选择最小充分产品载体。知识资产与呈现形式分离，保留统一来源、知识版本、主张证据、适用边界及授权。不同产品各自版本化和审查；不用单一格式限制全部知识，不为数量重复创造资产，不默认制作全部形态。

| 载体 | 优先适用场景 | 验收重点 |
|---|---|---|
| PDF 手册 | 系统学习、参考、打印 | 内容保真、分页字体、可读性、实际工作示例 |
| PNG/SVG 知识图 / 卡片 | 快速理解、视觉传播 | 图中文字、概念关系、可读性、素材权利 |
| Excel / 飞书 / 清单 | 实际操作、持续执行 | 可编辑性、公式及输入边界、操作验收 |
| 音视频 | 示范、讲解 | 脚本证据、真实播放、视听素材权限 |
| AI Skill / 助手 | 个性化辅助 | 既有 Skill 生命周期、独立评估及宿主权限 |
| 组合产品 | 已证实跨场景需求 | 各组件兼容和一致性、维护成本 |

先采用已可用 AI 宿主及成熟生成能力；不增加渲染服务、MCP、自动发布或交易。维持现有 K06 本地 checklist 工程契约；此策略不是已实现的通用多格式生成器。正式扩展 schema 之前先以真实获准案例验证，不将手工产物冒充 K05/K06 CLI 产物。

## 生命周期和权限
需求假设 → 产品形态选择 → 内部原型 → 独立质量/权利审查 → 负责人批准的用户试验 → 反馈 → 版本迭代。区分阅读、衍生、内部体验、公开内容草稿、商业产品草稿、发布/销售权限。未经确认的第三方材料与衍生原型留在授权环境，不进入 Git、正式 catalog 或公开渠道。真实用户试验、成本、订单、退款及收益须有可追溯的同 cohort 证据，无观测为 pending。不得将原型、CI 或模拟测算称为商业成功。保留现有冻结和 A01–A07 门禁。

## RKP-002 内部体验记录（非敏感摘要）
负责人暂停 RKP-001 微信真实验证，先以用户主动提供的图片测试 ChatGPT 原生视觉，人工读取固定 Collector/Evaluator/Analyzer 等技能指令，完成可见知识采集、暂定价值判断和部分既有资产语义比较；不代表自动安装或正式独立评测。来源权利尚未核实。基于通用问题的独立内部设计实验实际制作一张知识模型海报和一份五页 A4 PDF 手册（含独立合成案例及操作工作纸），PDF 已渲染并目视检查缩略页，无正式效果或市场验证。不保存原图、原文、作者标识、候选内容、生成文件或实际私有数据到 Git。来源许可、候选审核、正式登记、实际 K05/K06 CLI、独立评测、公开/商业批准和真实用户反馈均未完成。用户内部体验后按反馈决定修订还是停止；不自动恢复在线采集。图片是用户提供的来源，不是在线适配成功。

## Design standard
[Knowledge Product Design Standard v1.0](knowledge-product-design-standard.md) and [design/acceptance template](../templates/knowledge-product-design-template.md) operationalize format choice, consistent brand, evidence, format-specific tests and user feedback. RKP-003 repeated the manual image/PDF prototype path; source rights and independent review remain open. Neither prototype series nor source bytes enter Git. No runtime or schema change.
