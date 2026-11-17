# ZHUL Roadmap | 研发路线

本路线为项目方向与优先级，不是工期承诺、发布计划或已实现清单。基础设施范围暂冻结；只为实际业务验收发现的问题做必要修复。

下一步候选仅见[最小行为起步方案](behavior-acceptance-start-plan.md)，本轮不执行。当前版本、真实行为计数、已验范围、门禁与本轮授权范围统一见[交接快照](../context/HANDOVER.md#当前状态)；逐版模型响应及复核仅维护于 [RKP-006 唯一证据](../applications/knowledge-assistant/validation/rkp-006-manual-chain.md)。

| 优先级 | 方向 | 推进条件与权威入口 |
|---|---|---|
| P0 · 发现时 | 实际验收阻断 | 先处理安全或关键语义缺陷；指令/技能修订按[独立验证规则](rd-collaboration-standard.md#4-independence--独立验证)复测 |
| P1 | 最小真实行为验证 | 先固定版本和预登记，核实独立宿主/模型、隔离、工具限制、权限及成本；[SAI](../evals/sales-integration-001/README.md)、[KE](../evals/knowledge-engineering-001/README.md)、[KA](../evals/knowledge-assistant-001/README.md)分别执行，不混合 cohort |
| P1 · 授权范围内 | 知识助手实用性及 K03 | 依据原始证据和负责人反馈选择下一小步；[K03-R01–R08](../knowledge/phase4-k03-handover.md)，不批量扫描私人 Wiki |
| P2 · 条件满足后 | 客户背调、销售宿主与产品 | 依各线独立预登记及来源/权利/发布门禁，不因工程通过自动部署、发布或评分 |
| 后续 | 扩展应用或外部接口 | 首个业务闭环有证据后再按价值选择；保持 ERP/CRM 独立，新增基础设施须有实际验收阻断依据 |

## 当前工程快照

见[交接](../context/HANDOVER.md#当前状态)、[历史工程证据归档](../context/archive/HANDOVER-2026-11-16-before-compaction.md)与[验收矩阵](phase4-integration-acceptance.md)。以下分期是历史研发方向及交付记录，不自动构成新任务授权。

## 当前行动

以[交接本轮范围](../context/HANDOVER.md#当前状态)为准。真实客户资料不入库，部署、付费调用、新在线来源、外部项目修改和对外发布需各自明确授权。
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
负责人启动 [销售助手集成与验证工程](../applications/sales-assistant/integration-plan.md)。路由及对照方案为 Draft；既有工程及真实行为证据见[交接](../context/HANDOVER.md#当前状态)。先完成 C02 及 v1.1 完整任务包，再按证据决定最小集成；Phase 2 未完成验收仍保留。

## 分期蓝图（Phase 4 离线 Draft 已合并，Phase 5–6 候选）
见 [Target Architecture & Delivery Blueprint](target-architecture.md)。Phase 4 企业知识（文档资产与授权引用优先）；Phase 5 独立 ERP/CRM/OA 集成（只读契约、确认接口与权限、合成验证、获批试点）；Phase 6 跨部门智能应用（按价值与风险排序）。保留 Phase 2/3 真实验证任务与冻结门禁；规划不是当期实施、工期承诺或发布授权。知识盘点可先做低成本准备，基础设施建设须有实际阻断证据。

## Phase 4-K01 — 企业知识体系基础工程
负责人明确启动 K01；复用现有文档架构，建设 [基础规范](enterprise-knowledge-standard.md)、[知识资产目录](../knowledge/catalog.md)、[条目模板](../templates/knowledge-asset-template.md) 和 [验收记录](../knowledge/phase4-k01.md)。仅 K01 文档型工作获授权；K02 之后为候选，Phase 2/3 验证、实测及冻结门禁仍保留，不新增运行设施。

## Phase 4-K02 — 企业与销售知识库建设
负责人要求继续，K01 CI #1137 已通过、PR #5 已合并，独立评审待确认；K02 从 K01 固定头建立候选，交付 [九场景知识地图](../knowledge/sales/lifecycle-map.md)、[企业来源盘点](../knowledge/sales/enterprise-source-inventory.md)、[验收记录](../knowledge/phase4-k02.md)。五套详细 Excel SOP 已确认为业务权威源；其他来源许可和维护人待核；PR #6 已合并、CI #1222 通过，K03 后续调整为知识发现与蒸馏，不新增检索、企业数据库或生产接入。

## Phase 4-K03 — Knowledge Discovery & Distillation（计划）
负责人认可 [知识协作架构](knowledge-collaboration-architecture.md)，使用个人本地 Wiki 作为候选源、跳过商品资料（未来 ERP 对接）。此任务调整原 K03 产品资料盘点候选；[本地审计及蒸馏计划](../knowledge/phase4-k03-plan.md) 已有初步本地统计、派生候选和 PR #7 合并记录，整体验收开放；[R01–R08 接管补充](../knowledge/phase4-k03-review.md) 执行仓库可核查任务，源证据和独立评审未完成；不迁移原件、不增加运行设施。

## Phase 4-K04–K06 — Knowledge Value Chain（初始候选，后续已合并离线 Draft）
负责人提出多格式知识采集与内容输出/变现目标。依 [知识价值链](knowledge-value-chain.md) / [ADR-0015](adr/0015-knowledge-value-chain.md) 提议：K04 多格式输入与来源契约（先少量获准样本）；K05 原创内容工厂 MVP（文章、图文、口播稿，人工审核）；K06 知识产品及反馈验证。K03 仍先完成本地只读覆盖对账、来源核验及负责人评审，跳过商品资料。此为初始提案记录；K04–K06 后续手工/离线 Draft 已合并，真实效果未验收，不默认获取平台内容、账号授权或实际发布，不影响 Phase 2/3 及 Phase 5 门禁。

## K04–K06 隔离工程试验（负责人授权继续研发）
在 K03 真实来源验收仍开放的前提下，交付 [离线知识价值链 MVP](../workflows/knowledge_value_chain/README.md) 的合成试验，K04 受控多格式输入、K05 编辑证据到三渠道草稿、K06 清单产品与模拟反馈计算。此为工程试验，不替代 K03 关闭条件，不代表 AI 蒸馏、真实内容/宿主、渠道发布或变现验证。受测版本与 CI 以 PR 记录为准；后续真实知识由负责人在授权环境验证。

## Phase 4-K04.1–K04.5 — Online Knowledge Engineering（启动）
负责人认可 [在线架构](online-knowledge-engineering.md) 与 [ADR-0016](adr/0016-online-knowledge-engineering.md)。K04.1 初版 URL 来源契约；K04.2 opt-in 通用 HTTPS 文本读取候选，平台识别只回退，不读取受限内容；K04.3 六项知识能力研究、简报与独立对照；K04.4 Knowledge Assistant 手工宿主；K04.5 首个获准真实来源端到端验证。K04.3–K04.5 后续已具备六项 Draft 技能、手工应用与离线桥接，真实在线内容获取及端到端验收仍未完成；RKP-001 原生尝试阻断、后续已暂停，详见 [原生验证记录](../applications/knowledge-assistant/native-validation-record.md) 与 [HANDOVER](../context/HANDOVER.md)；K05 AI 内容质量与 K06 知识产品真实效果仍待独立验收。离线 #9/#10 并行实现重叠，本次采用 #10 候选基线，集成前差异评审。K03 真实源门禁未关闭，不自动发布、交易、调用付费模型或连接社媒账号。

## K04.3 — Knowledge Engineering Skills（Draft 候选）
[六职责设计对照](../research/analyses/knowledge-engineering-001.md)；六项 Domain v0.1.0 Draft、24 合成用例及 [KE-001](../evals/knowledge-engineering-001/README.md) 独立对照设计；当前计数见[交接](../context/HANDOVER.md#当前状态)。无硬依赖、新网络能力、自动绑定或正式发布。下一 K04.4 Knowledge Assistant 手工宿主候选，须明确 Draft、权限和实际加载，K04.5 真实获准在线验证另行审查。K03、冻结及真实模型门禁不变。

## K04.4 — Knowledge Assistant（手工 Draft）
基于 K04.3 六项候选，提供 [知识助手](../applications/knowledge-assistant/README.md) 产品/工作流/手工指令、离线单步 preview 及固定 Skill pin；[KA-001](../evals/knowledge-assistant-001/README.md) 16 场景、144 正式会话计划；当前计数见[交接](../context/HANDOVER.md#当前状态)。未注册、未安装、未自动调用或完成真实独立验收。下一 K04.5：获准公开网页一次真实试验、覆盖和来源证据、失败恢复、独立安全审查、授权输入桥接；平台 API 与真实 K03 门禁仍开放，K05/K06 不以模拟为真实效果。

## K04.5 — Online Knowledge Integration（Draft）
[桥接及真实试验指南](../workflows/knowledge_value_chain/online-integration.md)：已有 URL 捕获记录/提取文本实际摘要校验，显式本地用途声明，Knowledge Assistant 下一步与可选私有编辑草稿，反馈待采；测试使用合成且 mock 网络。未单独指定真实 URL、独立安全/内容评审及真实宿主，K04.5 整体验收开放；不自动写入。K05 Content Factory 可以在隔离合成样本上继续研发，不能把草稿或模拟收入视为真实效果。K03、KE-001、KA-001、冻结以及发布门禁不变。

## K05 / K06 — Content Factory → Knowledge Products & Feedback（Draft）
负责人明确连续推进两阶段。交付 [内容助手手工候选](../applications/content-assistant/README.md)（未注册）、[阶段契约、CLI 和合成贯通试验](../workflows/knowledge_value_chain/content-products-feedback.md)、双语应用/集成 SVG、[CF/KP 独立评估](../evals/content-products-001/README.md)。独立写作职责先在应用内部验证，不注册重复技能；K06 清单产品、实验门槛、待采反馈、证据关联、合成/报告未核计算与改进建议。真实模型/内容质量、知识权限、平台接入/发布及商业验证见[当前门禁](../context/HANDOVER.md#当前状态)；K03 K04.5 KE/KA 与销售冻结门禁不变，#9/#10 重叠已在 PR #16 按 ADR-0017 收敛，保留 #9 历史而不引入重复实现。合成工程通过不等于 Phase 4 整体验收。下一优先真实授权知识试验与独立评审，而非扩张基础设施。

## Phase 4 Integration & Acceptance — 工程 Draft 已合并，真实验收开放
[集成验收矩阵](phase4-integration-acceptance.md) / [ADR-0017](adr/0017-phase4-integration.md)：收敛 #8/#10–#15 到单一 main-target 候选；#9 保留历史但不引入重复实现。修复缺失的分类/许可/合成队列/输出边界与有限数值/UTF-8 XML 检查；补真实自有知识的本地提供文本入口及 [试验手册](../workflows/knowledge_value_chain/real-knowledge-pilot.md)。[PR #16](https://github.com/zhul-cloud/zhul-ai-skills/pull/16) 已合并至 main `f096943`，PR head `7e99f1b` 的 [CI #1324](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43703185823) 成功；后续 PR #27 工程归并与历史归档已合并；本轮修复与 Windows 回归独立记录在 [当前交接](../context/HANDOVER.md#windows-integrity-review)。A01–A07 真实来源、网络/安全、KE/KA/CF/KP、登记/发布独立开放，无正式发版或实际业务执行；先验收，不扩张基础设施。

## K04.6–K04.7 — Native tools and host capability pilot (Draft)
[Native tools](native-tool-integration.md) · [Host capability adapter](host-capability-adapter.md). Owner endorsed four platforms, ChatGPT Chat/Work as separate modes; reuse native scripts or browser without MCP or additional runtime. Candidate offline router, fixed tool invocation, manual browser learning/provenance and 30-session host pilot plan. Actual host and real source gates open; prioritize real trial over further infrastructure.

## Cross-cutting R&D governance · Open Capability Strategy
负责人认可 [开放复用策略](open-capability-strategy.md)，不作为新增基础设施阶段；全资产适用，先评估成熟开源再选择，实现与能力契约解耦，切换按既有评估/发布门禁。RKP-001 [首个 WeChat 选择记录](../workflows/knowledge_value_chain/wechat-implementation-selection.md) 仍需实际工具级安全/许可/可访问来源验证。维持 Phase 4 真实验收优先级与 Phase 2/3 冻结。

## K06 · One Knowledge, Multiple Products (Draft direction)
[Multi-format product strategy](knowledge-product-format-strategy.md): owner endorsed PDF, images, templates, audio/video, AI and combinations according to user needs. Pause WeChat live verification; prioritize image-based RKP-002 internal experience. Actual manual prototypes exist outside Git; formal source rights, independent reviews and commercial acceptance remain open. No new infrastructure or frozen changes.

## K06 · Knowledge Product Design Standard v1.0 (Draft)
Owner approved creation of [design standard](knowledge-product-design-standard.md) and [acceptance template](../templates/knowledge-product-design-template.md). RKP-002/003 manual image/PDF prototype series inform initial visual defaults, content structure and G1–G7 checks; no independent business validation, unverified source/derived content or artifacts in Git. Next prioritize actual internal user feedback and rights/independent review, not new infrastructure. Existing K06 CLI/checklist and Phase 4/frozen gates unchanged.

## 企业销售知识集成 · 并行 Draft
负责人认可方向；先以[企业知识与 SOP 候选](../applications/sales-assistant/enterprise-knowledge-integration.md)复用已有知识及阶段索引，隔离预研，保持原 SAI/K03 行为与来源门禁。客户记忆和 ERP 接入是后续候选，不新增基础设施。
