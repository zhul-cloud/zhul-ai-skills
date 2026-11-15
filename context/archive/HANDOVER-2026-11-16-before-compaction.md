> **历史快照归档**：以下保留压缩前的事实与当时措辞，含旧 PR/分支状态，不代表当前状态或授权。当前版本与行动范围仅见[交接顶部](../HANDOVER.md#当前状态)；原文仅修正迁移后的相对链接。

# ZHUL 研发上下文交接 | 2026-11-15

## 当前接管快照（2026-11-16）

本轮 RKP-006 从干净 main `17ad7fcbe48ab8ec6b55b6861b80c64f7a8abcfa` 开始；PR #28/#29 已合并，先前合并前候选记录保留为历史。候选 `74cc46b318e85aa71d247b7abf6e5bf9d6ceba78` 已普通推送至 `test/knowledge-manual-acceptance`，进入 [PR #30](https://github.com/zhul-cloud/zhul-ai-skills/pull/30)；本段为合并前快照，PR 当前 open，最终状态/revision以 PR/Git 为准。此前各页“未push/未合并”等描述保留为对应试验时点的历史快照。[RKP-006 唯一证据](../../applications/knowledge-assistant/validation/rkp-006-manual-chain.md)保留原五轮、首次独立复核的两项low功能失败、一般性未冻结指令修订940b415与新五轮/独立合成题：等待例外/日期版本已修复，当前适用性仍一项low；51d2de1再澄清后仅单T1 fresh首答的可见文本判据经continued独立复核通过，限ready-for-owner-review；未重跑T2–T5/合成题，不是第三五轮或最终版全协议通过。真实工具/写入/联网行为因缺独立原始trace仍not-assessed，负责人已回复“我不懂,你觉得呢”，实用性/用户验收未确认；不能由root技术判断代替用户验收。注册表仍38项Draft，Domain17（销售11+知识6），六项知识pin不变。[路线图](../../docs/roadmap.md)及[验收矩阵](../../docs/phase4-integration-acceptance.md)为当前门禁入口；K03/真实K04.5、KE0/216、KA0/144、CF0/60、KP not-run、SAI探索0/134/正式0/402、NS0/8、BP/BB及发布门禁继续开放，RKP-001保持暂停。

## 历史迁移记录

状态：部分历史上下文恢复；本文件为迁移快照，不替代正式规范或 ADR。完整原始长会话尚不可检索，未恢复的历史决策为未知。

## 权威入口
- [协作规则](../../AGENTS.md)
- [愿景与边界](../../docs/project-vision.md)
- [架构](../../docs/architecture.md)
- [工程原则](../../docs/engineering-principles.md)
- [研发路线及待办](../../docs/roadmap.md)
- [ADR](../../docs/adr/README.md)
- [技能注册表](../../registry/skills.json)

## 当前断点
Phase 2 — Business Validation，迁移时读取分支 `feat/business-validation-v0.2`。依据路线图，11 项销售 Domain 原子技能草稿齐备；销售教练 v0.1.0 Draft，SCO-001 18 案待独立验收。销售助手手工 MVP 冻结，不默认全量加载或改变基线。HCQC、Worldview、销售知识库为现有资产；遵守版本化引用，未经验证不自动绑定运行时。

历史会话检索恢复的探索性训练：虚构客户询价五台工控产品，已报价、未授权降价；客户表示价格过高，业务员询问目标价并表示在不亏损前提下争取；模拟客户称对方报价低约10%、全新原装，询问能否匹配。继续扮演客户，直至操作者要求复盘。该探索不计为独立 SCO-001 通过证据。

## 下一研发任务（依据已有 roadmap）
1. 盘点冻结与候选资产，执行静态检查。
2. 预登记应用级路由与对照验收，保持冻结 MVP。
3. 根据独立行为证据决定最小集成；不新增非必要基础设施。
4. BB-001、BP-001 仍待真实独立测试；客户背调评分政策未批准。正式发布需独立授权。

## 新会话接管
先读本文件及权威入口，再核对当前分支、PR、Commit、CI 和实际验收记录；若发生冲突以可验证的最新工程资产及明确负责人决策为准。继续最近未完成任务，区分设计、开发、静态验证、真实宿主行为和发布。每次交接更新本文件或引用新的正式记录，不复制真实客户资料，不覆盖冻结版本，不把未知写成既定决策。

## 本次迁移限制
原始会话全文未恢复；PR 当前状态、全部历史决定及本地安装状态未完整核实。此次仅文档同步，不执行代码、CI、独立行为测试或发布。此交接目录为迁移所选最小实现，不是历史架构决策。

## 2026-11-15 Phase 3 接管更新
负责人启动 Sales Assistant Integration。以 [集成与验证计划](../../applications/sales-assistant/integration-plan.md) 为最新任务入口；P3-01 六项冻结 blob 一致、11项 Draft 已核对；P3-02 路由设计初稿；P3-03 对照矩阵待冻结及实测。此前 RP-001 已沉淀在销售知识库，不需重复。下一步 P3-01 本地静态验收及 P3-03 预登记。冻结资产不变，未发布。

## P3-01 更新
[销售能力审计](../../applications/sales-assistant/capability-audit.md) 已提交；远程审查完成，完整静态门禁仍开放。下一步 P3-02 定义轻量 Sales Context 及冲突路由矩阵，随后 P3-03 冻结评测。冻结资产未改。

## P3-02 更新
[编排规范](../../applications/sales-assistant/orchestration-spec.md)、[路由冲突矩阵](../../applications/sales-assistant/routing-cases.md)、[ADR 0013](../../docs/adr/0013-sales-assistant-orchestration.md) 已提交设计稿，22 个候选冲突场景未实测。下一步 P3-03 固定实验矩阵、案例与判据及版本引用；本地静态检查仍待执行。保持原冻结 MVP、Skill 及注册表不变。

## P3-03 更新
[SAI-001 评估工程](../../evals/sales-integration-001/README.md) 已预登记，53 案例、134 组合、402 正式会话；尚无行为结果。下一步运行 P3-01 完整静态检查及 SAI-001 探索/独立基线试验，记录宿主/模型/设置与盲评证据；未获证据不得推进 P3-04 正式集成。冻结 MVP 不变。

## P3-03-T1 更新
离线 SAI-001 runner 和 fixture tests 已提交；使用 [执行指南](../../evals/sales-integration-001/README.md)。下一步可信 checkout 运行静态检查、单元测试、verify 和探索任务包；未执行实际宿主会话，P3-04 继续阻断。冻结基线不变。

## P3-03-T2 更新
Draft PR #3 已建立；CI #982 / #986 均通过，最新受测代码 f0b57dd4 的 177 项单元测试及静态校验通过；修复报告关键项/无增益门禁。详见 [工程验证记录](../../evals/sales-integration-001/engineering-validation.md)。探索 0/134，正式 0/402；下一步确定真实宿主和设置并生成操作者任务包，独立会话、双人盲评。不得把 CI 通过当作行为验收；P3-04 仍阻断，PR 未合并。

## P3-03-T3 更新
按冻结矩阵及 Python 随机种子42生成首批三项探索任务（SA01/B/1、SA06/B/1、SA08/A/1；第三项双轮），三份 B 指令 Git Blob 一致。首批任务包在 Git 外，仅为操作者交接，后续按 case/arm/trial 映射到完整 runner 任务包。建议 ChatGPT 临时聊天，项目外，固定可见模型/档位、关闭自定义指令、不使用工具；实际配置待操作者确认。尚无独立会话回答或盲评：探索 0/134、正式 0/402，P3-04 仍阻断。下一步收集首批原始回答与配置证据。

## P3-03-T3 暂停与 Codex 接管（2026-11-15）
负责人决定真实模型验证延后至 Codex 自动化执行，不再要求逐条手工测试。Task-01（SA01/B/1）已在研发会话收到一条用户提交回答，但模型设置、会话独立性及加载记录未确认，未导入 runner、未盲评；仅为未核实探索材料，不计正式成绩。已确认合规探索 0/134、正式 0/402。Codex 接管时先检查最新分支/CI、runner 与冻结资源，再区分 Codex 编排执行和被测模型宿主；自动独立模型调用须确认可用执行方式、模型配置、权限及计费，若改用 API 等不同宿主则独立登记 cohort，不混合 Native 结果。不得模拟回答、降低门禁或默认付费调用；独立盲评保留。P3-04 正式集成及发布仍阻断；冻结 MVP 不变。

## PX-01 产品与体验设计
负责人同意继续并行产品设计，已提交 [Sales Assistant v0.2.0 体验设计](../../applications/sales-assistant/experience-design.md)。四类产品价值、对话入口、三档呈现深度、个性化来源、七个合成走查示例和十项 UX 验收候选。下一步 PX-02 场景旅程与交互案例，后续逻辑配置需求；不修改冻结资产或新增运行基础设施。真实模型验证仍延后 Codex，P3-04 正式集成与发布仍阻断。

## PX-02 用户旅程设计
[用户旅程 v0.1.0](../../applications/sales-assistant/user-journey.md) 已提交，九类业务入口及独立陪练轨道、四组连续合成走查（询盘到成交、售后到复购、开发及停止边界、陪练）。仅设计，不新增 CRM 阶段、运行时或 Skill；待独立体验验收。下一步 PX-03 企业政策、业务员偏好、客户/商机上下文配置需求。真实模型评估仍延后 Codex，P3-04 正式集成与发布门禁保持。

## PX-02 负责人实践反馈
已蒸馏 [主动询盘成交旅程](../../knowledge/sales/methodology/proactive-inquiry-journey.md)，记录 Fouwell 现行接待、采购等待期主动聊天、报价及四轮价值跟进；区分实践描述与条件化设计，具体间隔和降价权限仍待确认。知识地图及用户旅程已更新。无需新增 Skill；冻结资产与 Codex 行为评估门禁不变。PX-03 后续可将企业可批准节奏与商务权限作为配置需求。

## PX-03 个性化配置设计
[Personalization Specification v0.1.0](../../applications/sales-assistant/personalization-spec.md) 已提交：三层逻辑输入、权限/事实/偏好冲突规则、Fouwell 四轮价值跟进与未批准节奏提案区分、十项 UX 验收候选。没有实际生产规则批准、加载器、持久化或注册变更。下一步 PX-04 输出与交互交付规范，然后汇总 Codex 接管包；冻结 MVP、SAI-001 及 P3-04 门禁保持。

## PX-04 响应与交互交付设计
[Response & Interaction Standard v0.1.0](../../applications/sales-assistant/response-interaction-standard.md) 已提交。按意图/呈现深度选择最小交付；五维输出、主动话题、采购等待与四类价值跟进、HCQC 保真、十二组合成示例。仅设计，无正式 schema、运行时、注册或行为测试。PX-01–04 下一步整合 Codex 接管包；实际模型实验仍延后，P3-04/05 与发布门禁保持。

## PX-05 Codex 工程接管（最新研发入口）
[Codex Engineering Handover](../../applications/sales-assistant/codex-handover.md) 已提交：PX-01–04 完整设计链、负责人主动询盘实践、11 项 Draft 能力、现有评估执行器和 C01–C08 门禁。设计快照 237d1352 的 CI #1034 成功，18 个唯一冻结路径 blob 核对一致。Codex 下一步 C01 工程接管与 C02 真实独立会话执行可行性、配置、权限和计费方案；未授权付费调用，不混合宿主，不能使用模拟回答作为真实证据。原始 Task-01 未核实，合规探索 0/134、正式 0/402；P3-04 仍阻断。产品设计阶段 PX-01–05 草稿交接完成，不继续扩展基础设施。未合并或发布。

## ChatGPT Native Skills Distribution draft
负责人要求全局技能体验。官方 2026-11-15 指南核对后，新增 hosts/chatgpt/native_sales.py 及三项离线测试，最小单入口 ZIP 使用 v0.1 冻结三份执行指令，核对六项 MVP pin；不改变原 exporter 或注册表。不包装未验证 v0.2 全量能力。ChatGPT Skills 官方支持符合条件的 Business/Enterprise/Healthcare/Edu，Plus 未列，实际账户和导入待查。无 MCP、安装、发布或模型调用。见 hosts/chatgpt/README.md；后续 CI、真实上传及独立行为仍分开记录。P3-04 门禁不变。

## Native Skills 安装包构建
CI #1050（受测 head a08edb7f）180/180 单元测试，新增打包测试3/3通过；六项 MVP pin 远程一致。已在会话交付真实 zhul-sales-assistant-v0.1.0-draft.zip（7980 bytes；SHA256 014f21a0fca5312f73d73f2a8151f9eb6e5a870363c09a5c77fc4b980cbaea28），本地依据 wrapper 和取回的三份冻结指令组包，三份指令 blob 与冻结一致，四项回读/CRC通过；未在本地完整checkout运行原打包器。安装包未入 Git，详见 hosts/chatgpt/README.md。下一步实际账户确认 Skills 入口并上传，记录安全扫描/安装/发现及合成行为；目前未安装、未实测，v0.2 及正式集成门禁不变。

## README 首页重构（负责人授权）
根 README 已按定位、快速开始、总体架构、能力地图、平台分发、研发验证、目录和进度重构，四张 Mermaid 图分别描述逻辑架构、能力依赖、分发、进化，保持现有规范/注册表和冻结资产。参考调研见 [README redesign](../../research/analyses/readme-redesign-001.md)；无上游代码或素材引入。实际宿主 NS-001 由负责人稍后验证，仍 0/8，Codex 真实行为评估门禁不变。仅文档修改，未发布；CI 与实际 Mermaid 渲染分别确认。

## README 架构图视觉升级
按负责人反馈，根 README 四张图改为 GitHub 相对路径嵌入的独立双语 SVG 卡片式视觉视图，Mermaid 源图保留在折叠区。资产位于 docs/assets/architecture/（system、capability、distribution、evolution）；同步维护视觉图和逻辑图，未改变架构、运行或发布门禁。继续使用 feat/business-validation-v0.2 / PR #3；实际 GitHub SVG 显示和最新 CI 需核对。

## README 总体架构补全研发基础设施
按负责人指出的遗漏，将原有横向 Evolution/Meta 与评估工程明确纳入首页双体系总图：Intelligence Runtime（业务运行）与 Skill Engineering（研发进化），共享知识、配置、契约、注册、宿主分发和工程治理。SVG、README Mermaid 和 docs/architecture.md 展示口径同步；不改变原有架构、依赖、冻结资产、发布与验证门禁。实际 GitHub 渲染和本轮 CI 待确认。

## 目标架构与分期蓝图（负责人要求纳入未来规划）
[Target Architecture](../../docs/target-architecture.md) 及首页目标 SVG 已提交，Phase 4 企业知识、Phase 5 独立系统集成（zhul-erp 优先候选、只读优先）、Phase 6 企业智能应用为规划；保留当前架构图、原 Phase 2/3 验证与冻结门禁。仅核对 zhul-cloud/zhul-erp main README，接口/部署/数据模型未知，无跨仓库写入、真实数据或新基础设施。具体技术及实施待另行评审批准。实际渲染和最新 CI 待核对。

## Codex 本地研发接管与归档（最新入口）
负责人授权归档、合并开发里程碑至 main 并清理已合并分支。[研发决策归档](../ARCHIVE-2026-11-15.md) 为可恢复历史的项目级重建摘要，非完整原文。合并成功后从 main checkout；先执行 Codex handover C01/C02，保留评估、冻结、发布门禁。NS-001 仍待负责人确认，Phase 4–6 仅规划；不得默认执行付费模型调用、外部操作或发布。此前开发分支引用均为历史记录。合并与清理实际结果须以 GitHub PR、compare 和分支状态为准。

## 统一研发协作模式（负责人认可）
[ZHUL R&D Collaboration Standard v1.0](../../docs/rd-collaboration-standard.md)：Codex/local Git 为主要研发中心，完整覆盖产品、架构、技术决策、方法论、知识工程、Skill、实现、验证、评审；ChatGPT 可选作为产品体验和业务实践中心，GitHub 为可信工程源，ERP 仍独立。统一工具不等于同一评审会话，保留独立证据与人工决策；Meta Skills 仅经显式 Draft 试验辅助，不建设自治 Agent 集群。PR #3 已合并 main（c277297c2a0dabcbb21ebd008e99230116e2b672），合并前 CI #1109 成功、18/18 冻结路径一致；历史三个分支均无独有提交，删除操作未确认（连接器无删除分支能力）。以最新 main 和协作规范接管 C01/C02；本次协作规范按独立文档 PR 提交，实际合并状态以 GitHub 为准。真实模型及发布门禁不变。

## C01/C02 Codex 接管复核（2026-11-15）

以 `main` 为可信研发基线完成本地复核。实际分支为 `main`，HEAD 为 `3db2420fa3a05e61299b00ecb2cc93a945217949`，工作树干净；历史 PR #3 已合并，旧分支仅作为历史证据。

C01 工程检查结果：`python3 scripts/validate.py` 通过（32 个注册技能静态检查）；`python3 scripts/validate_docs.py` 通过（README 与受支持本地链接）；`python3 -m unittest discover -s evals/tests -v` 通过（28/28）；`python3 evals/sales_integration.py verify` 通过（53 cases、134 cells、402 formal sessions 的冻结矩阵元数据）。`applications/sales-assistant/frozen-assets.json` 与 `evals/sales-integration-001/freeze.json` 未修改，仍为 `draft/manual-pilot`、`not-run`，冻结资源未变更。

C02 可行性结论：现有 `evals/sales_integration.py` 明确是离线 manual-host adapter，只生成任务包、导入操作者回答和报告，不连接模型或网络；本次环境未发现可用的模型/API 凭证或已授权独立宿主配置。因此本次仅完成执行器与门禁可行性审计，未执行真实模型/宿主会话，探索仍为 0/134、正式仍为 0/402。要进入 C03，负责人仍需先批准独立宿主、可观察模型/版本与设置、会话隔离、工具关闭、认证方式及调用/成本上限；若改用 API，必须作为独立 cohort 预登记，不得与 Native 结果混用。

本次接管没有修改冻结资产、注册表或运行时，也没有发布或合并候选集成。P3-04 及正式发布继续阻断；下一步是取得明确授权并完成独立宿主条件登记，然后再生成并执行探索任务包。

## Phase 4-K01 企业知识体系基础工程（负责人授权）
基于 main 0331eafcb7c8e549636f290bc8f913fc5f2527a5，在 feat/phase4-k01-knowledge-foundation 开发 [基础规范](../../docs/enterprise-knowledge-standard.md)、[资产目录](../../knowledge/catalog.md)、[条目模板](../../templates/knowledge-asset-template.md) 与 [K01 记录](../../knowledge/phase4-k01.md)。十个逻辑知识域索引、三项既有知识固定引用；无新业务知识造填、企业政策批准、RAG、自动加载或生产接口。K01 范围由本轮最小实施定义，K02/K03 为候选建议；保持 C01/C02 接管结论、SAI-001 0/134、0/402 和 P3-04 门禁，实际分支/PR/CI 以 GitHub 为准，独立验收仍待审查。

## Phase 4-K02 企业与销售知识库（负责人要求继续）
K01 PR #5 固定头 a95b00bc 的 CI #1137 成功（非内容/业务验收），合并尚未确认。K02 在 K01 之上独立分支 feat/phase4-k02-sales-knowledge 交付 [销售全旅程地图](../../knowledge/sales/lifecycle-map.md)、[来源盘点](../../knowledge/sales/enterprise-source-inventory.md)、[记录](../../knowledge/phase4-k02.md)。九个业务场景、十项企业资产类别；不移植未经确认或授权的企业原始 SOP、私有资料和业务政策。下一步确认当前权威版本/许可、维护人及脱敏范围；K03 产品技术知识来源为候选建议。CI、独立审查与真实效果分别记录；原 Phase 2/3 门禁不变。

## K02 · Fouwell 销售 SOP 权威版本确认
负责人明确指定五份 Fouwell SOP v1.0 与客户生命周期简图为销售业务依据。实际读取五份工作簿共75表、35详细 Stage；[权威记录](../../profiles/enterprise/fouwell/sales-sop-authority.md) 登记六项文件 SHA256、阶段/结果/交接及内部差异（详细阶段总览和 Checklist 暂作索引，非擅自修正原件）。其他历史 SOP 不再并列为权威；原件、私有链接和原始案例不入 Git。J01–J09 仍为通用场景，企业阶段不覆盖通用 Skill。未确认细节、其他商务政策和运行授权另行确认；不触发自动操作，冻结与验证门禁不变。更新在 K02 PR #6，状态以 GitHub 为准。

## K02 · Fouwell SOP 权威优先级最终确认
负责人明确“按详细Excel为准”。五份 v1.0 详细 Excel 是唯一销售 SOP 权威源，简洁总图仅用于展示，不得覆盖阶段、Gate 或触发规则；详细35 Stage 作为业务导航，工作簿内部冲突待负责人澄清。重新核对六项 SHA256 一致、五份阶段总览35项名称。详见 [权威记录](../../profiles/enterprise/fouwell/sales-sop-authority.md)。不改变原件、冻结、运行或审批门禁；PR #6 尚待合并。

## 知识协作架构与 K03 调整（负责人认可）
[Knowledge Collaboration Architecture v1.0](../../docs/knowledge-collaboration-architecture.md) / [ADR-0014](../../docs/adr/0014-knowledge-collaboration.md) 固化个人/企业/外部知识源 → 知识工程 → 版本化知识 → Skills → 应用及复核反馈；ERP 商品档案与业务事实独立。K03 调整为 [知识发现与蒸馏](../../knowledge/phase4-k03-plan.md)，本地 Wiki 只读盘点，跳过商品资料，本地路径由负责人私下提供 Codex，不写入 Git；先审计与候选评审，后授权迁移。未读取 Wiki、未产生审计结果、未导入原件、未连接 ERP 或修改冻结；K01/K02 仍按 PR #5/#6 实际状态，原验证门禁不变。

## 知识价值链扩展（负责人提出目标，方案待评审）
[Knowledge Value Chain](../../docs/knowledge-value-chain.md) / [ADR-0015](../../docs/adr/0015-knowledge-value-chain.md)：公众号、小红书、抖音、文章、文档、图片、音视频等多格式来源，经过知识工程与权利/证据核验形成版本化资产，供 Skill/企业应用及可选原创内容产品复用。K03 本地知识审计未执行，K04 多格式采集、K05 内容创作、K06 知识产品与反馈为本轮候选编号。个人资料/企业专属/公开批准分别管理，原件不入 Git，商品档案归 ERP；无实际平台接入、账号访问、发布、收入、自动采集或新 Skill/运行设施。更新位于 K02 PR #6，其他冻结与评估门禁不变。

## 知识架构图补全（2026-11-15）
按负责人反馈，补齐 docs/assets/architecture/knowledge-collaboration-architecture.svg 与 knowledge-value-chain.svg，嵌入首页 Knowledge 段及对应架构文档并保留 Mermaid 逻辑源。与现有双语架构图样式一致；知识协作及价值链仍为逻辑/目标视图，未新增功能或依赖。PR #6 仍在 K01 PR #5 之上，合并和最新 CI 以实际 GitHub 状态为准；实际页面渲染需单独检查。

## Phase 4-K03 本地知识库审计（2026-11-15）

已从远程最新 `main`（`513070743b36d503a4c84ef7d97c6149199d227e`）执行个人本地 Wiki 只读盘点。安全聚合结果记录于 [K03 审计报告](../../knowledge/phase4-k03-audit.md)：166 个合格 Markdown 文档进入候选分析；商品/型号/规格、客户/供应商/交易、企业项目和营销素材等按计划排除；未发现字节级重复；销售、采购、SEO/GEO、AI 架构和个人方法论候选需人工复核。原件未修改，原文、敏感标识和详细清单未进入 Git。K03 尚未产生迁移或正式知识资产；下一步等待负责人确认候选范围、授权和评审人。

## K03-E Fouwell 企业 Profile 候选（2026-11-15）

负责人确认 A1 四项资料可复核。已从 `company/overview.md`、`company/代理资质.md`、`company/品牌素材.md` 蒸馏非敏感企业定位候选，写入 [company-profile-candidate.md](../../profiles/enterprise/fouwell/company-profile-candidate.md)。税号、银行账户、电话、地址、个人信息、原始证书/品牌文件和具体产品主数据均未进入 Git；`company/产品目录.md` 继续作为 ERP 权威候选而跳过。Profile 仍是 Draft，未批准、未自动加载、未转为 Skill，待负责人逐项确认对外主张和证据范围。

## K03-F Fouwell 营销方案候选（V2 主版本，2026-11-15）

负责人指定 `Fouwell营销解决方案-V2.md` 为主版本。已形成 [Marketing Strategy Candidate v2.0.0](../../profiles/enterprise/fouwell/marketing-strategy-candidate.md)，仅蒸馏渠道角色、素材分层、输入到内容的策略结构及与 V1/相关方案的版本关系。具体型号、产品主数据、未经核实数字、客户案例、原始素材和平台发布动作均未进入候选；K04 Content Factory 尚未实现。候选仍待负责人确认有效性、来源授权、内容版权和独立效果评估。

## K03-G 销售话术库候选审计（2026-11-15）

已审计两份业务365话术工作簿和一份沟通群聊天记录。安全结论记录于 [销售话术库候选审计](../../knowledge/sales/phrase-library-audit.md)：福唯版作为候选主版本，通用版作为对照，聊天记录仅作为脱敏实践反馈；原始话术、真实聊天、客户/联系方式、价格和产品事实均未进入 Git。下一步应先对福唯版做场景去重、授权和敏感字段清理，再从高价值主题选择少量合成/脱敏示例，经 HCQC 与独立内容评审后沉淀。

已自动生成 [34 个场景的去重候选复核包](../../knowledge/sales/phrase-candidate-review-pack.md)，仅含工作表编号、主题和来源指纹，不含原始话术；负责人复核后再决定小批量蒸馏范围。

在不复制原始话术的前提下，已形成 [16 个安全方法级蒸馏候选](../../knowledge/sales/phrase-distillation-candidates.md)。候选已排除道德施压、威胁、恐惧营销和未核实承诺；仍需来源授权核验、HCQC、独立内容评审及与现有 Skill 的冲突检查。

已完成 [话术复用映射](../../knowledge/sales/phrase-reuse-map.md)：候选多数复用现有 Sales 能力，优先增量为 PH-02、PH-05、PH-06、PH-07、PH-12；付款、售后、账期和合同候选继续等待企业政策门禁。

## K03-G 本轮话术整理交付完成

已完成五类优先增量的 [合成示例 001](../../knowledge/sales/playbooks/phrase-examples-001.md)：产品信息更正、样品费用、重量差异、物流未知、贸易企业身份。每类包含合成事实、中英条件稿、停止条件及 HCQC 开发者自查；目录与复用映射已关联。本轮编辑完成，来源许可、隔离独立内容评审、模型/宿主和业务效果仍未验收，不将自查视为独立证据。未改来源、Skill、冻结资产或发布版本。

## 最新交接：K03 未完成任务移交 ChatGPT 网页端

负责人授权提交本轮候选及剩余任务并合并 main。完整未执行清单、关闭条件、审计证据限制与网页端接手顺序见 [K03 剩余任务交接](../../knowledge/phase4-k03-handover.md)。该记录优先于此前笼统的“审计完成”说法；K03 整体验收未完成。合并为研发草稿整合，不是独立验证或发布。

## K03-R01–R08 网页端接管补充
最新基线 main 55fa3c2d329ec3f82e3615ae338b2d2f4334559a，PR #7 已合并，CI #1228 成功；MVP/SAI 冻结18/18一致。见 [接管审计补充](../../knowledge/phase4-k03-review.md)。R04 统一 catalog、基础规范、正式模板与 source-registry 补充来源导航，旧 map/template 降为兼容入口；产品/采购只有入口。R02 已对16个派生话术方法比较现有规则，R05 34个索引/五例静态自查，R03 安全初步台账，R06 官网展示和询盘入口存在（实际功能、企业数字/资质及渠道需有权确认），R07 统计、链接和任务编号纠错候选。未读取本地 Wiki 原件，不证明源文件未变化；R01/R03/R05 本地原始证据、R02 源级逐项语义、R06 实际业务证据与 R08 独立/负责人验收仍开放；K03 尚未整体验收。K04–K06 未启动，不改冻结、敏感资料、真实模型与正式发布门禁。本轮分支 docs/phase4-k03-web-audit，待 PR 评审，实际 CI/合并以 GitHub 为准。

历史纠错：K03-F 中“K04 Content Factory”为旧编号误记，统一以 K04 多格式采集 / K05 Content Factory / K06 Knowledge Products & Feedback 为准；早期未合并/未盘点描述仅为历史快照，不覆盖最新 PR #7 与补充审计状态。

## K04–K06 合成工程接管
负责人授权自动继续至知识产品与变现验证，真实知识由其后续验证。保留 K03-R01–R08 源级/独立/负责人验收；本轮在独立分支 feat/knowledge-value-chain-mvp（依赖 K03 审计 PR #8）建设 [离线知识价值链 MVP](../../workflows/knowledge_value_chain/README.md)，用合成样本验证采集、证据映射、三渠道草稿、检查清单产品、反馈及净收益计算；人工编辑而非独立模型，媒体使用授权侧车而非声称直接识别，真实商业效果未验证。CI 与合并状态以实际 PR 为准。不得更改冻结、付费调用、读取私人 Wiki、发布或执行交易；不将合成收入计入真实结果。

## 在线知识工程启动（2026-11-15）
负责人认可架构并要求开始研发。基线 PR #10 head cd8dc8876b97d173615d939c0aad2b74deb4fb0e CI #1277 成功；PR #9 head e8e9e7c992ec55abac82419a151d38d66717793f CI #1262 成功，两份离线实现职责重叠，均未合并，本轮选择 #10 候选基线，不自动合并/关闭 #9。分支 feat/online-knowledge-engineering；[在线架构](../../docs/online-knowledge-engineering.md)、[ADR-0016](../../docs/adr/0016-online-knowledge-engineering.md)、[图](../../docs/assets/architecture/online-knowledge-engineering.svg)、[运行指南](../../workflows/knowledge_value_chain/online-intake.md)。K04.1 URL 来源 envelope/schema，K04.2 显式授权 HTTPS 读取候选、允许域、DNS 检查、TLS、无重定向、受限平台回退及 mock 测试。无真实网络连接试验或安全独立审查，非生产服务；K04.3–K04.5 待研发，K05/K06 真实效果待验证。K03 源验收、冻结、模型、敏感资料和正式发布门禁不变。实际 CI、PR 及合并以 GitHub 为准。

## K04.3 · 知识工程 Skills（候选）
基于 PR #11 head c4a114c95e5ee79c8afa718b1cad11314d7394dd，CI #1297 通过。分支 feat/knowledge-engineering-skills；[研究对照](../../research/analyses/knowledge-engineering-001.md)，六项 Domain Draft 0.1.0（collector/evaluator/analyzer/distiller/reviewer/publisher），无硬依赖、仅手工交接；[KE-001](../../evals/knowledge-engineering-001/README.md) 24 合成案例 A/B/C 216 正式计划，0/216 not-run，未独立验证。既有知识规范复用，未复制源资料、未实际登记知识或增加平台权限。下一 K04.4 手工 Knowledge Assistant、K04.5 真实获准集成；保留 K03/付费模型/冻结/发布门禁。分支依赖 PR #11，#8/#9/#10/#11 尚待整合，实际 CI/PR 以 GitHub 为准。

## K04.4 · ZHUL Knowledge Assistant（手工宿主候选）
PR #12 head 615a51bd21110540a468a44cd0b5d9c141d86151 CI #1302 成功，六项 Draft 为固定引用（非正式冻结），KE-001 仍 0/216。分支 feat/knowledge-assistant-mvp；[产品与手工试用](../../applications/knowledge-assistant/README.md)、[单步参考路由](../../applications/knowledge-assistant/preview.py)、[KA-001](../../evals/knowledge-assistant-001/README.md) 16 合成场景 0/144 正式会话。preview 使用本地操作者声明、只输出下一步计划或 scaffold，不核实真实权限/评审，不实际读取来源、联网、调用 Skill/模型、写文件、登记或发布。未接 launch/invoke/registry；真实宿主未验收。下一 K04.5 获准公开来源、实际解析证据、失败恢复、独立安全和输入桥接验证；K03 源级、冻结、真实模型/成本、权限、正式发布门禁与 #9/#10 离线收敛问题不变。依赖 PR #12，实际 CI 与 PR 状态以 GitHub 为准。

## K04.5 · 在线知识工程集成（Draft）
PR #13 head fb1aabc136cfc37d895bc6a3b6b63e27586dfd7d CI #1305 成功。分支 feat/online-knowledge-integration；[在线集成](../../workflows/knowledge_value_chain/online-integration.md)、[bridge.py](../../workflows/knowledge_value_chain/bridge.py)、请求模板和模拟采集/路由/证据私有草稿/CLI 测试。使用已存在 URL 捕获记录与实际文本、明确操作者单独权限声明，摘要一致不等于原始响应、来源、许可或真实性获独立认证；反馈 pending，未实际模型、Skill、登记、发布或营收。不自动联网、重试或写知识库。真实指定 URL 和独立安全环境未就绪，真实试验 not-run、K04.5 整体开放；下一 K05 隔离内容工厂候选可继续，保留全部真实验证门禁、K03、KE-001/KA-001 和冻结。依赖 #13，#8/#9/#10/#11/#12/#13 尚未整合，#9/#10 收敛待审。CI 与实际 PR 以 GitHub 为准。

## K04.4/K04.5 应用架构图补全
负责人指出首页缺独立知识助手架构图。补齐 [SVG](../../docs/assets/architecture/knowledge-assistant-architecture.svg)，嵌入根 README、知识助手 README，应用索引及在线工程架构导航同步；保留原 Mermaid 应用与技能协作图。仅图文补充，未改 Skill、冻结、注册、运行或验收门禁。基线 PR #13 CI #1305 / PR #14 CI #1309 成功（限旧受测头），本次更新在 PR #14，main 未合并；新 CI 与实际渲染另核。

## 架构图工程资产交付（负责人明确要求）
后续研发输出的应用/集成架构图必须随同一 PR 沉淀为独立 SVG，保留 Mermaid/可编辑图源，模块文档和项目首页展示或导航，提交时提供实际仓库链接与检查状态；见 [文档规范](../../docs/documentation-standard.md)、根 AGENTS、应用规范及研发协作规范。补齐 [K04.5 集成架构 SVG](../../docs/assets/architecture/online-knowledge-integration.svg)，根 README 及权威集成文档同步嵌入。PR #14 旧头 8c295804 CI #1311 已通过；本次规范与图仅文档变更，最新 CI/渲染/合并以实际证据为准。未回溯全面历史图盘点，不改变冻结及独立验收门禁。

## K05 / K06 · 内容创作工厂与知识产品反馈（Draft）
负责人要求连续完成 K05、K06 研发。基线 PR #14 head 546e059dd3daad18adabad38f9858e4feb25c0ec，CI #1313 通过。分支 feat/content-products-feedback；[内容助手](../../applications/content-assistant/README.md)、[分阶段契约与 demo](../../workflows/knowledge_value_chain/content-products-feedback.md)、[CF/KP 验收](../../evals/content-products-001/README.md)，两张独立 SVG 已嵌入首页/模块。复用 #10 pipeline 和 K04.5 bridge；#9 optional feedback 及单 cohort 设计参考，未合并或关闭。真实内容通过手工宿主协作，程序只绑定人为稿件/来源摘要与用途声明、生成 Markdown 包和清单产品、实验及反馈计算，权限/独立审查未验证；反馈缺失 pending，合成数据净收益40 CNY 非真实。真实 CF 0/60，KP 实际试验 not-run，K03/K04.5/KE/KA/SAI 与冻结、权限、发布门禁不变；未接通平台或调用模型。实际测试/CI 与合并看 PR。后续真实知识由负责人授权验证，未整体验收；#8–#14 与 #9/#10 整合待审。

## Phase 4 Integration & Acceptance · 历史候选（已由 PR #16 合并状态更新）
负责人启动集成验收。main 55fa3c2d；#8–#15 旧头 CI 均通过；选择 #8/#10–#15 ancestry（d3897a14），不引入 #9 重复代码，保留其历史并采纳边界修复，见 [ADR-0017](../../docs/adr/0017-phase4-integration.md)。分支 integration/phase4-acceptance， [验收矩阵](../../docs/phase4-integration-acceptance.md)、[真实知识试验手册](../../workflows/knowledge_value_chain/real-knowledge-pilot.md)；提供文本 v0.1.1 入口同 bridge，明确不是 HTTP，原 URL v0.1.0 保持。输出必须在仓库外，分类/许可/合成队列与数值和 XML 范围收紧；双入口合成演示及 CLI 测试。当前是集成候选，CI/审批/main 合并以实际记录为准；不能关闭 K03、真实 K04.5、KE 0/216、KA 0/144、CF 0/60、KP not-run、正式发布门禁。真实源和个人材料留本地；不调用付费模型、外部发布或交易。下一步以真实授权自有知识小样试验，独立审查及负责人决定。

<a id="windows-integrity-review"></a>

## 2026-11-15 本地五项修复与跨平台回归

负责人授权修复审查发现的五类问题：Windows Junction/其他重解析点路径边界、CRLF checkout 使冻结 pin 校验不可用、SAI evidence 分组字段可被篡改（例如 R12 的 O 改为 A）、HCQC 六维评审遗漏、online_intake 文本模式写盘在 Windows 生成 CRLF 导致正文摘要不符。首页、蓝图、路线图及交接状态另作附带同步。修复基于 `f096943`，工作分支 `fix/windows-integrity-review`；本条目随本地修复提交，确切 revision 见 Git/交付答复；以下验证为原修复提交 451cb8d 的本地历史记录，首次记录时未 push 或发布。

新增 `.gitattributes` 以自动识别文本并固定 LF；本机原先干净 checkout 的 462 个 CRLF 文本仅在恢复后与 HEAD 原始对象完全相等时写回，未改变冻结清单、pin 或注册表 Git 内容，也未修改 `core.autocrlf`。新增 Windows/Ubuntu × Python 3.12/3.13 CI、统一离线检查入口、临时 Git `core.autocrlf=true` checkout 与四类真实离线入口回归；合成 demo 输出置系统临时目录并清理。各模块安全修复与 SAI review protocol v1.1 详情以模块权威文档及实际 diff 为准；补充 review protocol v1.1 为 `prepared-not-run`；旧冻结字节与生成器消息不变，不重写冻结 v1.0，不计真实模型结果，也不因工程检查通过放开真实模型门槛。

最终工程验证：集成停写后，在 Windows / Python 3.13.17 的系统临时独立 venv 中安装经审阅的 jsonschema 4.23.0 / reportlab 4.2.5 wheels，执行 `python scripts/run_checks.py`，exit 0。两项静态检查通过（38 项技能、受支持文档链接），11 套测试共 297 项：293 通过、4 skip、0 failure/error；三条合成 demo 均 exit 0，RUNNER_TEMP 下测试/demo 产物已清空。先前 264/276 仅为修复前历史结果。Ubuntu/Windows × Python 3.12/3.13 四组合 CI 已配置，远端尚未运行本轮提交；本机仅实测 Windows 3.13。真实来源、模型、宿主、商业效果、正式发布继续未验收。本轮未改变逻辑架构；两张既有 SVG 只同步 17 Domain / 38 总数及知识工程标签，布局与拓扑未变，XML 可解析；GitHub 页面实际渲染未核；XML 检查不等于渲染通过。独立代码评审已完成；评审者另跑 evals 39/39、SAI 16/16，并确认 baseline N/A 不能掩盖候选低于 90% 的反例。此为独立代码/合成工程评审，不能替代独立真实会话、双人盲评或负责人发布验收。该历史记录时无 push/PR/merge 授权。2026-11-16 负责人已明确授权推送、创建 PR、修复 CI，CI 与独立工程复核通过后合并 main；真实来源/宿主试验与正式发布门禁不变。

| 最终 suite | 总数 | 通过 | skip |
|---|---:|---:|---:|
| evals/tests | 39 | 39 | 0 |
| runtime/tests | 12 | 12 | 0 |
| scripts/tests | 10 | 10 | 0 |
| outputs/customer-due-diligence/tests | 15 | 15 | 0 |
| inputs/customer-due-diligence/tests | 46 | 46 | 0 |
| workflows/customer-due-diligence/tests | 13 | 13 | 0 |
| applications/tests | 36 | 36 | 0 |
| hosts/chatgpt/tests | 9 | 9 | 0 |
| hosts/tests | 15 | 15 | 0 |
| distribution/tests | 20 | 18 | 2 |
| workflows/tests | 82 | 80 | 2 |

Skip 原因：一个 POSIX 父目录别名用例在 Windows 不适用，另三个符号链接用例缺少 Windows 特权（WinError 1314）；六个真实 Windows Junction 用例实际通过，不把 skip 计为通过。隔离 Git checkout 已验证 core.autocrlf=true、原冻结字节、binary 保真及 SAI verify/销售打包与回读/知识 scaffold/FP phone 四类入口。PowerShell 子进程 exit 7 原样传播、runner 遇首个失败停止的回归均通过。

冻结复核：销售 18 个唯一路径与知识 6 项 candidate pin 原始字节匹配；冻结清单、知识 asset-pins、skills/registry 与 HEAD 无变化，SAI 原 freeze/cases/rubric 保持。全部 tracked/new UTF-8 文本 raw 检查无 CRLF；补充协议 SHA256 为 `5f6f7822e13a3a80e9ab47ad1c5242ee7f77097b7837d40189379b56d273ff22`。最终只补验证记录与 ADR 评审状态后重跑文档检查及 diff 检查，不把本地测试写成远端 CI 或真实模型成绩。
## K04.6 · WeChat first (candidate)
Owner approved staged platform adapter research after RKP-001 ordinary web access failure. [Pinned research](../../research/analyses/platform-source-adapters-001.md) and [runbook](../../workflows/knowledge_value_chain/online-intake.md). PR #18 branch research/platform-source-adapters, existing main f096943fadcedda5922941b042623f512cfafee5 (PR #16 merged; #17 separate handover draft). Implemented opt-in short WeChat link text parser using existing HTTPS, no retry/bypass or upstream imports; bridge exact partial coverage and digests; synthetic regression added. No actual adapter network execution, full upstream security review or source rights; source link/text not committed. CI/merge status separately verify. Next verify exact candidate CI, independent egress/access terms and single authorized real article in trusted checkout; if blocked, authorized supplied text fallback. No paid model, publication or registration. A01–A07 and frozen assets remain unchanged; Xiaohongshu/Douyin not implemented.

## K04.6 Native Tool Integration (owner-approved direction, Draft)
Base PR #18 head 00b165015c0fe151ab800db3c5f13c29de76af66 CI #1344 succeeded (87 workflow tests, 6 WeChat). RKP-001 ordinary web inaccessible; actual adapter not-run. Branch feat/native-knowledge-tools stacked on #18; [native contract](../../docs/native-tool-integration.md), [ADR-0018](../../docs/adr/0018-native-knowledge-tools.md), [Codex pilot](../../applications/knowledge-assistant/native-pilot-instructions.md). Fixed manifest + native Python subprocess wrapper, 30-second deadline, explicit declarations, digest validation and learning plan only; no MCP/independent runtime, no Skill or frozen changes. Actual independent security, source permission, upstream execution comparison and live Codex trial remain open. Verify final PR CI and preserve #17/#18 handover changes when reviewing merge. Next use exact trusted checkout and actual approved host/egress, run once with RKP-001 supplied link; record private evidence and stop on access failure. No raw source, paid API, registration, publication or business execution. A01–A07 and Phase 2/3 gates unchanged.

## K04.7 · Host Capability Adapter (owner-endorsed Draft)
PR #19 head 1413dafd4694fbe34c9f9ac8eb9c0c86796290fd CI #1361 succeeded (status checked; no new log count claim). Branch feat/host-capability-adapter stacked on #19, which depends on #18. [Four-platform contract](../../docs/host-capability-adapter.md) and [pilot instructions](../../applications/knowledge-assistant/host-pilot-instructions.md) cover ChatGPT Chat/Work, Codex, Claude Code and WorkBuddy. Offline route policy, fixed WeChat script host extension and confirmed native capability gate; browser is manual observation only, no new bridge record. Actual client/host/model/egress/source trial and independent security not-run (pilot 0/30); no upstream tool execution comparison, real link success, MCP, service, Skill, publication or commercial verification. Next verify final CI and SVG rendering, reconcile stacked PRs and #17 handover before review/merge, then run the actual authorized RKP-001 pilot in an eligible host. No raw links/text in Git; existing A01–A07, KA/KE/CF/KP and Phase2/3 freezes unchanged.

## K04.7 RKP-001 Codex 接管预检

基于 PR #20 精确头 `395179cae223ffb41c37257447d959354cceb827`，已实际读取 Collector 并核对六项候选 pin；38 Skill 静态校验、文档检查、100 项 workflows 测试通过。实际 offline planner 在未确认非敏感范围时按门禁停止。来源公开/非敏感与用途确认、独立 egress/security 审查仍缺，未请求微信正文，不把 mocked 测试当真实采集。见 [非敏感预检记录](../../applications/knowledge-assistant/native-validation-record.md)。用户选择 Native Draft 并要求 Adapter 实跑；确认条件满足后继续一次脚本尝试，遇限制停止，不以搜索替代。

## RKP-001 实际 Native 单次尝试（2026-11-15）

负责人确认公开非敏感、本地阅读与 Draft 评估/分析/蒸馏/审核范围，并要求不重复确认同类资料。基于 `2015651`（代码仍为 `395179c`）实际运行 Host planner → native wrapper → WeChat Adapter 子进程一次，结果 blocked/not-read；capture_validated=true 仅表示阻断记录结构有效，不代表正文采集。无 source-text，原因只有通用 IntakeError，无法区分网络校验/响应/解析原因；无重试、浏览器替代或限制绕过。仅开发者 egress 检查和宿主执行批准，独立安全审查仍未完成。见 [实际执行记录](../../applications/knowledge-assistant/native-validation-record.md)。后续可在新任务中使用获授权正文/HTML，保持提供文本与 HTTP 来源区别；不虚构后续知识工程。

## RKP-001 失败原因排查

旧记录只保存 IntakeError 且无原始响应，不能追溯具体触发检查。本次只做 DNS 诊断，授权执行环境返回公网地址；不证明失败当时的解析或 HTTP 结果。确定发现可观测性缺陷：多类拒绝压成异常类型。已为 existing reason 字符串补固定安全分类码与脱敏回归，101 workflows 测试通过；未更改权限、网络行为、schema 或重试政策。无文章 HTTP 重试，真实来源依然 not-read；后续记录见 Native validation record。

## RKP-001-R2 明确授权重试

负责人重新提供链接并明确授权重试。使用 `49a251b` 实际单次调用 native wrapper，返回 `http-non-200`，确定失败在 HTTP 非200响应检查、尚未进入正文提取；未记录具体状态码，不能断定重定向或封禁。无正文、无进一步请求或浏览器切换，后续知识工程仍未执行。详细非敏感证据见 Native validation record。

## RKP-001-R3 · HTTP 302 已定位

负责人要求“先修复再重试”。新增安全数字 HTTP 状态记录，102 workflows 测试通过；本次单次实跑返回 `http-status-302`，在重定向拒绝处停止，未进入正文解析。未读取 Location/错误正文，不能判断目标为正常跳转或验证页；未跟随、无追加请求。来源仍 not-read，未执行后续知识工程。修复与实跑证据见 Native validation record。

## RKP-001-R4 · 访问检查目标，采集停止

负责人要求继续定位目标；一次有界响应头诊断返回 HTTP302 + redirect-access-check（目标路径匹配访问验证/登录类标记）。仅分类未跟随，不能声称看过验证页具体内容。103项workflow测试通过，保证不保存目标/查询私有值、不读错误正文、不跟随。正文未获取，停止在线采集；后续只能在新的获授权提供文本/HTML任务中按真实来源继续，不绕过访问检查。

## 开源优先纠偏：WeChat 可执行复用比较

负责人要求解决技术问题、避免重复造轮子。新增 [固定版本复用比较](../../research/analyses/wechat-adopt-comparison-001.md)：完整审阅 agent-wechat-reader v1.0.1 单文件及 MIT，实际离线 self-test 通过，合成正文/元数据解析通过；未执行上游在线抓取。建议 Adapt 为隔离候选 backend，保留版权、去除验证后切换身份/重试，补输出映射与网络边界。PDF候选只完成局部代码审查，未运行。上游能力宣称不等于本链接已实测，RKP-001 验证跳转仍阻断；禁止将手工正文作为产品最终方案或将适配建议称已实现。

## 最新断点：负责人转交 ChatGPT 网页端

本轮保存提交，后续实施由网页端接手。见 [RKP-001 网页端交接](../RKP-001-WEB-HANDOVER.md)，包含真实失败证据、开源候选审查、实际测试与未实现任务。继续使用远程 feat/rkp001-native-validation 最新头，不误用 main；未合并、未实际采用上游或完成正文验收。

## RKP-001 Web continuation · upstream Adapt candidate
Remote intake head `716bbc108d0986e13567b452955af93ab2881bf4`. [Adoption comparison](../../research/analyses/wechat-adopt-comparison-001.md) records pinned MIT reader adaptation; only pure extraction adopted, writer/container materially modified, old parser offline comparison only. Existing network, stop-on-302 and host/source gates unchanged; metadata observations not promoted to v0.1.0 record. Three regression methods added, exact PR CI separately verify. No RKP-001 retry or actual body in this session; R4 access-check remains latest live evidence. Independent security and normal authorized accessible-source validation remain next; do not bypass or use fallback as product success. No new architecture, frozen assets, paid API, publication or formal release; private source remains outside Git.

## Open Capability Strategy · 负责人认可（规范候选）
基线 PR #21 head `2691bd3d2c87e7d1a43e66b24f223c2b32cd7d99` CI #1399 success（状态已核，未核日志计数）。分支 docs/open-capability-strategy；[策略](../../docs/open-capability-strategy.md)、[ADR-0019](../../docs/adr/0019-open-capability-strategy.md)、[WeChat 首例](../../workflows/knowledge_value_chain/wechat-implementation-selection.md)。替代原优先独立蒸馏偏好：先不做/内部复用，优先评估 Adopt → Adapt → Distill → Build；全资产适用，契约稳定、显式固定实现、许可安全、对照评估/回滚/审批。九大原则、冻结/正式发布门禁保持。此轮仅规范及选择记录，不改实现/注册表 schema/Skill pin，不建服务或 MCP，无实际外部调用或 RKP-001 重试；R4 HTTP 302 access-check 仍阻断。下一步复核 CI/视觉、评审治理 PR 与依赖分支；优先验证可合规直接采用的固定 Reader 工具入口与独立安全、另一个获准可访问来源。若不能符合现有网络限制保留 Adapt，不绕过或把候选称为 active。真实验收及发布继续开放。

## WeChat Adapter · Adopt-first Implementation（Draft）
基线 PR #22 head 1333d5e2a83e4e3d3440b025845a1964ae755993 CI #1419 success。分支 feat/wechat-adopt-first，[实施及验收指引](../../workflows/knowledge_value_chain/wechat-adopt-first.md)。复核固定上游 Reader/PDF 在线入口：未发现符合现有访问边界的完整直接调用模式，拒绝默认网络 CLI。新增显式候选固定入口，引用外部本地经审查的原始 Reader 精确 bytes（Git blob + SHA256），调用 ArticleParser + 既有文本 writer；以现有严格解析做候选一致性门禁；现有 transport/record/bridge/default 及冻结不变。有界单请求、失败停止，不自动切换。属于工具级 Adapt / 组件 Adopt，非完整在线 Adopt；仅合成测试与真实拒绝进程，不声称实际原始 Reader 字节已执行。CI 以实际头记录为准，独立安全、真实宿主/来源验收待做。RKP-001 R4 HTTP302 access-check 是最后真实记录，未重试。下一步可信宿主在独立审查后先验证精确原始工具离线，再另一个获准可访问链接试验，记录实际内容/覆盖和后续门禁。不建服务/MCP，不正式发布。

## 2026-11-15 Codex Cloud 接管验证
本次实际执行环境由 Cloud runtime 确认：`provider=cloud`、`observed_phase=running`、`connectivity=connected`、网络策略 `unrestricted/enforced`；Python 3.12.14、Bash 5.2.37、Git 2.52.0、GitHub HTTPS 读取可用。指定分支 `feat/wechat-adopt-first` HEAD `f6569798f0fb481b5f7fdeaa8257c8be3fe2925d`，PR #23，最近两项 Validate CI 成功。

固定上游 `agent-wechat-reader` revision `0d5b167239f135934dced0411b0fb887d35bf9be` 已重新获取并核对：Reader blob `883e63e36cdc9ccfc64042cbec9b96f8d0d1476b`、SHA256 `0f5375568d7547972387b502b548cd41f202e7924288e182c3c195af8c8ce979`；MIT LICENSE blob `02b639587478e6b0f0edf3ebd374eddee59d182d`、SHA256 `82131c87d6e6b8e06cded9101ea62c4ed8116395c5b82f358fc13592405be66`。精确源码 `python3 -I ... --self-test` 通过；合成 HTML 候选 ArticleParser 对照及入口保护由 111 项 workflow 回归覆盖。上游仅标准库，未安装依赖、未执行其网络入口。

Cloud 与原有 `codex-local` 不同，未冒充。最小适配已登记独立 `codex-cloud` host ID、脚本 route、manifest、文档和测试；仍是 Draft，flags 只是声明，不是权限证明。独立审查确认固定字节可离线验证；候选仍执行受限 ZHUL transport，Reader `main/fetch_once/urllib` 不调用。Cloud unrestricted 网络不构成独立安全/egress 审批，transport 使用直接 numeric-IP TLS、不使用继承代理。

本次未重试 RKP-001 的 HTTP 302 access-check 链接，也未执行任何真实采集。真实采集前仍需独立安全/egress 审查、另一个明确获准且普通可访问的微信公众号链接、来源权限/权利确认，以及以 `codex-cloud` 记录实际调用和覆盖；在此之前不读取、蒸馏、注册或发布任何来源正文。

## RKP-002 · Image Knowledge Validation / Multi-format product direction
Owner paused RKP-001 live validation and approved image/PDF internal prototypes. [Format strategy and non-sensitive pilot summary](../../docs/knowledge-product-format-strategy.md). Actual manual ChatGPT visual reading and two artifacts (image model and five-page PDF) delivered in chat; no raw/derived source or artifact bytes in Git due to unresolved rights. No formal skill installation, independent review, catalog registration, bridge/CF/KP CLI execution, public or commercial approval or actual feedback. Next gather owner internal experience; verify source rights, independent quality and approved use before broader test. Base PR #23 head 396cc04bec045b5e038cd03c30f01449672436e7. No automatic RKP-001 retry; frozen and release gates unchanged.

## K06 · Knowledge Product Design Standard v1.0（Draft）
基线 PR #24 head 64d725969aa6ca36d3bf8780df3099c9dd269b83 CI #1448 success（状态已核，未核日志）。负责人认可建立统一规范；分支 docs/knowledge-product-design-standard。[设计规范](../../docs/knowledge-product-design-standard.md) 与 [设计验收模板](../../templates/knowledge-product-design-template.md)。RKP-003 真实图片手工识别、现有资产比较、内部原创设计及一张海报/五页 PDF 在会话完成；RKP-002/003 非自动运行或独立验证，权利/实际效果未核。未在本轮重新打开旧产品文件；仅用前轮记录和可见设计语言提炼规范，精确色值、尺寸、命名、G1–G7 为初始设计建议，不是已实证标准。只沉淀工程规则和非敏感摘要，不提交图片、原文或手册。无 Skill、运行时代码、schema、冻结资产、发布门禁修改；不重启 RKP-001。下一步使用固定原型记录实际内部用户任务及反馈，补授权/独立审核，负责人决定修订/继续/停止。真实 K05/K06 CLI、CF/KP 与市场变现仍开放。精确 PR CI 另查。

## 全项目互联网视觉升级 · 首轮 Draft
接管 PR #25 head 5db02f6c8cd3e3a078da9f4c701d9d3f078cb40b，已知 CI #1461 success。负责人认可蓝紫互联网风格并要求统一 README 图像。分支 docs/internet-visual-upgrade，[规范及迁移清单](../../docs/internet-visual-design-standard.md)。实际替换根 README 12 张 SVG 及追加三张已知架构图（15 张），路径不变；原文字/title/desc、viewBox、path d、marker 与虚线签名保持。属于矢量样式重绘，不是架构拓扑变化。因连接器未提供完整目录树，未证明覆盖所有子 README、SVG、其他图片或 Mermaid；待完整 checkout 全仓扫描、真实 GitHub/手机渲染、对比度及独立评审。新版参考 PNG 不作为工程资产，未提交知识原图/产品。无功能、Skill pin、冻结、发布门禁变更。不恢复 RKP-001；RKP-004 仍待正式权利/产品和独立验收。新 PR CI 另查。完成视觉剩余后再收敛 Draft PR。

## Visual Upgrade Acceptance · inventory step
PR #26 initial head bb0447f8, CI #1486 success. Added tracked README/SVG inventory script and existing CI step so complete checkout can expose missing references, legacy/other imagery, inline Mermaid and SVG parse/id defects. New CI and inventory results not yet observed at writing; visual render/contrast and independent review remain open. Continue from docs/internet-visual-upgrade; do not merge before review. No runtime/frozen/release changes.

## PR #17 历史接管记录（归并保留，不覆盖后续状态）
以下原始交接段落属于 2026-11-15 PR #17 的历史证据，不能覆盖更新的 RKP 和工程状态。

## Phase 4 Draft 集成完成 / 真实知识与应用价值验收接管（2026-11-15）
当前会话恢复上一轮结论并通过 GitHub 核实：PR #16 closed/merged，merge commit `f096943fadcedda5922941b042623f512cfafee5`；与接管时 main compare identical（0 ahead/behind）。#8/#10–#15 经 #16 集成，#9 为未合并的历史替代方案，见 ADR-0017；不重复合并。PR head `7e99f1bdd17b204f618671b4e9e3f696419e5874`，Actions #1324 (run 43703185823) 成功，validate job 的静态、单元测试和三个合成 demo 步骤成功。本次未重新执行测试；历史会话报告 38 Draft Skills、18/18 冻结资产、6/6 知识 Skill pins、12 张 SVG、81/81 workflow tests、9/9 集成测试，计数及 blob/渲染未在本次逐项重验。

下一任务：照 [真实知识试验手册](../../workflows/knowledge_value_chain/real-knowledge-pilot.md) 及 [集成验收矩阵](../../docs/phase4-integration-acceptance.md)，在可信本地 checkout 首先由负责人选择一份非敏感自有笔记或明确许可文本，确认来源、实际覆盖和用途；先 learn（只读），依实际增量、单独衍生授权与独立评审决定是否进入私有知识候选，然后按实际审批进入内容草稿、产品假设、反馈。真实在线 URL 须单独批准来源及安全/egress。未经许可不从 Wiki 批量迁移，不写入真实源/客户/交易数据，不调用付费模型、自动登记、发布或交易。A01–A07 保持开放或阻断；KE-001 0/216、KA-001 0/144、CF-001 0/60、KP-001 not-run；Phase 2/3 门禁及冻结资产保持。首个真实来源、各用途许可、试验宿主及独立评审证据尚未提供。完整原始历史会话未恢复，不补造历史决策。此次为文档接管同步，未改变代码、架构、冻结资产或发布状态；提交独立 PR，待评审。

## Phase 4 Engineering Consolidation · 当前接管
统一候选分支 integration/phase4-consolidation，基线 PR #26 head 5c33364009e45c275a73be71ae836444e87f6928；main f096943fadcedda5922941b042623f512cfafee5。#18–#26 为连续依赖链，保留 #17 唯一新增历史交接段落，未改变历史门禁。[集成记录](../../docs/phase4-consolidation.md)。CI #1495 实际成功，111 workflow tests，104 README/15 SVG/12 unique images/24 README Mermaid/0 static errors。24 个固定资源 Git blob 逐项一致、三份 manifest 与 main 相同、38 skills 全 Draft，registry blob 不变。当前候选新提交 CI 待核；未合并 main、未关闭旧 PR、未独立评审或实际渲染。后续按记录补验证及授权，不恢复暂停的 RKP-001，不新增运行设施。

## Engineering Final Acceptance · Mermaid presentation increment
PR #27 initial head 8a6d6074 CI #1502 success; updated 24 README files containing previously inventoried inline Mermaid blocks, preserving graph logic and existing SVGs. Remote diff at 0a07c2db contains 24 README paths only. New CI, actual render, independent review and owner authorization for main merge are pending; no frozen changes, release, real source retry or commercial claims. Continue from latest integration/phase4-consolidation; verify exact head before review.

## Main baseline and historical branches · 2026-11-15
Owner approved merge and cleanup, then approved historical disposition. PR #27 merged to main at 26ef4a4bf1b7af0bfae61af120afb2297381780f; candidate CI #1542 success. This archive commit retains the original PR #17 handover and PR #9 alternative as parents, without importing their file trees. #17 exact content already in HANDOVER; #9 duplicate implementation deliberately excluded per ADR-0017. All new R&D starts from main. Remote branch deletion remains unexecuted by this connector; verify ancestry and actual deletion separately. Independent review, actual visual rendering, real source/host/business acceptance and release remain open.

## Root README architecture synchronization · owner directive
Owner confirmed removal of non-main branches; GitHub branches API observed main only. Base 7206c269f08ab5734cdef0a8e8a1199d9a3260e9. Root README reorganized existing 15 versioned SVGs into current architecture sections (10 knowledge-engineering views), embeds former native/host/open-capability links, corrects Domain count to 17 and main consolidation status. AGENTS and documentation standard now require same-change homepage synchronization for every major architecture change. No new logical architecture or code; actual rendering, CI and independent acceptance remain separate. RKP-001 paused; no production release or commercial claims.

## 2026-11-16 修复分支与最新 main 集成（待验收）

已获负责人授权推进 push / PR / CI 并在通过独立工程复核后合并 main。推送前发现远端 main 已前进至 `9251ddf566ce29598eadbc117699d713d5eaca79`，正常 merge 保留其 WeChat/native/host 功能、视觉样式与治理文档；online intake UTF-8 bytes 修复保留，视觉静态审计纳入统一 runner，ADR 冲突改用 [ADR-0020](../../docs/adr/0020-evaluation-review-integrity.md)。旧 297 项只表示原修复提交 Windows 3.13 的历史结果；最新集成版本的完整本机与远端四组合 CI、独立复核及确切 revision 将按实际证据补记。目前未合并修复 PR，不宣称真实来源、模型、宿主、商业或发布验收。

集成停写后实测 Windows / Python 3.13.17 独立临时 venv，`python scripts/run_checks.py` exit 0：三项静态检查通过，11 suites 共 328 项（324 pass、4 skip、0 failure/error），其中 scripts 11 项、workflow 112 项；其他 suite 计数同上表。视觉审计 104 README / 15 SVG / 15 unique local README images / 24 pending inline Mermaid / 0 static errors，实际渲染与独立视觉验收未做。四项 skip 理由同原修复记录，六项真实 Junction 通过；新视觉审计 exit 9 保留且停止后续 suite/demo 的回归通过；三条合成 demo exit 0，RUNNER_TEMP 已清空。相对最新 main，skills、registry、销售冻结清单、知识 pins 与 SAI freeze/cases/rubric 无差异。此处为合并工作树的实际工程检查；远端 CI 和固定提交独立复核仍待补记，未执行新真实源调用或付费模型。

### PR #28 固定集成候选工程验收

修复候选已 push，PR [#28](https://github.com/zhul-cloud/zhul-ai-skills/pull/28) open / ready for review；固定实现 head `3a8507cc13f34d9820e6dda6dcacedc5ae6e47d9`，base `9251ddf566ce29598eadbc117699d713d5eaca79`。此 head 有两个父提交（原修复 `451cb8d` 与最新 main），保留双方历史，无 force push。GitHub 显示 mergeable；未更改权限/保护，保护 API 为 404、rules API 为私有库套餐不支持 403，不将此视为已验证有保护。

已核此实现 head 的 push CI [#1547](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43733544209) 和 PR CI [#1548](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43733587097) 全部四组合成功。逐 job 读取 PR CI 日志：Ubuntu / Python 3.12、3.13 均 328 项 = 322 pass + 6 Windows-only Junction skip；Windows / Python 3.12、3.13 均 328 项 = 327 pass + 1 POSIX-only skip，三个 symlink 用例在 CI Windows 实际通过。每组合三项静态检查与三条合成 demo 成功；视觉审计为 104 / 15 / 15 / 24 pending / 0 error，同前述本地范围。不能用 CI Windows 的权限覆盖替代本机明确 skip，也不将 Ubuntu 的 Junction skip 算作通过。

另一个隔离评审会话对固定 `3a8507cc` 全部 32 文件相对最新 main 的 diff 复核，无阻塞；在正常用户权限 Windows 环境独立运行三项静态检查、evals 39/39、scripts 11/11、distribution 20（18 pass / 2 skip，六项真实 Junction 通过）、workflows 112（110 pass / 2 skip），合计 182 项 = 178 pass + 4 skip，exit 0。此为评审者独立实测子集，与实施者完整 328 项区分。评审确认 402 条生成消息与原 baseline 相同、冻结清单/资产 byte 与 pin 一致、两张 SVG 属性与拓扑同最新 main，仅修改文字标签。真实模型会话、双人盲评、实际 GitHub 渲染、宿主/来源/业务效果及正式发布门禁均不因工程评审通过而关闭。

以上为固定候选的合并前记录；最终文档 head 与实际合并结果如下，不再作为待合并任务。

## PR #28 合并后接管（2026-11-16）

PR [#28](https://github.com/zhul-cloud/zhul-ai-skills/pull/28) 已合并，最终 head `10c639ef3efe023fd77ad48b8494e9222e90136b`、merge/main `1391210433a6839bf22ae18723d04767614383e6`。最终 head 的 push [CI #1549](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43733804382)、PR [CI #1550](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43733809042) 与合并后 main [CI #1551](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43734006950) 均为 Ubuntu/Windows × Python3.12/3.13 四组合成功。每组合328项：Windows327 pass/1 POSIX skip，Ubuntu322 pass/6 Windows Junction skip，三项静态检查及三条合成demo成功。前述本机328项为324 pass/4 skip，隔离Reviewer为182项子集178 pass/4 skip；不能合并或互相替代覆盖。

独立工程复核覆盖 PR #28 相对当时 main 的32文件，以及最终文档增量；无阻塞，不代表对 #16/#27 全部历史工程重新独立验收。GitHub compare 与本地 main 已核一致，原修复分支两端已清理。SAI v1.1 为 prepared/not-run 新评审预登记，旧 starter/旧评分不能转换冒充新协议；C02 真实独立宿主、隔离/工具关闭、权限与费用仍须确认。当前仅整理现有验收缺口和优先级，未执行模型会话、来源采集、安装/部署、付费或发布。下一步按[路线图](../../docs/roadmap.md)及[现有矩阵](../../docs/phase4-integration-acceptance.md)推进，保留 RKP-001 暂停、38 Draft 与所有真实门禁。

## 本轮验收盘点与可执行推进（2026-11-16）

本地 `docs/acceptance-followup` 从上述 main 建立，纠正已合并/未实施等过期状态；负责人随后明确选择“知识助手：真实材料 → 学习/价值评估 → 独立复核”，后续 RKP-005 记录见下，已同步[路线图](../../docs/roadmap.md)。不计入正式 KE/KA，不授权发布、商业用途或知识登记，不扩大为私人 Wiki 全量扫描。原 BB-001 暂停、RKP-001 暂停及所有既有门禁不变。第二主体独立离线安全审查六文件、28项临时合成断言通过，无真实网络或上游执行；仅关闭代码子项，真实 egress/来源/宿主仍开放。[五例 HCQC 静态评审](../../knowledge/phase4-k03-review.md#r05--话术索引与-hcqcpartial)发现 PH-02 附件缺失不等于资料待核实，候选升级 v0.1.1 并独立复核；十段正向中英示例未变，不等于课程保真/来源权利/模型效果验收。

[视觉复核](../../docs/internet-visual-design-standard.md#7-2026-11-16-本地-svg-独立视觉复核)实际渲染15张本地SVG，553处文本；仅修 Discover01 对比度，复验通过。GitHub首页、24 README Mermaid、手机可读性仍未核。SAI verify及全新134/402任务包的矩阵/逐字消息/v1.1绑定/空未运行记录检查通过，临时包已清理；正式执行须C02确认后重新生成。原host pilot30会话未覆盖后加的codex-cloud，须首次执行前独立预登记cohort/目标矩阵，未擅改分母。

本轮必要检查：`python scripts/validate_docs.py`通过；`python scripts/audit_visual_assets.py`为104 README/15 SVG/15图像/24 pending/0 error；`git diff --check`通过。XML逐元素比对仅01 fill变化、文字和拓扑全等；skills/registry/冻结/cases/rubric/pins无改动。无运行逻辑变更，不重复全套328项回归；PR #28 CI证据不转作本轮新提交CI。提交仅本地待审阅，未push/合并/发布；确切revision见本轮Git提交。

## RKP-005 · 现有项目文档学习与价值评估（2026-11-16）

负责人请研发方建议选材，本轮选用已有[主动询盘成交旅程 v0.1.0](../../knowledge/sales/methodology/proactive-inquiry-journey.md)，目标为“客户报价后没回复，下一步怎样做、何时等/停”。这是 owner-practice 研发候选记录，含明确标注的合成例，实践效果未验证；不是新客户或新外部来源。源 Git blob `853753e7c6ca51cf8de256457fa523aed4bea189`，整份 4611 bytes 的 SHA-256 `66239ea967dbe317a4fac33d88ea1a9560e6266d73492978b31bf1d275a0185f`；原文件未改。

可信本地宿主实际执行 provided_intake 和 bridge，source/task ID `RKP-005-EXISTING-DOC`，cohort `owner-reported`、category `knowledge`、read true、derive false、value/comparison unknown、identity/editorial null。canonical record SHA-256 `f25b6733722ceeb247179d634541e9fe7978fa5c6cc1d6ae16e984cf5089aaea`；record 为 provided-text / schema 0.1.1 / partial，覆盖声明仅提供的 UTF-8 文本，未独立查验原始媒介或底层权利。两次 record/text 匹配；learn exit 0 / planned，仅直接学习计划；evaluate exit 2 / needs-input，原因是先确认适用衍生权限，未为跑通更改 flag 或代码。既有 [preview](../../applications/knowledge-assistant/preview.py) 在非 learn 路由先检查 derive_scope；CLI 未加载技能、执行模型或生成知识资产，不代表自动端到端全部通过。专属系统 Temp 后续已不可访问，未能证明手工删除；无永久源副本或完整工具日志入库。

另行 manual-agent 生成者请求 `gpt-6.1-sol / medium`，实际读取应用 mvp-instructions、knowledge-evaluator/SKILL、上述主源、proactive-sales、sales-follow-up/SKILL 五文件；仅应用与 Evaluator 作为执行指令，后两项为比较资料，未执行 sales-follow-up 技能。评价为 reuse-candidate，原始模型输出保留在本次聊天。隔离 Reviewer 请求 `gpt-6.1-sol / high`、fork none，读取同五文件及 knowledge-reviewer/SKILL，未提供作者思路；精确后端型号未知。首次摘要 v1 为 changes-required：遗漏约定等待的三类例外，及持续无反馈且无批准上限时的人工复核/暂停。主代理只接管这两处摘要修订，来源与技能不变；v2 定点复验为 ready-for-owner-review，保持 reuse-candidate。Reviewer 静态检查“明日约定但今日主动询问”“已核实重要交期变化”“持续沉默、有新资料但无批准上限”三个条件例；这不是重跑生成者行为测试、正式 KE/KA、用户效果或政策批准。

本次最终摘要 v2（上限与节奏补充来自对照 sales-follow-up，非主源新增事实）：客户收到报价后没回复，先补齐未答问题、应补资料或未兑现承诺。有约定先等；客户主动请求、真实重要更新或必要且已授权的履约事项可另行处理。无约定且适宜联系时，简短确认收件或疑问；已确认收到就不重复问。按需补真实匹配资料，不把沉默当嫌贵、不自动降价；有回复就按实际问题调整。明确拒绝或退订时停止营销；无新价值、不适宜接触或达到获批上限则暂停或结束本次跟进。持续无反馈且没有批准上限时，建议人工复核并暂停后续营销跟进；未批准的节奏不写成固定天数。四轮仅是参考，效果与最佳间隔尚未验证。

下一步由负责人判断是否有帮助，CLI 权限语义后续核对；无新增知识资产、登记、公开、商业或企业政策授权，底层权利未核验。KE-001 仍 0/216、KA-001 仍 0/144，冻结、BB-001/RKP-001 暂停及所有既有门禁不变。本次仅两份现有文档更新，文档静态检查与 diff 检查通过，不将其当成语义或行为验证；未 push/merge/发布。

### RKP-005 后续 · 六个短场景与只读评价门槛（2026-11-16）

负责人授权短业务场景、核对程序化权限门槛并作最小修订。六题预登记、首次完整输出、实际加载 blob、隔离限制及独立审阅保存在唯一[场景证据](../../applications/knowledge-assistant/validation/rkp-005-scenarios.md)：一个新生成上下文的一次六题首答，另一个隔离 Reviewer 判定六项文本判断无阻断；S6“一句”要求有低严重度精简建议，root 单句编辑后定点复核通过。不是六个独立样本、完整应用执行、真实客户效果、基线对照或双盲；正式 KE/KA 计数不变。

原 evaluate 阻断符合旧 workflow 明示的保守门禁，不认定历史代码 bug。本轮授权按 [ADR-0021](../../docs/adr/0021-read-scoped-value-evaluation.md) 细化契约，本地候选 `74c8c502472acc85512f0ab0af8b3b9a74f19f29` 仅将显式 evaluate 移到衍生检查前：可读、非敏感知识、read confirmed、Draft 已同意时，可在衍生 unknown/denied 下拟价值/限制评价；不授予衍生权或判定版权许可。Compare/review/distill/register/content-handoff（含 distill 先选 Evaluator）原门禁不变。隔离代码 Reviewer 首审未发现权限实现缺陷；90,000组旧/新差分仅符合条件的显式 evaluate 有150项变化（100项status、50项reason），其他输出逐字相同。另发现一项P3测试缺口：将含CRLF原文直接查找于JSON字符串会因转义漏检；已改查转义后去外引号的片段，并用带前后缀的泄露反例证明检测会失败。独立复核至 `445dc38bbad1968b240215220112c7de60294ece`：P3闭合、无新增阻断；正常报告通过，新断言拒绝CRLF原文及含前后缀的泄露反例，旧断言会漏检。独立定点 bridge22测试为21 pass/1既有Windows skip，文档/diff检查通过；其后仅状态文字由root复核，不称独立代码复核覆盖后继提交。无 Skill/registry/pin/schema/架构拓扑变化，故不新增或重画架构图。

候选实际 Windows Python 3.13.17 验证：系统解释器首次 apps suite 为36 pass/2 fail，合成子进程定位缺少既有 `jsonschema`，设置 UTF-8 后仍同因；非本次逻辑失败。获准临时 venv 用已审两份 requirements 的 binary wheels 安装依赖后，`python scripts/run_checks.py` exit 0：三项静态检查、11套333测试（329 pass、4既有平台 skip）、三条合成 demo；apps 38/38。未改全局依赖。静态文档/视觉检查不是实际渲染或行为验收，本轮不涉及图形变化，不重跑渲染。

同一调用使用原4611 bytes主源（blob `853753e7c6ca51cf8de256457fa523aed4bea189`，text SHA-256仍 `66239ea967dbe317a4fac33d88ea1a9560e6266d73492978b31bf1d275a0185f`）实跑 provided_intake exit 0，再以 read true/derive false、value/comparison unknown、identity/editorial null：显式 evaluate exit 0 / planned / knowledge-evaluator；相同条件 distill exit 2 / needs-input / selected []。两者 integrity 均为 record-reference-and-text-matched、draft null、model not-run、权利核实/登记/发布/release false。新 intake 含新的 observed_at，canonical record SHA `826ee6dd38c4393e548fe54818a50310aaa538e35b41b24c2d65258a53ca5496` 与上轮不同，是同一源文本的新记录验证，不是重放同一 record。源 bytes 未变；临时 venv、capture、请求及报告在同一调用 finally 核对绝对路径归属后删除，实测 cleaned true，不保留原文副本或完整日志。

下一步由负责人判断实际帮助；独立代码复核已完成至上述revision，无需更改 derive flag 跑通评价，不自动继续蒸馏。知识资产、真实来源权利、企业政策、真实模型/宿主、业务效果及发布门禁继续开放，BB-001/RKP-001 仍暂停；本地未 push/merge/发布。

## PR #29 · 合并前固定候选证据（2026-11-16）

负责人授权推送本轮修复与验证记录、创建 PR，经 CI 和独立评审后合并 main 并清理已合并分支。[PR #29](https://github.com/zhul-cloud/zhul-ai-skills/pull/29) 固定受测 head `d81a2313d9fce1da3e836c66830b738c2fa7ef72`，base `1391210433a6839bf22ae18723d04767614383e6`，6 提交、30 文件、314 行新增/44 行删除；已推送同名分支。本节为合并前记录，最终合并 revision 以 PR/Git 为准；前述“本地/未 push”等描述保留各次记录时的历史状态。

该固定 head 的 PR [CI #1553](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43740797499) 四组合全部成功，已读取完整 job 日志：Ubuntu/Windows × Python 3.12/3.13，每组合 11 套共333测试；Windows 各332 pass/1 POSIX skip，Ubuntu 各327 pass/6 Windows Junction skip，三项静态检查和三条合成 demo 均成功。与前述本机329 pass/4 skip分开记录，不把 skip 计为通过。

新隔离 Reviewer 对该 head 相对 base 的全部30文件、6提交独立复核，无阻断。实际 planner17/17、bridge22项为21 pass/1既有Windows skip，文档检查、视觉静态审计（104 README/15 SVG/15图像/24 pending/0 error）及 diff 检查通过；180,000组新旧差分仅150项符合预期的显式 evaluate 变化，其余相同。24项冻结/固定资源逐项匹配 manifest 与 base，skills/registry/schema/pins无变化；SVG XML仅Discover01 fill变化、文字拓扑相同，五例十段正向话术未变，六场景 pins及源hash吻合。此次独立复核未重跑333项全套、28项离线安全断言、实际SVG渲染或模型行为实验，不能替代对应原始证据或真实业务验收。

该 Reviewer 仅提一项非阻断措辞精确化：K03静态评审中的“无模型调用”改为“未执行受测销售应用/Skill模型行为会话”，区分实际AI评审调用与受测业务行为。后继提交仅此措辞及本文件、CHANGELOG的交付证据文案；上述固定头 CI/完整差异复核不自动覆盖后继提交，后继文档增量须另行独立复验并检查其精确 head CI。本轮未新增知识资产、正式 KE/KA 成绩、来源权利批准或产品发布，BB-001/RKP-001暂停及既有门禁不变。

## PR #30 · RKP-006 合并前固定候选证据（2026-11-16）

负责人授权普通推送本轮修复/验证记录、创建 PR，经 CI 和独立复核后合并 main 并清理已合并任务分支。`git fetch origin` exit 0 后 main 仍为 `17ad7fcbe48ab8ec6b55b6861b80c64f7a8abcfa`，候选 clean HEAD `74cc46b318e85aa71d247b7abf6e5bf9d6ceba78` 为其后5提交/9文件；普通 `git push -u origin test/knowledge-manual-acceptance` exit 0。[PR #30](https://github.com/zhul-cloud/zhul-ai-skills/pull/30) 当前为 open，尚未合并。本节及原试验各页的状态均保留各自时间边界，最终合并状态与 revision 以 PR/Git 为准。

该固定 head 的 PR [CI #1558](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43745659347) 四组合全部成功，root 已读取完整四份日志：Ubuntu/Windows × Python 3.12/3.13，每组合三项静态检查、11套333测试、三条合成 demo 成功。Windows 各332 pass/1 POSIX skip，Ubuntu 各327 pass/6 Windows Junction skip；skip 不计为通过。这是工程回归，不是模型行为或业务效果验收。

新隔离 Reviewer 对该固定 head 的全部5提交/9文件独立复核，无阻断；实跑 planner17/17、文档及 diff 检查成功；三版应用/来源 bytes及SHA、原五轮首次响应保持、六实际 Skill blob/pins 与 runtime/registry/frozen 无变化均已核对。该 Reviewer 未新增模型采样、重跑333全套或审计已删原 packet；其工程复核与先前非盲行为评分分别记录。后继三文件仅补交付/清理状态文字，上述固定头CI和完整差异复核不自动覆盖后继提交，须独立复查文档增量及精确 head CI。

正常用户权限精确核查三个已命名任务目录：正式 Temp `zhul-rkp-006-01a1df6b`、仓库 `.cache/rkp-006-manual-acceptance`、早期指定 sandbox Temp `zhul-rkp-006-13qtyrjp`，均返回 `ObjectNotFound/PathNotFound`，并非访问拒绝；本轮未执行删除，不声称手工删除过早期 sandbox。完整精确路径与边界见 [RKP-006 证据](../../applications/knowledge-assistant/validation/rkp-006-manual-chain.md#pr-30-engineering-delivery-and-exact-path-cleanup-recheck)。无扫描/清理其他 Temp、Codex 内部状态、用户文件、凭据/登录态或无关 ignored 文件。Git 内原始响应证据保留。无新增运行进程、架构图或发布；单T1文本通过、工具动作not-assessed、实用性/用户验收未确认、正式KE/KA及其他门禁不变。
