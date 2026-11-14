# ZHUL AI Skills

不仅仅是一个 Prompt 仓库，而是 ZHUL 的一套可以持续进化的企业 AI 能力基础设施。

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
 U["User Layer<br/>用户层"]:::user
 A["Application Layer<br/>业务应用层"]:::app
 W["Workflow Layer<br/>业务流程层"]:::workflow
 S["Skill Layer<br/>Core / Domain / Enterprise"]:::skill
 U --> A --> W --> S
 subgraph I["Infrastructure · 工程基础设施"]
 direction LR
 I1["Input Center<br/>输入标准化"]:::infra
 I2["Output Center<br/>输出标准化"]:::infra
 I3["Runtime Center<br/>路由与计划"]:::infra
 I4["Registry Center<br/>资产注册"]:::infra
 I5["Evaluation Center<br/>质量评估"]:::infra
 I6["Research Center<br/>研究与进化"]:::infra
 end
 W --- I
 G["Engineering Governance<br/>九大工程原则 · ADR · Docs as Code · CI"]:::gov
 I --- G
 classDef user fill:#f1f5f9,stroke:#64748b,color:#334155
 classDef app fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
 classDef workflow fill:#ede9fe,stroke:#9333ea,color:#581c87
 classDef skill fill:#ccfbf1,stroke:#0d9488,color:#134e4a
 classDef infra fill:#f1f5f9,stroke:#94a3b8,color:#334155
 classDef gov fill:#fef3c7,stroke:#d97706,color:#78350f
```

这是逻辑架构与协作地图，不代表自动宿主执行已经实现。Meta Skills 属于横向研发能力，与业务运行分离；当前应用入口为本地精确名称解析，工作流采用人工交接。

## 仓库模块导航

| 模块 | 阅读入口 |
|---|---|
| Applications | [业务应用中心](applications/README.md) |
| Inputs | [输入中心](inputs/README.md) |
| Skills | [能力地图](skills/README.md) |
| Docs | [技术规范](docs/README.md) |
| Research | [研究证据](research/README.md) |
| Evals | [评估实验](evals/README.md) |
| Runtime | [路由与计划](runtime/README.md) |
| Registry | [资产注册](registry/README.md) |
| Profiles | [企业配置](profiles/README.md) |
| Templates | [研发模板](templates/README.md) |
| Scripts | [校验工具](scripts/README.md) |
| GitHub | [CI 与治理](.github/README.md) |

## 导航

- [Skills 能力总览（架构图、技能协作与业务地图）](skills/README.md)

- [架构设计](docs/architecture.md)
- [开发规范](docs/skill-specification.md)
- [开发指南](docs/development-guide.md)
- [技能注册表](registry/skills.json)
- [苏格拉底式提问](skills/core/socratic-questioning/SKILL.md)

ZHUL 是独立产品品牌，Fouwell 是首个企业实践场景。GitHub 是技能资产的唯一可信源。技能需在支持的平台按其规则安装；Git 提交不等于安装。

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
