# ZHUL Roadmap | 研发路线

本路线为项目方向与优先级，不是工期承诺、发布计划或已实现清单。基础设施范围暂冻结；只为实际业务验收发现的问题做必要修复。

| 优先级 | 任务 | 门禁/当前状态 |
|---|---|---|
| P0 | 项目愿景与边界 | 已合并 main |
| P0 | Business Benchmark 001 | [BB-001](../evals/benchmarks/business-001/README.md) 十个合成案例已准备，待独立基线测试 |
| P0 | 烛龙客户背调质量优化 | 依据独立评审；证据、报告契约、评分政策、PDF |
| P0 | BP-001 四平台验收 | 已立项，实际宿主标准会话尚未执行 |
| P1 | 智能应用反馈与进化 | 优先复用研究、评估、回归流程；不建业务数据库 |
| P1 | 烛龙客户背调正式发布 | 行为、宿主、许可证、安全、负责人审批均通过 |
| P2 | 扩展业务应用矩阵 | 首个应用验证后按业务价值选择 |
| P2 | 外部系统标准接口 | 有明确需求后设计，保持独立于 ERP/CRM |

## 当前行动
先以脱敏或合成案例比较业务效果，独立审查来源证据和固定报告结构，评分政策批准前不得给数字评分。实际 PDF 与工作流验证独立记录。随后部署同一冻结版本到 ChatGPT、WorkBuddy、Claude Code、Codex，按 BP-001 计划获取观察证据。真实客户数据不进入仓库。未经明确授权不发布、不公开仓库、不改其他项目。
[试验计划](../evals/business-pilot-001/README.md) · [发布协议](release-protocol.md)

## Phase 2 并行工作
BB-001 实际执行暂缓至本地 Claude Code 部署；不改动已冻结应用资产。Fouwell [评分政策 v0.2 提案](../profiles/enterprise/fouwell/customer-scoring-policy-proposal.md) 已准备，未批准、未启用；合成算例与真实业务校准分开。下一步先取得部署及业务基线证据，再决定评分实现或其他应用的优先级。

用户授权并行重建旧版沟通技能：[客户解读](../skills/domain/customer-message-analysis/README.md) 与 [英文回复](../skills/domain/business-english-reply/README.md) Draft；暂不扩展新应用基础设施或改变客户背调冻结基线。行为与宿主验收待执行。

## Phase 2 并行产品试点：Sales Assistant
负责人授权启动 [烛龙销售助手](../applications/sales-assistant/README.md) 产品架构 v1.0（拟议实现 v0.1.0 Draft）；[SA-001](../evals/sales-assistant-001/README.md) 14 个合成案例、商业价值试点方案已设计，均未实测。先复用两个沟通技能实现手工宿主 MVP，再按证据决定新增原子技能和注册/分发。BB-001/BP-001 客户背调验收仍待本地执行，不改原基线。

D2：[Sales Assistant 手工 MVP](../applications/sales-assistant/manual-pilot.md) 已编写，三项开源来源固定并独立蒸馏；未注册，无新原子技能、模型/API 运行或安装证据。下一步 SA-001 探索试验后依据缺陷确定 D3。

D3 并行候选：[sales-conversation](../skills/domain/sales-conversation/README.md) v0.1.0 Draft 已独立设计，SC-001 十案尚未执行；不视为实测必要性或已接入 MVP。后续仅在对照证据支持时集成。

D3 更新：sales-conversation v0.2.0 Draft，五维主题与七类目的，SC-002 十二案；不改原 SC-001 和 SA-001，暂无行为结果。下一候选 sales-discovery 先开展专项研究。

D3 并行候选：[sales-discovery](../skills/domain/sales-discovery/README.md) v0.1.0 Draft，SD-001 十案未执行。专项研究完成选定来源全文检查；不视为实测增益或集成授权。

共享质量规范：[Human Communication Standard v1.0](human-communication-standard.md) 已获负责人认可，HCQC-001 16 个合成场景待执行；现有冻结MVP和技能版本不变，后续新/修订对客能力依规范验收，候选验证后集成。

D3 候选：[sales-follow-up](../skills/domain/sales-follow-up/README.md) v0.1.0 Draft，SF-001 14案 + HCQC 独立评审尚未执行；企业节奏独立提案，未启用；冻结MVP不变。

D3 候选：[objection-handling](../skills/domain/objection-handling/README.md) v0.1.0 Draft；OH-001 16案及HCQC独立评审未执行。无自动降价、授信、成交或外发，不改冻结MVP。

知识沉淀：[Sales Knowledge Base](../knowledge/sales/README.md) v0.1.0 纯文档初版，负责人认可；[知识规范](knowledge-standard.md) 纳入后续领域技能研发。无新增运行基础设施，冻结MVP不变。下一原子候选 deal-closing 先研究。

共享认知底座：[Worldview v1.0.0](../knowledge/worldview/README.md) 六模块及版本化引用，WV-001 十二案未执行；不绑定未知的三个智能体、不改冻结资产。下一原子候选仍为 deal-closing。

D3 候选：[deal-closing](../skills/domain/deal-closing/README.md) v0.1.0 Draft，DC-001 18案、成交知识资产与 HCQC 待独立验收；无外部操作、Worldview 运行绑定或冻结MVP变更。下一原子候选 customer-development。

D3 候选：[customer-development](../skills/domain/customer-development/README.md) v0.1.0 Draft，CD-001 18案、客户开发知识资产与 HCQC 待独立验收；无自动联系、监控、数据采集、Worldview 运行绑定或冻结MVP变更。下一原子候选 sales-coaching。

D3 候选：[sales-coaching](../skills/domain/sales-coaching/README.md) v0.1.0 Draft，SCO-001 18案及教练知识资产待独立验收；11项规划销售Domain原子技能草稿齐备，不等于产品完成。下一步盘点冻结与候选资产、静态检查、预登记应用级路由与对照验收，再按证据决定最小集成；不默认全量加载或改变冻结MVP。无自动员工考核或外部操作。

## Phase 3 — Sales Assistant Integration
负责人启动 [销售助手集成与验证工程](../applications/sales-assistant/integration-plan.md)。远程资产摘要已核对，路由及对照方案为计划稿；本地静态检查及独立行为测试未执行。按证据推进最小集成，Phase 2 未完成验收仍保留。

## 长期蓝图（Phase 4–6，候选）
见 [Target Architecture & Delivery Blueprint](target-architecture.md)。Phase 4 企业知识（文档资产与授权引用优先）；Phase 5 独立 ERP/CRM/OA 集成（只读契约、确认接口与权限、合成验证、获批试点）；Phase 6 跨部门智能应用（按价值与风险排序）。保留 Phase 2/3 真实验证任务与冻结门禁；规划不是当期实施、工期承诺或发布授权。知识盘点可先做低成本准备，基础设施建设须有实际阻断证据。

## Phase 4-K01 — 企业知识体系基础工程
负责人明确启动 K01；复用现有文档架构，建设 [基础规范](enterprise-knowledge-standard.md)、[知识资产目录](../knowledge/catalog.md)、[条目模板](../templates/knowledge-asset-template.md) 和 [验收记录](../knowledge/phase4-k01.md)。仅 K01 文档型工作获授权；K02 之后为候选，Phase 2/3 验证、实测及冻结门禁仍保留，不新增运行设施。

## Phase 4-K02 — 企业与销售知识库建设
负责人要求继续，K01 CI #1137 已通过、PR #5 已合并，独立评审待确认；K02 从 K01 固定头建立候选，交付 [九场景知识地图](../knowledge/sales/lifecycle-map.md)、[企业来源盘点](../knowledge/sales/enterprise-source-inventory.md)、[验收记录](../knowledge/phase4-k02.md)。五套详细 Excel SOP 已确认为业务权威源；其他来源许可和维护人待核；PR #6 已合并、CI #1222 通过，K03 后续调整为知识发现与蒸馏，不新增检索、企业数据库或生产接入。

## Phase 4-K03 — Knowledge Discovery & Distillation（计划）
负责人认可 [知识协作架构](knowledge-collaboration-architecture.md)，使用个人本地 Wiki 作为候选源、跳过商品资料（未来 ERP 对接）。此任务调整原 K03 产品资料盘点候选；[本地审计及蒸馏计划](../knowledge/phase4-k03-plan.md) 已有初步本地统计、派生候选和 PR #7 合并记录，整体验收开放；[R01–R08 接管补充](../knowledge/phase4-k03-review.md) 执行仓库可核查任务，源证据和独立评审未完成；不迁移原件、不增加运行设施。

## Phase 4-K04–K06 — Knowledge Value Chain（候选）
负责人提出多格式知识采集与内容输出/变现目标。依 [知识价值链](knowledge-value-chain.md) / [ADR-0015](adr/0015-knowledge-value-chain.md) 提议：K04 多格式输入与来源契约（先少量获准样本）；K05 原创内容工厂 MVP（文章、图文、口播稿，人工审核）；K06 知识产品及反馈验证。K03 仍先完成本地只读覆盖对账、来源核验及负责人评审，跳过商品资料。候选编号与范围待评审；均未实施，不默认获取平台内容、账号授权或实际发布，不影响 Phase 2/3 及 Phase 5 门禁。

## K04–K06 合成候选交付
负责人授权先跑通流程，再由本人用真实知识验证。仅在离线隔离范围推进 [Knowledge Value Chain Offline Pilot](../scripts/knowledge-value-chain-pilot.md)，不关闭 K03 或跳过正式采用门禁。代码候选覆盖 K04 有限解析及来源契约、K05 人工知识输入的确定性草稿、K06 清单产品及反馈/收益计算。源码和合成测试进入 PR；完整自动化采集、语义蒸馏、原创内容质量、独立评审、实际发布/需求与收入仍待真实试点证据。Phase 2/3 真实模型验证及正式发布依旧阻断。
