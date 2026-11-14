# ZHUL AI Skills Architecture v1.2

## 定位
ZHUL 是独立产品系列；GitHub 为唯一可信源，运行平台为消费端。Fouwell 是首个企业实例。

## 九大工程原则
| 原则 | 设计约束 | 验收 |
|---|---|---|
| Modular 模块化 | 单一职责，明确边界 | 可独立理解、测试 |
| Standardized 标准化 | 统一元数据、目录、输入输出及质量门槛 | 通过静态校验 |
| Reusable 可复用 | 通用能力与业务知识分离 | 不硬编码企业规则 |
| Composable 可组合 | 依赖显式化，禁止循环；不假定运行平台支持自动编排 | 依赖及交接输入输出明确 |
| Evolvable 可进化 | SemVer、测试、变更记录、可回滚 | 变更可追溯 |

| Self-Describing 自描述 | 模块定位和边界清楚 | README 与元数据 |
| Self-Documenting 自文档化 | 实现及知识同步维护 | 同 PR 文档评审 |
| Verifiable 可验证 | 验收标准及分层证据 | 检查、独立实验与宿主验证 |
| Traceable 可追溯 | 来源及决策留痕 | 研究记录、ADR 与版本 |

权威定义见 [九大工程原则](engineering-principles.md)。

## 分层
Core：思维、分析、决策；Domain：销售、采购、运营、管理；Enterprise：企业参数、政策、SOP。Meta：技能研发、评估与维护，作为横向研发层，仅依赖 Core/Meta，不承载业务运行逻辑。Domain 可依赖 Core；Enterprise 可依赖 Domain/Core；运行时业务层不得依赖 Meta。同层依赖须无环。企业敏感数据不得进入通用层。

## 目录
skills/core、skills/meta、skills/domain、skills/enterprise；docs 存规范；registry 存索引；templates 存模板；scripts 与 tests 存验证；.github/workflows 存 CI。空目录按需创建。

## 生命周期
采用 [九阶段生命周期](skill-lifecycle.md)；遵守 [开源借鉴规范](open-source-policy.md)。Research Hub 与上游注册表负责证据追溯。注册表维护版本、状态和依赖。平台适配在发布时处理，禁止假定 GitHub 提交自动安装技能。

## Runtime boundary (draft)
[Runtime protocol](skill-runtime-protocol.md) and [Composition protocol](skill-composition-protocol.md) define host-neutral invocation and bounded sequential cooperation. The reference compiler produces plans only, with explicit draft opt-in. No automatic model execution, installation or permission escalation. Composition registry is separate from skill dependency graph.

## Application boundary
[业务应用](../applications/README.md) 作为用户入口，复用 Input、Workflow、Skill、Output；不构成新的技能依赖层。命名与注册见 [应用标准](application-standard.md)。当前仅本地精确名称入口，不支持自动宿主触发。

## Host adapter
[Host adaptation](../hosts/README.md) packages approved or explicitly opted-in draft assets for platform-specific manual deployment. No automatic installation or sync. See [protocol](host-adapter-protocol.md).
