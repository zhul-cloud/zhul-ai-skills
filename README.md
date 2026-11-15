# ZHUL AI Skills · 烛龙

**An Open, Modular and Evolvable Enterprise Intelligence Operating System.**

一个开放、模块化、可持续进化的企业智能能力操作系统。

**Build once. Reuse everywhere. Evolve continuously.**  
一次研发，多场景复用，持续进化。

[快速开始](#quickstart) · [总体架构](#architecture) · [能力地图](#capabilities) · [平台分发](#distribution) · [研发与验证](#engineering) · [路线图](docs/roadmap.md)

> 当前处于研发与业务验证阶段。仓库现为私有，开放是长期方向；Draft 资产仅供明确授权试验。安装包构建与 CI 通过不代表实际宿主或业务效果已验证。

## Overview · 项目介绍

企业不缺少 AI 模型，缺少的是可以持续积累、复用和验证的专业智能能力。ZHUL 将思维方法、专业知识与业务经验沉淀为标准 Skill，再按业务目标组合成应用，并适配不同 AI 宿主。

- **Vision · 愿景**：让每一家企业都能够构建、复用、编排、运行和持续进化自己的智能能力。
- **Mission · 使命**：将优秀的人类思维方法、专业知识与业务实践，转化为标准化、模块化、可复用、可验证、可持续进化的智能能力。

**Skill 是可版本化的能力单元**（SKILL.md + 必要参考资源与验收）；Application 面向完整业务目标，可复用多个 Skill 和契约；Knowledge 是参考资产而非自动运行指令。简单任务无需强制编排。

ZHUL 管理的是智能能力工程资产，而不是客户、订单、库存或财务主数据。ERP、CRM、OA 保持独立；Fouwell 是首个企业实践场景，不是通用运行依赖。

[愿景与项目边界](docs/project-vision.md) · [应用中心](applications/README.md)

## Quickstart

### 1. 体验烛龙销售助手（Draft）

无需调用 API 的人工宿主试验：在可信 checkout 中获取冻结 v0.1.0 的三份执行文件，将实际内容提供给支持文本指令的 AI 宿主。

| 文件 | 职责 |
|---|---|
| [mvp-instructions.md](applications/sales-assistant/mvp-instructions.md) | 应用级协作指令 |
| [customer-message-analysis](skills/domain/customer-message-analysis/SKILL.md) | 客户解读 |
| [business-english-reply](skills/domain/business-english-reply/SKILL.md) | 英文表达 |

明确选择应用并同意 Draft 试验，随后使用虚构场景：

```text
启动烛龙销售助手，我同意 v0.1.0 Draft 试验。
仅使用我提供的资料，不联网、不发送、不写业务系统。
客户询价 AX-7（虚构），采购尚在核实价格。
现在可以和客户聊什么？
```

助手提供建议和草稿；人负责核实与发送。缺少指令则不能声称已加载。以上为使用示例，非模型测试结果。

[完整手工试用指南](applications/sales-assistant/manual-pilot.md) · [冻结清单](applications/sales-assistant/frozen-assets.json) · [ChatGPT 原生 ZIP 试验](hosts/chatgpt/README.md)

### 2. 开发者本地检查

从获授权的开发分支 checkout 根目录执行；核心校验使用 Python 3（CI 使用 Python 3.12），其他工作流测试按模块说明安装经审阅的依赖。

```bash
python3 scripts/validate.py
python3 scripts/validate_docs.py
python3 -m unittest discover -s evals/tests -v
```

这些命令不会证明模型能力或宿主安装。完整检查参见 [CI 与治理](.github/ENGINEERING.md)。

## Architecture

### Target Architecture · 长期目标蓝图

![ZHUL 目标架构](docs/assets/architecture/target-architecture.svg)

在保留现有智能能力运行与研发进化体系的基础上，规划企业知识库、企业系统集成和跨部门智能应用。浅色实框为现有资产或约束（仍待独立验收），琥珀虚框为规划能力；不代表已实现、已排期或获准接通生产系统。

| 阶段 | 交付目标 |
|---|---|
| Phase 1–3（现有研发阶段） | 基础工程、业务验证与销售助手集成；保留既有独立验收门禁 |
| Phase 4（规划） | 企业知识体系：销售、产品、采购、SOP、企业政策与经验的版本化知识资产 |
| Phase 5（规划） | 企业系统集成：ZHUL ERP 优先候选，授权只读契约、合成测试及受控试点；写入另行审批 |
| Phase 6（规划） | 企业智能应用：采购、营销、运营、经营分析，按实证价值逐步扩展 |

[完整目标蓝图、知识缺口及分期门禁](docs/target-architecture.md) · [Phase 4-K01 知识基础](knowledge/phase4-k01.md) · [独立 ZHUL ERP 仓库](https://github.com/zhul-cloud/zhul-erp)

现有架构与目标架构分别展示，以免混淆当前工程资产和规划功能。

### 1. System Architecture · 总体架构

烛龙包含两大互补体系：**Intelligence Runtime（智能能力运行）**负责业务使用，**Skill Engineering（技能研发与进化）**负责能力供给、评估和维护。两者共享工程基础设施，通过受控研发交付和业务反馈形成闭环。

![System Architecture · 系统总体架构](docs/assets/architecture/system-architecture.svg)

<details>
<summary>Mermaid source · 逻辑图源码</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
    H["Experience & Hosts · 用户与 AI 宿主<br/>ChatGPT / Codex / Claude Code / WorkBuddy"]:::infra
    subgraph R["A · Intelligence Runtime | 智能能力运行"]
        direction TB
        A["Application Layer · 业务应用<br/>客户背调 / 销售助手"]:::app
        O["Orchestration Layer · 编排<br/>Invocation / Workflow / Runtime / Composition"]:::workflow
        S["Capability Layer · 原子能力<br/>Core / Domain / Enterprise（规划）"]:::skill
        A --> O --> S
    end
    subgraph D["B · Skill Engineering | 研发与进化"]
        direction TB
        RE["Research Engine · 研究<br/>Researcher / Analyzer / Evaluator / Distiller"]:::gov
        SF["Skill Factory · Meta Skills<br/>Creator / Tester / Reviewer"]:::gov
        EV["Evaluation Infrastructure · 评估<br/>Eval Engine / Eval Lab / Native Eval"]:::gov
        EL["Release & Evolution · 发布与进化<br/>Publisher / Evolver / Feedback / Regression"]:::gov
        RE -.-> SF -.-> EV
        EL -.-> EV
    end
    subgraph I["C · Shared Infrastructure | 共享基础设施与工程治理"]
        direction LR
        K["Knowledge / Profiles<br/>Worldview / Domain Knowledge / 企业政策"]:::infra
        C["Input / Output<br/>输入适配 / 契约 / 输出校验与渲染"]:::infra
        P["Registry / Distribution<br/>注册、宿主适配与分发"]:::infra
        G["Governance · Docs / ADR / CI<br/>规范、模板、校验、安全与人工审批"]:::infra
    end
    H -.-> A
    H -.-> RE
    H -.->|独立 Skill 试用| S
    EV -.-> Q["Review Gate · 证据与人工授权<br/>Draft 试用 / 正式发布分别控制"]:::gov
    Q -.-> P
    P -.->|受控版本交付| S
    S -.->|授权、脱敏业务反馈| EL
    EL -.->|反馈与回归| RE
    O --- C
    S -.-> K
    SF --- G
    Q --- G
    X["External Systems · ERP / CRM / OA<br/>独立业务系统 · 可选集成未实现"]:::planned
    X -.-> A
    classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
    classDef workflow fill:#F1ECFF,stroke:#6941C6,color:#17233E
    classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
    classDef gov fill:#FFF3D9,stroke:#975711,color:#17233E
    classDef infra fill:#F0F3FA,stroke:#64748B,color:#17233E
    classDef planned fill:#F6F8FF,stroke:#64748B,color:#475569,stroke-dasharray:5 4
```

</details>

| 研发基础设施 | 职责与入口 |
|---|---|
| Research Engine · 研究引擎 | [Research Hub](research/README.md)：候选研究、分析、评估与独立蒸馏 |
| Skill Factory · 研发工厂 | [Meta Skills](skills/meta/README.md)：九项 Draft 研发能力，角色分工与人工评审 |
| Evaluation Infrastructure · 评估设施 | [Eval Engine](evals/README.md)、[Eval Lab](docs/eval-lab.md)、[Native Eval](docs/native-eval-protocol.md)：离线工具、候选评审和独立宿主试验 |
| Release & Evolution · 发布与进化 | [生命周期](docs/skill-lifecycle.md)、[发布协议](docs/release-protocol.md)：版本、反馈、回归、评审和授权发布 |
| Shared Infrastructure · 共享支撑 | [注册](registry/README.md)、[分发](distribution/README.md)、[技术规范](docs/README.md)、[CI](.github/ENGINEERING.md)，以及知识、配置、输入输出契约与模板校验 |

**两条使用路径**：业务应用通过场景输入、编排与 Skill 交付结果；简单任务或独立思维 Skill 可由合适宿主直接使用，不必经过应用工作流。现有本地 Core planner 仅编译已分类意图；宿主原生发现与实际调用需独立验收。

**业务交付边界**：复杂业务资料经 [输入适配](inputs/README.md) → 确定性清洗/校验与人工确认 → 场景路由计划、Skill 人工交接 → [输出契约](outputs/README.md) 的校验、必要渲染和人工复核；简单对话无需强制结构化。现有参考实现限具体场景，语义自动提取、外部业务连接与通用执行器未实现。

**研发供给边界**：评估结果不得直接触发部署；Draft 试验须显式许可，正式发布须同版本证据、独立评审、安全/许可检查和负责人批准。真实业务反馈经授权及脱敏复核后进入研究与回归，不自动写回运行指令。

蓝色：应用；紫色：编排；青色：原子能力；琥珀色：研发与进化；灰色：共享支撑。实线表达逻辑职责或参考实现关系，不是生产调用链；虚线表示人工接入、参考、研发协作、反馈或规划集成。Meta Skills 不进入业务运行依赖；评估和发布仍遵守独立验证与人工授权门禁。现有 Runtime 仅编译计划，工作流采用人工交接；不存在已经完成的通用自动模型执行、自动多 Agent 研发流水线或生产外部系统接口。

### 2. Capability Architecture · 能力分层与知识分离

![Capability Architecture · 技能与知识分层](docs/assets/architecture/capability-architecture.svg)

<details>
<summary>Mermaid source · 逻辑图源码</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
    E["Enterprise · 企业技能<br/>企业专属能力（规划）"]:::planned
    D["Domain · 领域技能<br/>销售 / 未来其他业务领域"]:::skill
    C["Core · 核心技能<br/>思考 / 分析 / 决策 / 实践"]:::skill
    M["Meta · 技能研发工厂<br/>研究 / 创建 / 测试 / 评审 / 进化"]:::gov
    K["Knowledge · 可复用知识"]:::infra
    P["Profiles · 企业配置"]:::infra
    E --> D
    E --> C
    D --> C
    M -.->|研发服务| D
    M -.->|研发服务| C
    K -.->|按需参考| D
    P -.->|经授权政策| E
    classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
    classDef gov fill:#FFF3D9,stroke:#975711,color:#17233E
    classDef infra fill:#F0F3FA,stroke:#64748B,color:#17233E
    classDef planned fill:#F6F8FF,stroke:#64748B,color:#475569,stroke-dasharray:5 4
```

</details>

实线为允许的技能依赖方向，并非所有技能已经存在依赖；虚线为研发或显式参考关系。通用技能不硬编码企业政策，知识不替代执行规则，Meta 负责研发而非业务运行。

[完整架构](docs/architecture.md) · [技能规范](docs/skill-specification.md) · [组合协议](docs/skill-composition-protocol.md) · [知识规范](docs/knowledge-standard.md)

## Capabilities

### Business Applications · 业务应用

| 应用 | 业务目标 | 当前状态 |
|---|---|---|
| [烛龙客户背调](applications/customer-due-diligence/README.md) | 客户真实性、背景与跟进价值调查 | v0.1.0 Draft；已注册，本地人工工作流 |
| [烛龙销售助手](applications/sales-assistant/README.md) | 客户解读、英文沟通、销售协作 | v0.1.0 冻结人工 MVP；未注册 |
| [销售助手 v0.2.0](applications/sales-assistant/integration-plan.md) | 主动销售、专项协作、个性化、陪练 | 候选设计与评估准备；正式集成未通过门禁 |

其他业务应用为规划方向，见 [应用目录](applications/README.md)。独立 Skill 与已注册应用不是同一概念。

### Skill Library · 技能库

截至 2026-11-15，注册表包含 **38 个 Draft Skills**，不表示已通过行为验收。

| 层级 | 数量 | 代表能力与入口 |
|---|---:|---|
| [Core](skills/core/README.md) | 12 | 第一性原理、苏格拉底式提问、批判性思维、系统思维、战略思维等 |
| [Domain](skills/domain/README.md) | 11 | 客户研究、资格判断、消息解读、英文回复、销售沟通、需求挖掘、跟进、异议处理、成交、客户开发、销售教练 |
| [Meta](skills/meta/README.md) | 9 | 开源研究、分析、评估、蒸馏、技能创建、测试、评审、发布和进化 |
| [Enterprise](skills/enterprise/README.md) | 0 | 企业专属能力扩展位置；配置另行管理 |

[技能完整清单](skills/README.md) · [注册表](registry/skills.json) · [思维技能包](docs/thinking-skills-pack.md) · [方法论技能包](docs/mao-methodology-pack.md)

### Knowledge · 知识资产

| 资产 | 定位 |
|---|---|
| [Worldview](knowledge/worldview/README.md) | 通用认知与决策设计参考 |
| [Sales Knowledge Base](knowledge/sales/README.md) | 销售思想、方法论、分析模型、行动指南和合成案例 |
| [Enterprise Profiles](profiles/README.md) | 企业身份、政策与参数，审批和版本独立 |

#### Knowledge Collaboration Architecture · 知识协作架构

![Knowledge Collaboration Architecture · 知识协作架构](docs/assets/architecture/knowledge-collaboration-architecture.svg)

[Knowledge Collaboration Architecture · 知识协作架构](docs/knowledge-collaboration-architecture.md) 明确个人、企业及外部知识源经受控知识工程形成版本化资产，Skill 按需引用与独立验证，ERP 独立维护商品档案及实际业务数据；[K03 盘点计划](knowledge/phase4-k03-plan.md) 已有初步本地统计及 Draft 候选，[R01–R08 接管审计](knowledge/phase4-k03-review.md) 已提交审阅候选，整体验收未完成。

#### Knowledge Value Chain · 知识价值链

![Knowledge Value Chain · 知识价值链](docs/assets/architecture/knowledge-value-chain.svg)

[Knowledge Value Chain · 知识价值链（规划）](docs/knowledge-value-chain.md)：多格式知识采集、原创内容工厂及知识产品，兼顾企业智能价值与个人知识分享；不复制 ERP 商品档案，不默认自动采集或发布。

知识默认不自动注入运行时。Fouwell 配置仍有待审批提案，不能据此承诺价格、评分或其他业务条件。

## Distribution

一次研发，通过宿主适配交付；不假定各平台拥有相同的能力。

![Distribution Architecture · 多平台适配与分发](docs/assets/architecture/distribution-architecture.svg)

<details>
<summary>Mermaid source · 逻辑图源码</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
    R["GitHub · 可信工程源码"]:::infra
    P["Host Adapter · 导出 / 打包 / 校验"]:::app
    R --> P
    P --> C["ChatGPT · Project 资源包"]:::infra
    P --> N["ChatGPT · Native Skill ZIP"]:::infra
    P --> D["Codex · 项目级 Skills"]:::infra
    P --> L["Claude Code · 项目级 Skills"]:::infra
    P --> W["WorkBuddy · ZIP"]:::infra
    C -.-> G["人工确认 / 宿主验收"]:::gov
    N -.-> G
    D -.-> G
    L -.-> G
    W -.-> G
    classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
    classDef infra fill:#F0F3FA,stroke:#64748B,color:#17233E
    classDef gov fill:#FFF3D9,stroke:#975711,color:#17233E
```

</details>

实线表示仓库现有导出或打包路径（不同应用支持范围不同）；虚线表示需实际宿主确认。Codex / Claude Code 的本地管理工具仅负责受控项目目录文件部署。

| 平台 | 分发入口 | 当前边界 |
|---|---|---|
| [ChatGPT](hosts/chatgpt/README.md) | 客户背调 Project 包；销售助手 v0.1 Native ZIP | ZIP 已构建，原生安装与全局发现待验收；账户须具备 Skills 权限 |
| [Codex](hosts/codex/README.md) | 客户背调项目级包 | 本地管理工具，宿主发现与执行待验收 |
| [Claude Code](hosts/claude-code/README.md) | 客户背调项目级包 | 本地管理工具，宿主发现与执行待验收 |
| [WorkBuddy](hosts/workbuddy/README.md) | 客户背调 ZIP | 手工上传，实际宿主待验收 |

从可信 checkout 创建 ChatGPT 销售助手 Draft 安装包（输出路径须不存在）：

```bash
python3 hosts/chatgpt/native_sales.py pack --out /tmp/zhul-sales-assistant.zip --allow-draft
python3 hosts/chatgpt/native_sales.py verify --bundle /tmp/zhul-sales-assistant.zip
```

[平台适配](hosts/README.md) · [分发管理](distribution/README.md) · [原生宿主验收 NS-001](hosts/chatgpt/native-sales-acceptance.md)

## Engineering

### R&D Collaboration · 研发协作

Codex + 本地 Git 为主要研发工作台，覆盖产品、架构、研究、知识、Skill 设计、实现、测试和评审；ChatGPT 用于可选产品体验与业务实践；GitHub 是可信工程资产源，负责人保留重大决策、成本权限及发布授权。按职责而非工具分工，独立评估不由开发会话自评替代。

[研发协作规范](docs/rd-collaboration-standard.md) · [接管指南](context/HANDOVER.md)

### Skill Factory · 研发与进化

![Evolution Architecture · 研发与持续进化](docs/assets/architecture/evolution-architecture.svg)

<details>
<summary>Mermaid source · 逻辑图源码</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
    A["真实业务问题 / 反馈"]:::infra
    B["Research · 研究与证据"]:::gov
    C["Distill & Design · 蒸馏与设计"]:::gov
    D["Build · 实现 Skill / Application"]:::skill
    E["Validate · 静态 / 独立行为 / 宿主"]:::gov
    F{"Review · 证据与授权充分？"}:::gov
    G["Release · 版本化分发"]:::app
    A --> B --> C --> D --> E --> F
    F -->|通过且获授权| G
    F -->|不通过| C
    G -->|真实使用反馈| A
    classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
    classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
    classDef gov fill:#FFF3D9,stroke:#975711,color:#17233E
    classDef infra fill:#F0F3FA,stroke:#64748B,color:#17233E
```

</details>

简化生命周期概念图，不代表自动研发流水线。研究先行、提炼不照搬、证据驱动；Meta Skills 协作仍需人工评审。完整阶段与门禁见 [生命周期](docs/skill-lifecycle.md) 和 [发布协议](docs/release-protocol.md)。

### 九大工程原则

| Architecture · 架构 | Knowledge Engineering · 知识工程 |
|---|---|
| Modular 模块化 | Self-Describing 自描述 |
| Standardized 标准化 | Self-Documenting 自文档化 |
| Reusable 可复用 | Verifiable 可验证 |
| Composable 可组合 | Traceable 可追溯 |
| Evolvable 可进化 | |

[工程原则](docs/engineering-principles.md) · [开发指南](docs/development-guide.md) · [文档规范](docs/documentation-standard.md) · [ADR](docs/adr/README.md)

### Evaluation · 评估与证据

| 模块 | 职责 |
|---|---|
| [Eval Engine](evals/README.md) | 离线评估执行、评分、回归 |
| [Eval Lab](docs/eval-lab.md) | 语义评审候选与校准 |
| [Native Eval](docs/native-eval-protocol.md) | 独立宿主会话试验 |
| [SAI-001](evals/sales-integration-001/README.md) | 销售助手多组对照预登记与离线执行工具 |

工程测试、实际模型行为、宿主安装、商业价值和正式发布是不同门禁。不将模拟数据、探索性结果或 CI 当作真实模型质量证明。

## Project Structure · 工程目录

| 目录 | 职责 |
|---|---|
| [applications/](applications/README.md) | 应用入口与业务交付 |
| [skills/](skills/README.md) | 原子能力及技能测试 |
| [knowledge/](knowledge/README.md) | 认知、方法论与案例 |
| [profiles/](profiles/README.md) | 企业配置提案与政策 |
| [runtime/](runtime/README.md) · [workflows/](workflows/README.md) | 路由、计划与业务流程 |
| [inputs/](inputs/README.md) · [outputs/](outputs/README.md) | 输入输出契约 |
| [registry/](registry/README.md) | 版本、状态、依赖与组合注册 |
| [hosts/](hosts/README.md) · [distribution/](distribution/README.md) | 宿主适配与分发 |
| [research/](research/README.md) · [evals/](evals/README.md) | 研究、证据、评估与回归 |
| [docs/](docs/README.md) · [templates/](templates/README.md) · [scripts/](scripts/README.md) | 规范、研发模板、校验工具 |
| [.github/](.github/ENGINEERING.md) · [context/](context/HANDOVER.md) | CI、治理与研发交接 |

## Status & Roadmap · 研发状态

截至 2026-11-15（已归并的开发里程碑，非正式版本）：

| 工作阶段 | 进展 |
|---|---|
| Foundation | 基础工程与参考实现已建设，仍为开发状态 |
| Business Validation | BB-001、BP-001 独立业务及宿主验证待执行 |
| Sales Assistant v0.2.0 | 11 项销售 Domain Draft、PX-01–05 产品设计与交接已准备；未正式集成 |
| SAI-001 | 53 个案例、134 个探索会话、402 个正式会话/宿主 cohort；合规实际完成 0/134、0/402 |
| ChatGPT Native Skill | v0.1.0 ZIP 已构建；NS-001 宿主验收 0/8，等待操作者验证 |
| Phase 4-K01 | 文档型基础规范、十域目录及模板候选；CI #1137 通过，独立验收待完成 |
| Phase 4-K02 | 销售全旅程知识地图；五套详细 SOP Excel 权威源确认，其他企业授权待核 |
| Phase 4-K03 | 初步审计与候选，真实来源及独立验收仍开放 |
| Phase 4-K04–K06 | Draft 工程候选；合成集成测试与真实知识/模型/变现门禁分开 |
| Phase 4 Integration & Acceptance | [集成验收矩阵](docs/phase4-integration-acceptance.md) · [真实知识试验](workflows/knowledge_value_chain/real-knowledge-pilot.md) |
| Release | 未获得正式发布授权 |

已记录的工程证据：[CI #1087](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43679033428)（上一轮双体系架构提交的静态及工程测试成功，限定受测版本）；[CI #1050](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43676070303)（180 项单元测试通过，限定受测版本）；[SAI 工程验证](evals/sales-integration-001/engineering-validation.md)。

下一步优先真实模型与宿主验证，根据证据最小集成，而非继续扩展基础设施。具体研发任务见 [Roadmap](docs/roadmap.md)、[Codex Handover](applications/sales-assistant/codex-handover.md) 与 [HANDOVER](context/HANDOVER.md)。

## Governance · 协作与安全

贯穿运行与研发的 [评估门禁](docs/evaluation-protocol.md)、[发布协议](docs/release-protocol.md)、[对客沟通质量](docs/human-communication-standard.md) 和 [知识版本引用](docs/worldview-reference-standard.md) 是现有治理规则，不代表已实现统一权限服务或自动审核器。宿主权限、人工确认、数据隔离及工具授权分别负责各自边界。

遵守 [AGENTS.md](AGENTS.md)、[开源借鉴规范](docs/open-source-policy.md)、[应用调用协议](docs/application-invocation-protocol.md) 与 [CHANGELOG](CHANGELOG.md)。GitHub 是工程资产的唯一可信源；真实客户资料、原始报告、敏感交易信息及凭据不得进入仓库。未经授权不公开仓库、不发布、不执行外部业务操作。许可证与公开分发须经独立审查。

README 表达项目定位、导航和逻辑架构；执行规则以 SKILL.md、正式规范、注册表及冻结清单为准。

---

ZHUL AI Skills · 从人的专业经验到可持续进化的企业智能能力。

### Knowledge Value Chain · Offline Draft Pilot
[运行与验证指南](workflows/knowledge_value_chain/README.md) — K04–K06 合成端到端工程候选。多格式文本/侧车受控输入、人工编辑证据、三渠道草稿、知识产品及模拟反馈；不代表实际平台接入或变现，真实知识与独立评审门禁仍开放。

### Online Knowledge Engineering · 在线知识工程

![Online Knowledge Engineering · 在线知识工程](docs/assets/architecture/online-knowledge-engineering.svg)

[在线知识工程架构](docs/online-knowledge-engineering.md) · [在线采集候选](workflows/knowledge_value_chain/online-intake.md)。Skill 按能力、Adapter 按来源、Application 按业务目标编排；K04.1 URL 来源契约与 K04.2 公开 HTTPS 读取候选，真实平台接入与独立验收未完成。

[Knowledge Engineering Skills · 六项知识工程 Draft](skills/domain/README.md) · [KE-001 独立评估计划](evals/knowledge-engineering-001/README.md)。Collector / Evaluator / Analyzer / Distiller / Reviewer / Publisher，候选独立注册，实际行为与应用编排待验证。

### ZHUL Knowledge Assistant · 烛龙知识助手（Draft）

![ZHUL Knowledge Assistant Architecture · 烛龙知识助手应用架构](docs/assets/architecture/knowledge-assistant-architecture.svg)

[应用入口](applications/knowledge-assistant/README.md) · [手工试用](applications/knowledge-assistant/manual-pilot.md) · [KA-001](evals/knowledge-assistant-001/README.md)。K04.4 手工应用编排和单步离线路由候选，未注册/安装/实际模型执行；K04.5 真实在线验证待执行。

### Online Knowledge Integration · 在线知识集成架构

![ZHUL Online Knowledge Integration · 在线知识集成架构](docs/assets/architecture/online-knowledge-integration.svg)

[K04.5 在线知识集成](workflows/knowledge_value_chain/online-integration.md) · URL 或合法提供文本的来源记录与正文摘要 → 知识助手单步计划 → 私有编辑知识候选；合成工程测试与真实网络/安全/内容评审分别验收，真实试验尚未执行、未验收。

### ZHUL Content Assistant · 烛龙内容助手（K05 Draft）

![Content Assistant Architecture · 烛龙内容助手应用架构](docs/assets/architecture/content-assistant-architecture.svg)

[内容助手](applications/content-assistant/README.md) · [手工创作指令](applications/content-assistant/mvp-instructions.md)；按知识版本与用途声明组织三渠道独立编辑稿，模型及真实公开内容未验收。

### Knowledge Products & Feedback · 知识产品与反馈（K06 Draft）

![Knowledge Products & Feedback · 知识产品与反馈集成架构](docs/assets/architecture/knowledge-products-feedback-integration.svg)

[分阶段运行指南](workflows/knowledge_value_chain/content-products-feedback.md) · [CF/KP 评估](evals/content-products-001/README.md)。可编辑清单、试验假设/阈值、待验证反馈与净收益计算；合成不代表真实变现。

[Phase 4 集成验收](docs/phase4-integration-acceptance.md) · [真实知识试验操作手册](workflows/knowledge_value_chain/real-knowledge-pilot.md) · [ADR-0017](docs/adr/0017-phase4-integration.md)。本地自有笔记/摘录可用专门入口进入同一桥接；不代表在线来源试验或正式发布已验收。

### Native Knowledge Tool Integration · 原生知识工具集成（Draft）
[集成架构图与运行契约](docs/native-tool-integration.md) · [Codex 试验指引](applications/knowledge-assistant/native-pilot-instructions.md)。仅知识采集 WeChat 候选，复用 AI 宿主原生执行；不建设 MCP Server，尚未通过真实宿主与网络验收。

### Host Capability Integration · 四平台宿主能力适配（Draft）
[宿主能力架构与契约](docs/host-capability-adapter.md) · [四平台试验指引](applications/knowledge-assistant/host-pilot-instructions.md)。ChatGPT Chat/Work、Codex、Claude Code、WorkBuddy 原生能力按实际授权选择；尚未实测，不建设 MCP Server。

### Open Capability Strategy · 开放能力复用
[开放复用策略与能力实现架构图](docs/open-capability-strategy.md) · [ADR-0019](docs/adr/0019-open-capability-strategy.md) · [WeChat 首个实践](workflows/knowledge_value_chain/wechat-implementation-selection.md)。开源、复用、契约优先；实现可替换、证据驱动进化；负责人认可方向，规范待评审，不代表自动切换或外部能力已验证。

[WeChat Adopt-first 工具级复用候选](workflows/knowledge_value_chain/wechat-adopt-first.md)（Draft）：固定实现选择、原始上游解析接口、现有安全传输与一致性门禁；未验证真实来源。不改变默认实现。

[多形态知识产品策略 · One Knowledge, Multiple Products](docs/knowledge-product-format-strategy.md)（Draft，内部原型验证；未改变 K06 工程契约）。

[烛龙知识产品设计规范 v1.0](docs/knowledge-product-design-standard.md) · [设计与验收模板](templates/knowledge-product-design-template.md)（Draft，统一产品品牌/内容/载体/验收；现有 K06 契约保持）。

[烛龙互联网原生视觉规范 v1.0](docs/internet-visual-design-standard.md)（Draft） · [宿主能力集成图](docs/assets/architecture/host-capability-integration.svg) · [原生知识工具集成图](docs/assets/architecture/native-knowledge-tool-integration.svg) · [开放能力实现图](docs/assets/architecture/open-capability-implementation.svg)。现有根 README 的 12 张图保持路径；首轮 15 张 SVG 样式迁移，非新增架构或功能。全仓目录扫描、实际渲染与独立评审待补。

[Phase 4 工程收敛候选及验收记录](docs/phase4-consolidation.md)：统一 main-target Draft，已核前置 CI 与冻结资产；正式评审、视觉验收和合并仍开放。
