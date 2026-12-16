# 烛龙销售助手 | ZHUL Sales Assistant

Codex v0.1.0 可从[三助手安装指南](../../hosts/codex/assistants.md)单独安装。以下手工候选与历史验证记录保留原状态。

ID: sales-assistant. 产品设计 v1.0；手工试用指令 v0.1.0 Draft，manual-pilot Draft / not registered / host execution not-run。定位：让不懂英文、缺乏销售经验的业务员能理解客户、主动创造沟通价值、推进商机，而非代替人自主成交。
[产品规格](product-spec.md) · [协作工作流](workflow-spec.md) · [业务验收](../../evals/sales-assistant-001/README.md)
## 应用架构
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 U["Salesperson · 中文操作"]:::app
 A["ZHUL Sales Assistant · 设计"]:::app
 R["Intent Routing · 计划"]:::workflow
 C["Customer Message Analysis · Draft"]:::skill
 E["Business English Reply · Draft"]:::skill
 L["Sales Conversation Loop · 计划"]:::workflow
 P["Enterprise Policy · 可选授权配置"]:::planned
 G["Human Review · 人工确认"]:::gate
 O["中文理解 + 英文草稿 + 下一步"]:::app
 U -.-> A -.-> R
 R -.-> C & E & L
 C -.-> L
 L -.-> E
 P -.-> L
 E -.-> G -.-> O
 classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
 classDef workflow fill:#F1ECFF,stroke:#6941C6,color:#17233E
 classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
 classDef gate fill:#FFF3D9,stroke:#975711,color:#17233E
 classDef planned fill:#F6F8FF,stroke:#64748B,color:#475569,stroke-dasharray:5 4
```
蓝色应用/交付、紫色流程、青色已有 Draft 技能、琥珀色人工确认、灰色计划/配置；所有虚线均为拟议协作，不代表路由器、宿主安装或自动执行已实现。
## 技能协作
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 I{"用户实际目标"}:::workflow
 I -.->|理解客户| M["customer-message-analysis"]:::skill
 I -.->|中文转英文| W["business-english-reply"]:::skill
 I -.->|跟进 / 主动推进| S["Sales Conversation Loop"]:::planned
 M -.-> S
 S -.->|已确认事实及拟议草稿| W
 W -.-> H["人工审阅及自行发送"]:::gate
 classDef workflow fill:#F1ECFF,stroke:#6941C6,color:#17233E
 classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
 classDef gate fill:#FFF3D9,stroke:#975711,color:#17233E
 classDef planned fill:#F6F8FF,stroke:#64748B,color:#475569,stroke-dasharray:5 4
```
不强制串联；直接英文表达保持原意。已有手工宿主 MVP 指令，待独立测试再注册、分发。销售助手不替代背调、不自动发送或更新CRM，不写业务数据库。真实客户信息仅在授权业务环境处理。

## MVP 试用
[应用执行指令](mvp-instructions.md) · [Claude Code 手工试用](manual-pilot.md) · [冻结资源](frozen-assets.json) · [开源调研](../../research/analyses/sales-assistant-001.md)。不是自动调用、正式安装或真实测试结果。

## 对客表达质量（后续候选）
[Human Communication Standard v1.0](../../docs/human-communication-standard.md) 为新增/修订对客能力共同规范；[HCQC-001](../../evals/human-communication-001/README.md) 先对照冻结 MVP 与追加规范的候选，不改冻结执行指令，不声称已集成或生效。

[销售知识库](../../knowledge/sales/README.md) v0.1.0 — 人类培训与未来候选参考，不属于冻结MVP执行资产，尚未集成。

## Phase 3 集成与验证
[集成计划及资产盘点](integration-plan.md)：候选路由与对照设计，未运行或注册，不改变冻结 MVP。

## P3-02 编排设计
[编排规范](orchestration-spec.md) · [路由冲突矩阵](routing-cases.md) · [ADR 0013](../../docs/adr/0013-sales-assistant-orchestration.md)。设计稿，未集成、未运行；冻结 MVP 不变。

## P3-03 评估工程
[SAI-001](../../evals/sales-integration-001/README.md) 预登记，未运行；与原 SA-001、HCQC-001 独立验收记录区分。

## v0.2 候选体验设计（并行设计）
[产品与使用体验设计](experience-design.md)：对话优先、按需深度、销售协作及个性化边界。设计稿，未改变冻结 MVP、未集成或注册。

## PX-02 用户旅程
[全生命周期用户旅程](user-journey.md)：九类业务场景与独立陪练轨道、四组合成交互走查；非 CRM 阶段、非已实现能力。

## PX-03 个性化配置设计
[Personalization Specification](personalization-spec.md)：企业政策、业务员呈现偏好、客户/商机上下文三层逻辑输入及冲突处理。未实现配置加载或批准生产配置。

## PX-04 响应与交互交付设计
[Response & Interaction Standard](response-interaction-standard.md)：按意图及呈现深度交付，主动沟通与四类价值跟进、保真复核及十二个合成示例。候选体验规范，非运行契约或已验证行为。

## PX-05 Codex 工程接管
[Codex Engineering Handover](codex-handover.md)：产品候选、冻结资源、工程证据、C01–C08 执行顺序及阻断条件。仅接管设计，未授权付费模型、集成、合并或发布。

## Practice Mode · 实践模式（Draft 并行候选）
[独立执行指令](practice-instructions.md) · [权限模型](../../docs/capability-permission-model.md) · [SP-001 验收](practice-validation.md)。入口 `$zhul-sales-assistant-practice`，版本 v0.1.0-practice.2；默认 Sandbox，仅明确任务授权后允许实际可用的公开读。复用冻结两项 Domain 与 HCQC，新增必要性优先、渠道适配、最小沟通负担及客户上下文隔离规则；保持原离线入口；不读取私有资料、执行 Shell、写入/发送、不改变 v0.2 集成状态。practice.1 的行为证据与冻结资产保持不变。

## Enterprise Knowledge & SOP Integration（Draft 并行候选）
[集成规范](enterprise-knowledge-integration.md) · [手工试验](enterprise-knowledge-pilot.md) · [SEK-001](../../evals/sales-enterprise-knowledge-001/README.md)。仅授权材料与候选引用计划，不改变原冻结或正式集成门禁。

![Enterprise Sales Knowledge Integration](../../docs/assets/architecture/sales-enterprise-knowledge-integration.svg)

## Customer Context / ERP Handoff（Draft）
[交接契约](customer-context-handoff.md) · [负责人验收清单](sales-acceptance-handoff.md)。仅合成数据的离线候选，未持久化、未调用模型或 ERP。

![Sales customer context handoff](../../docs/assets/architecture/sales-customer-context-handoff.svg)

## 综合集成候选（Draft）
[三线整合与预检证据](integration-candidate-checkpoint.md)：合成离线查验，不接入已安装入口、真实知识或 ERP，未执行模型行为。

## 统一编排候选（Draft）
[合成手工指令及参考](unified-orchestration-pilot.md) · [顶层资源 pins](unified-orchestration-pins.json) · [拟议验收](../../evals/sales-unified-orchestration/README.md)。复用既有架构，编排/回执形状离线预检，未接安装入口、真实模型或宿主。

## 执行与交互候选（Draft）
[合成手工执行包](execution-packet-pilot.md) · [15项资源固定清单](execution-packet-pins.json)。实际字节校验与按需组装、响应结构/摘要关联；没有实际模型调用、自动分类、UI 或真实企业宿主。沿用现有集成架构。


## 第一阶段产品载体：Codex 中唯一的 `zhul-sales-assistant`

负责人最新决策：第一阶段仅用 Codex 直接调用 **`$zhul-sales-assistant`**；不开发单独销售助手 UI，ERP 界面另由 ERP 项目建设；不对业务员显示 `-vnext`、`-draft` 或其他销售助手名称。PR #58 的 Codex 安装器选择包正在使用该固定名称、替换新一版候选内容；旧版源文件不变，受管理旧安装通过备份/原子迁移而非直接覆盖。升级目标是**自动发现已批准 Beta 更新并安全切换，下一新会话生效**；Beta.1 已预发布，原更新器仅接受私有仓库，公开源兼容修复仍需单独安装。仅可供模拟试用，不获真实客户数据授权。参见 [分发与升级](../../hosts/universal-installer.md)。

## vNext 三能力隔离 Draft 首批产品实现（未安装）

[可运行手工入口与回滚说明](vnext-draft-candidate.md) · [应用指令](vnext-draft-instructions.md) · [Python 请求包编译器](vnext_draft_candidate.py) · [Codex 本地模型执行桥](vnext_codex_host.py) · [合成使用示例](vnext-draft-synthetic-example.json)。

这是在现有 v0.2 基线旁新增的候选实现，复用原固定资源及 compile_turn/prepare，已包含 NBA + 五维/七目的 + 合成证据卡准入；可以生成给独立模型宿主的合成 Prompt 并验证人工取得的四字段回复结构。**已完成一次真实合成首答及结构检查；人工/独立 HCQC 待审，没有真实企业授权验证或 ERP 接口；不改变 PR #52 Formal36 或已安装 v0.2。** 业务员单命令手工入口、原始首答、宿主限制与证据索引统一见上方运行说明。

## Codex 销售助手与历史 Beta 通道

[直接安装](../../README.md#quickstart)仅需选择销售助手并确认安装。显式调用后直接处理模拟问题。复用原专业参考、[人类沟通标准](../../docs/human-communication-standard.md)及 HCQC，未改变知识内容。独立自然度、语义保真和全量模型行为复测待完成。原预发布包和评估基线保持不变。

业务员仅用 `$zhul-sales-assistant`。 [安装、暂停、固定与回滚](../../hosts/codex/sales-beta.md) · [实际验证及未关闭门禁](beta-delivery.md)。复用现有三能力与知识，不新增专业 Skill；冻结及正式行为计数不变。

![Beta updater Draft](../../docs/assets/architecture/sales-beta-update.svg)
