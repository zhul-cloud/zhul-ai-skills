# ZHUL AI Skills Architecture v1.3

## 定位
ZHUL AI Skills 是开放、模块化、可持续进化的企业智能能力操作系统（Enterprise Intelligence Operating System）。[项目愿景与边界](project-vision.md) 为长期方向。GitHub 是工程资产唯一可信源，企业业务事实由外部业务系统管理。Fouwell 是首个企业实践场景，不是通用运行依赖。

## 外部系统边界
ERP、CRM、OA 为独立系统，可选择通过输入输出契约与执行协议对接；目前未提供生产集成接口。ZHUL 不持久化真实客户主数据、订单、库存或财务。企业授权数据仅在允许环境处理；研发仓库仅保存经授权且复核脱敏的案例或独立合成案例。外部系统不得成为 Core、Domain、Workflow 或应用的必要运行依赖。

## 逻辑层级
Application（用户入口）；Orchestration（Invocation、Workflow、Runtime、Composition）；Capability（Core、Domain、Enterprise）；Infrastructure（Input、Output、Registry、Distribution）；Evolution（Research、Evaluation、Feedback、Regression，Meta 作为横向研发能力）。Host Adapter 横向连接四平台。此为逻辑视图，不表示每项均已自动执行或独立服务化。九大工程原则贯穿所有层级。

## 总体架构的两大体系（现有架构的展示口径）
[Intelligence Runtime / Skill Engineering 双体系总览](../README.md) 将原有 Application、Orchestration、Capability 归入业务运行视图，将原有横向 Evolution 与 Meta 研发能力归入研发进化视图。研发视图明确包含 [Research Hub](../research/README.md)、[Meta Skills](../skills/meta/README.md)、[Eval Engine / Eval Lab / Native Eval](../evals/README.md) 和 [Release & Evolution](release-protocol.md)。两者共享 Knowledge、Profiles、Input/Output、Registry、Host Adapter、Distribution、Docs/ADR/CI、模板与校验工具。受控研发交付供给业务能力，授权且脱敏复核的业务反馈进入研究、评估与回归；不构成业务运行对 Meta 的依赖，不表示自动多 Agent 流水线、生产接口或新增基础设施已实现。此为原有逻辑层的重新分组与可视化，不改变既有架构决策、接口、权限或门禁。

## 长期目标架构（规划）
[Target Architecture & Delivery Blueprint](target-architecture.md) 将企业知识体系、可选业务系统集成与跨部门应用纳入目标视图，Phase 4 文档基础与 K04–K06 离线 Draft 已经 PR #16 合并 `f096943`，后续 native/host/WeChat 及视觉工程经 PR #27 归并；真实验收开放，Phase 5–6 为候选分期。现有运行、研发体系及边界不变。ERP 独立拥有业务主数据和交易执行权限，知识及企业政策保持分离。当前不建设新自动检索设施或生产连接器，不默认加载企业配置；具体实现须经独立需求证据和评审。

## Knowledge Collaboration · 知识协作（逻辑视图）
[知识协作架构 v1.0](knowledge-collaboration-architecture.md) 与 [ADR-0014](adr/0014-knowledge-collaboration.md) 明确个人、企业、外部知识来源经研发工程筛选蒸馏后形成版本化参考资产；Skill 独立执行与验证，ERP 独立承载商品档案/业务事实。非生产调用链，不新增自动同步、检索或运行时依赖。

## 当前工程状态
[Phase 4 集成矩阵](phase4-integration-acceptance.md) 记录已合并工程草稿：多格式文本/侧车、mock HTTPS 与提供文本入口、六项知识工程 Domain、知识助手单步计划、手工内容草稿及产品/反馈 CLI。注册表共 38 项 Draft（Core 12、Domain 17：销售 11 + 知识 6、Meta 9、Enterprise 0）。这些是研发与手工/离线参考实现；没有自动生产调用、真实来源/模型/业务效果或正式发布验收。当前修复保持原逻辑架构、SVG 和冻结资产，未建设新服务。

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

## Evolution boundary
按 [路线图](roadmap.md) 冻结基础设施扩展，优先 BP-001 与 Business Benchmark 001；探索与独立评估分开，发布遵守现有门禁。ERP 项目不在本仓库维护。

## Open capability implementation · 能力定义与实现解耦（研发治理）
[开放能力复用策略及架构图](open-capability-strategy.md) / [ADR-0019](adr/0019-open-capability-strategy.md)。稳定能力契约与可选实现分离；Adopt/Adapt/Distill/Build 由现有 Registry、模块清单、固定版本和评审显式绑定，不新建通用注册中心、动态执行引擎或 MCP。当前只是逻辑规范与首个实践记录，不代表运行时替换功能已实现。

## Capability permission boundary · 能力权限逻辑视图
[权限模型 v1.0](capability-permission-model.md) 独立定义生命周期、运行模式、操作授权；首个销售 Practice Draft 仅授权公开读，原冻结应用不变。离线参考决策不执行工具，不是强制权限系统，不新增服务；实际宿主权限仍由宿主控制。
