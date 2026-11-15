# ZHUL Engineering Principles v1.0
状态：经项目负责人同意，纳入当前开发分支；随 PR 评审生效于主分支。
## 九大原则
| 类别 | 原则 | 强制要求 | 验收依据 |
|---|---|---|---|
| 架构 | Modular 模块化 | 独立职责与边界 | 可独立理解、测试 |
| 架构 | Standardized 标准化 | 统一接口、元数据、规范 | 静态校验与评审 |
| 架构 | Reusable 可复用 | 通用方法与企业政策分离 | 不硬编码企业专属规则 |
| 架构 | Composable 可组合 | 显式交接、依赖无环、最小组合 | 依赖图与组合计划 |
| 架构 | Evolvable 可进化 | 版本、反馈、回归与回滚 | 变更记录与验证证据 |
| 知识 | Self-Describing 自描述 | 模块清楚说明目的、输入输出与边界 | 模块 README 与元数据 |
| 知识 | Self-Documenting 自文档化 | 设计、接口、能力地图与实现同步演进 | 同一 PR 的文档变更与评审 |
| 知识 | Verifiable 可验证 | 明确验收标准、测试及结果 | CI、独立行为证据、宿主验证分别记录 |
| 知识 | Traceable 可追溯 | 来源、决策、版本和变更可回溯 | 固定来源记录、ADR、注册表与 CHANGELOG |
## Docs as Code
需求与设计 → 实现及文档同步 → 验证 → 评审与授权发布。文档属于交付物，不是事后补充；无须为简单改动机械编写复杂文档。不适用项记录理由。技术规则以规范、SKILL.md、registry 等权威文件为准，README 提供导航与解释。
## Definition of Done
变更范围和验收条件明确；实现与适用文档同步；自动检查和必要人工检查完成；外部来源及重大设计决策可追溯；未验证项明确列出。草稿开发完成不等于 verified 或发布。不得以文档或 CI 替代实际模型评估、宿主验证与发布授权。
参见 [文档规范](documentation-standard.md) 和 [ADR-0001](adr/0001-nine-engineering-principles.md)。

## 开放能力复用策略（九大原则的实施方式）
负责人认可 Open Source First、Reuse First、Contract First、Replaceable by Design、Evidence-Driven Evolution。先评估 Adopt/Adapt/Distill/Build，不增加或替代九大强制原则；适用于 Skill、Knowledge、Tool、Adapter、Workflow、Application 及其他研发资产。复用现有注册表与契约，固定实现版本、许可、安全、独立验证及回滚，不自动替换冻结资产。权威规则见 [开放能力复用策略](open-capability-strategy.md) 和 [开源治理](open-source-policy.md)。
