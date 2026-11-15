# ZHUL AI Skills

**An Open, Modular and Evolvable Enterprise Intelligence Operating System.**

一个开放、模块化、可持续进化的企业智能能力操作系统。

## Vision · 愿景
让每一家企业都能够构建、复用、编排、运行和持续进化自己的智能能力。

## Mission · 使命
将优秀的人类思维方法、专业知识与业务实践，转化为标准化、模块化、可复用、可验证、可持续进化的智能能力。

## Scope · 项目边界
ZHUL 提供智能能力，不建设 ERP、CRM、OA 或业务主数据系统。外部系统通过标准契约选择性集成；Fouwell 是首个企业实践场景，而非运行依赖。真实业务数据留在授权业务环境，GitHub 只管理工程资产及经授权脱敏或合成的测试案例。开放是项目方向，当前仓库公开及正式发布须另行授权。

[项目愿景](docs/project-vision.md) · [研发路线](docs/roadmap.md)

Build once. Reuse everywhere. Evolve continuously.

## 九大工程原则

### 架构设计原则

- 模块化 Modular：单一职责、清晰边界。
- 标准化 Standardized：统一接口、目录、质量门槛。
- 可复用 Reusable：分离通用能力与企业知识。
- 可组合 Composable：显式输入输出及依赖，避免循环依赖。
- 可进化 Evolvable：版本管理、测试、反馈与持续迭代。

### 知识工程原则

- 自描述 Self-Describing：模块说明目的、使用及边界。
- 自文档化 Self-Documenting：设计、代码、能力图同步演进。
- 可验证 Verifiable：验收标准与实际证据。
- 可追溯 Traceable：来源、决策、版本与变更可回溯。

[工程原则](docs/engineering-principles.md) · [文档规范](docs/documentation-standard.md) · [ADR](docs/adr/README.md)

## ZHUL 全局架构

```mermaid
flowchart TD
 U["Users · 企业用户"]:::infra
 E["External Systems · ERP / CRM / OA<br/>独立项目 · 可选集成"]:::planned
 A["Application Layer<br/>业务应用"]:::app
 W["Orchestration<br/>Invocation · Workflow · Runtime · Composition"]:::workflow
 S["Capability Layer<br/>Core · Domain · Enterprise"]:::skill
 H["Universal Host Adapter<br/>ChatGPT · Claude Code · Codex · WorkBuddy"]:::app
 U --> A --> W --> S
 E -.->|标准契约 · 外部集成待实现| A
 H --- A
 subgraph I["Infrastructure · 基础设施"]
 direction LR
 I1["Input / Output"]:::infra
 I2["Registry / Distribution"]:::infra
 end
 W --- I
 subgraph V["Evolution · 横向研发与进化"]
 direction LR
 M["Meta Skills"]:::gov
 R["Research / Evaluation"]:::gov
 F["Feedback / Regression"]:::gov
 M --- R --- F
 end
 S -.- V
 G["Engineering Governance<br/>九大工程原则 · ADR · Docs as Code · CI"]:::gov
 I --- G
 V --- G
 classDef app fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
 classDef workflow fill:#ede9fe,stroke:#9333ea,color:#581c87
 classDef skill fill:#ccfbf1,stroke:#0d9488,color:#134e4a
 classDef infra fill:#f1f5f9,stroke:#94a3b8,color:#334155
 classDef gov fill:#fef3c7,stroke:#d97706,color:#78350f
 classDef planned fill:#f8fafc,stroke:#94a3b8,color:#475569,stroke-dasharray:5 4
```

这是逻辑架构与协作地图，不代表自动宿主执行已经实现。Meta Skills 属于横向研发能力，与业务运行分离；当前应用入口为本地精确名称解析，工作流采用人工交接。

## 仓库模块导航

| 模块 | 阅读入口 |
|---|---|
| Applications | [业务应用中心](applications/README.md) |
| Inputs | [输入中心](inputs/README.md) |
| Skills | [能力地图](skills/README.md) |
| Knowledge | [知识资产中心](knowledge/README.md) |
| Docs | [技术规范](docs/README.md) |
| Research | [研究证据](research/README.md) |
| Evals | [评估实验](evals/README.md) |
| Runtime | [路由与计划](runtime/README.md) |
| Registry | [资产注册](registry/README.md) |
| Profiles | [企业配置](profiles/README.md) |
| Templates | [研发模板](templates/README.md) |
| Scripts | [校验工具](scripts/README.md) |
| GitHub | [CI 与治理](.github/ENGINEERING.md) |

## 导航

- [Skills 能力总览（架构图、技能协作与业务地图）](skills/README.md)

- [架构设计](docs/architecture.md)
- [开发规范](docs/skill-specification.md)
- [开发指南](docs/development-guide.md)
- [技能注册表](registry/skills.json)
- [苏格拉底式提问](skills/core/socratic-questioning/SKILL.md)

ZHUL 是独立产品品牌，Fouwell 是首个企业实践场景。GitHub 是 ZHUL 工程资产的唯一可信源。技能需在支持的平台按其规则安装；Git 提交不等于安装。

## Skill Factory (v0.2 development)
- [生命周期](docs/skill-lifecycle.md)
- [开源借鉴规范](docs/open-source-policy.md)
- [Research Hub](research/README.md)
- [Skill Creator (draft)](skills/meta/skill-creator/SKILL.md)

- [Skill Tester (draft)](skills/meta/skill-tester/SKILL.md)
- [Skill Reviewer (draft)](skills/meta/skill-reviewer/SKILL.md)
- [Evaluation Protocol](docs/evaluation-protocol.md)
- [Creator 首轮走查](research/evaluations/skill-creator-review-001.md)

## Research Engine (draft)
- [Research Protocol](docs/research-protocol.md)
- [repo-researcher](skills/meta/repo-researcher/SKILL.md)
- [repo-analyzer](skills/meta/repo-analyzer/SKILL.md)
- [repo-evaluator](skills/meta/repo-evaluator/SKILL.md)
- [skill-distiller](skills/meta/skill-distiller/SKILL.md)
- [首轮研究流程桌面走查](research/evaluations/research-engine-walkthrough-001.md)

## Release & Evolution Engine (draft)
- [Release & Evolution Protocol](docs/release-protocol.md)
- [skill-publisher](skills/meta/skill-publisher/SKILL.md)
- [skill-evolver](skills/meta/skill-evolver/SKILL.md)
- [Factory 端到端验收计划（未执行）](research/evaluations/factory-end-to-end-plan.md)

## First production pilot (FP-001)
- [First Principles (draft)](skills/core/first-principles/SKILL.md)
- [Research](research/analyses/first-principles-001.md)
- [Distillation](research/distillations/first-principles-001.md)
- [Test plan](skills/core/first-principles/tests/cases.md)
- [Gate record](research/evaluations/first-principles-001.md)

## Eval Engine (development)
- [Runner, blind rubric and regression instructions](evals/README.md)
- [FP-001 dataset](evals/datasets/first-principles.json)
- [Offline engine tests](evals/tests/test_engine.py)

## Eval Lab (development)
- [Experiment setup and safety](docs/eval-lab.md)
- [Semantic candidate grader and calibration](evals/lab.py)
- [Benchmark index](evals/benchmarks/README.md)

## Native Eval (development)
- [ChatGPT subscription experiment SOP](docs/native-eval-protocol.md)
- [Task generator and response importer](evals/native.py)
- [FP-001 phone pilot packet](evals/native-pilot/FP-001.md)

## Skill Runtime & Composition (draft)
- [Runtime protocol](docs/skill-runtime-protocol.md)
- [Composition protocol](docs/skill-composition-protocol.md)
- [Reference planner](runtime/README.md)
- [Composition registry](registry/compositions.json)
- [CP-001 walkthrough](research/evaluations/composition-pilot-001.md)

## Thinking Skills Pack (draft)
- [Capability map and selection guide](docs/thinking-skills-pack.md)
- [Preliminary internal design record](research/analyses/thinking-pack-001.md)

## Mao Methodology Skills Pack (draft)
- [Pack guide](docs/mao-methodology-pack.md)
- [Historical source review and adaptation](research/analyses/mao-methodology-001.md)
- [Composition registry](registry/compositions.json)

## Sales Skills Pack (draft)
- [Customer research workflow](docs/customer-research-workflow.md)
- [Legacy migration record](research/analyses/customer-research-001.md)
- [Customer research](skills/domain/customer-research/SKILL.md)
- [Customer qualification](skills/domain/customer-qualification/SKILL.md)
- [Proposed Fouwell profile](profiles/enterprise/fouwell/customer-research-v0.1.json)

## Output Contracts (draft)
- [输出中心](outputs/README.md)
- [输出契约标准](docs/output-contract-standard.md)
- [客户背调报告](outputs/customer-due-diligence/README.md)

## Input Contracts (draft)
- [输入契约标准](docs/input-contract-standard.md)
- [客户背调输入契约及路由](inputs/customer-due-diligence/README.md)

## Workflow Engine (draft)
- [业务工作流中心](workflows/README.md)
- [客户背调工作流 MVP](workflows/customer-due-diligence/README.md)
- [工作流协议](docs/workflow-engine-protocol.md)

## Business Applications (draft)
- [应用命名与设计标准](docs/application-standard.md)
- [烛龙客户背调](applications/customer-due-diligence/README.md)

- [应用调用协议](docs/application-invocation-protocol.md)

## Host Adapters (draft)
- [平台适配中心](hosts/README.md)
- [ChatGPT 部署包](hosts/chatgpt/README.md)

- [Claude Code 适配](hosts/claude-code/README.md) · [Codex 适配](hosts/codex/README.md)
- [统一导出与校验](hosts/README.md) · [跨平台评估协议](docs/cross-platform-evaluation.md)

## Distribution Manager (draft)
- [分发管理中心](distribution/README.md) · [分发协议](docs/distribution-protocol.md)

- [WorkBuddy 国内平台适配](hosts/workbuddy/README.md)

## Business Pilot
- [BP-001 四平台业务试验](evals/business-pilot-001/README.md) · [试验记录](research/evaluations/business-pilot-001.md)

## Phase 2 — Business Validation (development)
- [BB-001 业务质量基准](evals/benchmarks/business-001/README.md) · [问题与验证记录](research/evaluations/business-benchmark-001.md)。合成案例已准备，实际独立行为测试尚未执行。

### Customer Communication Skills (draft)
- [烛龙客户解读](skills/domain/customer-message-analysis/README.md) · [烛龙英文回复](skills/domain/business-english-reply/README.md) · [迁移记录](research/analyses/customer-communication-001.md)。独立技能，非新增注册应用，宿主行为待验收。

### Sales Assistant (manual pilot Draft)
- [烛龙销售助手](applications/sales-assistant/README.md) · [产品与能力架构](applications/sales-assistant/product-spec.md) · [SA-001 验收](evals/sales-assistant-001/README.md)。已立项，手工 MVP 指令已编写，未注册或实测。

[手工试用](applications/sales-assistant/manual-pilot.md) · [开源调研](research/analyses/sales-assistant-001.md)。

[烛龙销售沟通 · Draft](skills/domain/sales-conversation/README.md) — 独立候选，未接入冻结销售助手；[专项调研](research/analyses/sales-conversation-001.md)。

销售沟通 v0.2.0：[双轴沟通模型](skills/domain/sales-conversation/references/conversation-model.md) · [关系场景回归](skills/domain/sales-conversation/tests/relationship-cases.md)。

[烛龙需求挖掘 · Draft](skills/domain/sales-discovery/README.md) · [专项调研](research/analyses/sales-discovery-001.md)。

[Human Communication Standard v1.0](docs/human-communication-standard.md) · [HCQC-001](evals/human-communication-001/README.md) — 共享真人化沟通质量规范，候选验收未执行。

[烛龙销售跟进 · Draft](skills/domain/sales-follow-up/README.md) · [调研](research/analyses/sales-follow-up-001.md)。

[烛龙异议处理 · Draft](skills/domain/objection-handling/README.md) · [专项调研](research/analyses/objection-handling-001.md)。

## Sales Knowledge Base
[烛龙销售知识库](knowledge/sales/README.md) · [知识资产规范](docs/knowledge-standard.md)。文档知识与技能执行分离，未实现自动检索或业务验证。

## ZHUL Worldview
[共享认知底座 v1.0.0](knowledge/worldview/README.md) · [版本化引用标准](docs/worldview-reference-standard.md) · [WV-001](evals/worldview-001/README.md)。跨领域设计参考，未自动加载或绑定部署。

[烛龙成交推进 · Draft](skills/domain/deal-closing/README.md) · [成交方法论](knowledge/sales/methodology/deal-closing.md) · [专项调研](research/analyses/deal-closing-001.md)。

[烛龙客户开发 · Draft](skills/domain/customer-development/README.md) · [开发方法论](knowledge/sales/methodology/customer-development.md) · [专项调研](research/analyses/customer-development-001.md)。

[烛龙销售教练 · Draft](skills/domain/sales-coaching/README.md) · [教练方法论](knowledge/sales/methodology/sales-coaching.md) · [专项调研](research/analyses/sales-coaching-001.md)。
