# ZHUL AI Skills · 烛龙

**An Open, Modular and Evolvable Enterprise Intelligence Operating System.**

一个开放、模块化、可持续进化的企业智能能力操作系统。

**Build once. Reuse everywhere. Evolve continuously.**  
一次研发，多场景复用，持续进化。

[快速开始](#quickstart) · [总体架构](#architecture) · [知识工程](#knowledge-engineering) · [能力地图](#capabilities) · [平台分发](#distribution) · [研发与验证](#engineering) · [路线图](docs/roadmap.md)

> 当前处于研发与业务验证阶段。仓库现已公开；Draft 资产仅供明确授权试验。安装包构建与 CI 通过不代表实际宿主或业务效果已验证。

## Overview · 项目介绍

企业不缺少 AI 模型，缺少的是可以持续积累、复用和验证的专业智能能力。ZHUL 将思维方法、专业知识与业务经验沉淀为标准 Skill，再按业务目标组合成应用，并适配不同 AI 宿主。

- **Vision · 愿景**：让每一家企业都能够构建、复用、编排、运行和持续进化自己的智能能力。
- **Mission · 使命**：将优秀的人类思维方法、专业知识与业务实践，转化为标准化、模块化、可复用、可验证、可持续进化的智能能力。

**Skill 是可版本化的能力单元**（SKILL.md + 必要参考资源与验收）；Application 面向完整业务目标，可复用多个 Skill 和契约；Knowledge 是参考资产而非自动运行指令。简单任务无需强制编排。

ZHUL 管理的是智能能力工程资产，而不是客户、订单、库存或财务主数据。ERP、CRM、OA 保持独立；Fouwell 是首个企业实践场景，不是通用运行依赖。

[愿景与项目边界](docs/project-vision.md) · [应用中心](applications/README.md)

## Quickstart

### 烛龙三助手 · Codex v0.1.0

从 [GitHub Releases](https://github.com/zhul-cloud/zhul-ai-skills/releases) 选择 v0.1.0 的 **zhul-codex-assistants-v0.1.0.zip**，也可以只下载一个助手。解压后，把需要的 `zhul-*-assistant` 文件夹完整复制到用户主目录的 `.agents/skills/` 下，新开 Codex 会话。若已有同名目录，请先备份并查看[安装、升级与回退指南](hosts/codex/assistants.md)。

| 助手 | 复制到新会话试用 |
|---|---|
| 销售 | `$zhul-sales-assistant 模拟询盘：客户问 AX-7 是否现货，库存未确认。请写一句英文回复。` |
| 知识 | `$zhul-knowledge-assistant 请总结这条自拟规则并保留例外：通常当天答复，周末顺延到周一。` |
| 内容 | `$zhul-content-assistant 请用我自拟并授权改写的规则写一条团队通知：通常当天答复，周末顺延到周一。` |

也可以在源码目录运行 `python3 install.py install --host codex --assistants --confirm`，Windows 用 `py -3` 代替 `python3`。三个助手均按需调用，无需 Draft 参数。销售仅限模拟场景，知识和内容限获准提供的非敏感材料。安装包不含自动更新器，不授权对外发送、写入知识库或自动发布。

### 整库安装

当前库包括 40 个注册原子 Skills（12 Core / 19 Domain / 9 Meta）与 4 个应用入口：客户背调、销售助手、知识助手、内容助手。Codex 三助手可直接安装，其他入口仍为 Draft；三个手工应用候选未注册为正式应用，原销售助手冻结 v0.1.0，另有独立 Practice Draft 入口（共 45 个分发入口，非 45 个注册 Skill）。统一安装不等于自动激活或同时加载全部能力，不代表实际宿主或行为验收已通过。

### 1. 选择系统与准备环境

需要 Git、Python 3.12 或 3.13（当前 CI 覆盖版本），以及已安装/登录的目标 AI 宿主。Beta 在线检查需要已登录的 GitHub CLI。普通用户权限即可；先审查可信源码，不需要 sudo 或管理员终端。

| 系统 | 终端 | Python 命令 | 安装路径（Codex / Claude Code） |
|---|---|---|---|
| macOS（Apple Silicon / Intel） | Terminal | `python3` | `~/.agents/skills` / `~/.claude/skills` |
| Windows 10/11 | PowerShell | `py -3` | `$HOME/.agents/skills` / `$HOME/.claude/skills` |
| Linux | Bash | `python3` | `~/.agents/skills` / `~/.claude/skills` |

路径表示安装器使用的当前 Python 用户主目录；实际宿主必须运行在同一用户、同一文件系统中。WSL 使用下方 Linux 命令，不能假设 Windows 宿主会发现 WSL 内安装的技能。实际宿主平台可用性及发现须分别确认；Linux/macOS/Windows 的安装命令不等于四个平台客户端均支持这些系统。

### 第一阶段销售助手：统一调用名 `zhul-sales-assistant`

第一阶段不开发独立 UI；业务员使用 Codex 安装 ZHUL AI Skills 后，统一调用 **`$zhul-sales-assistant`**。PR #58 已将 vNext 三能力封装到此固定名称，**不新增 `*-vnext-draft` 等对外名称**。旧冻结源文件及可恢复安装备份继续保留。销售助手仅限模拟场景，不接收真实客户资料。

Beta 候选已新增 `install.py beta`：首次明确启用后，由本地计划任务检查固定仓库中经负责人审批的 Pre-release，校验 Manifest/包摘要后备份并切换；下一新会话生效，不远程执行脚本。macOS 定时进程已做暂停路径实测，项目级原生发现已验，临时目录已手动验证公开源升级和回滚，Windows 原生调度、跨 Beta 版本升级及用户级新对话仍待验。**Beta.1 已预发布，仍为 Draft。原更新器只接受私有仓库，公开仓库兼容修复尚未随包分发。** [一次安装与更新控制](hosts/codex/sales-beta.md) · [验证及发行门禁](applications/sales-assistant/beta-delivery.md)。

![Sales Beta local updater · Draft](docs/assets/architecture/sales-beta-update.svg)

[可编辑图源](docs/assets/architecture/sales-beta-update.mmd)；图为 Beta 分发机制，不重画三能力架构。

### 2. 一次安装整个能力库

#### macOS · Terminal

```bash
git --version
python3 --version
git clone https://github.com/zhul-cloud/zhul-ai-skills.git
cd zhul-ai-skills
python3 install.py install --host codex --all --scope user --allow-draft --confirm
python3 install.py verify --host codex --all --scope user
```

#### Windows · PowerShell

```powershell
git --version
py -3 --version
git clone https://github.com/zhul-cloud/zhul-ai-skills.git
Set-Location zhul-ai-skills
py -3 install.py install --host codex --all --scope user --allow-draft --confirm
py -3 install.py verify --host codex --all --scope user
```

若无 Python launcher 但已安装合适版本，可在 PowerShell 将 `py -3` 替换为 `python`（先核对版本）。不要在命令失败后继续下一步；若缺 Git/Python，从官方来源安装后重开终端。

#### Linux / WSL · Bash

```bash
git --version
python3 --version
git clone https://github.com/zhul-cloud/zhul-ai-skills.git
cd zhul-ai-skills
python3 install.py install --host codex --all --scope user --allow-draft --confirm
python3 install.py verify --host codex --all --scope user
```

上方三个系统各选一组即可；已有 checkout 不重复 clone，先保留本地改动并审核 main 最新版本。确认 Python 版本后再执行安装。

#### 其他 AI 平台

| 平台 | 全量交付方式 | 调用 |
|---|---|---|
| [Codex](hosts/codex/README.md) | 用户级 / 项目级本地安装（上方命令） | `$zhul-sales-assistant` |
| [Claude Code](hosts/claude-code/README.md) | 将上方两条 install/verify 命令的 `--host codex` 改为 `--host claude-code` | `/zhul-sales-assistant` |
| [ChatGPT](hosts/chatgpt/README.md) | 一次导出全部独立 ZIP，按账号能力逐个导入 | 明确启动烛龙销售助手 |
| [WorkBuddy](hosts/workbuddy/README.md) | 一次导出全部独立 ZIP，客户端导入候选 | 明确启动烛龙销售助手 |

ChatGPT / WorkBuddy：从源码根目录执行相应命令（输出目录必须不存在）。

macOS / Linux：

```bash
python3 install.py export --host chatgpt --all --out zhul-chatgpt --allow-draft --confirm
python3 install.py export --host workbuddy --all --out zhul-workbuddy --allow-draft --confirm
```

Windows：

```powershell
py -3 install.py export --host chatgpt --all --out zhul-chatgpt --allow-draft --confirm
py -3 install.py export --host workbuddy --all --out zhul-workbuddy --allow-draft --confirm
```

仅选择需要的平台。每个入口一个 ZIP 与 SHA256 清单；不保证批量导入，实际客户端/账号可用性待验。ChatGPT 符合条件的工作区由 Skills 上传，无入口用手工/Project；WorkBuddy 通过支持技能上传的客户端导入。不自动上传或发布。

安装中断可直接重跑相同 install 命令：已经完整校验的入口不重写，未完成入口在发现目录之外暂存并校验后发布。旧版遗留的同名残缺目录可用 `--replace-existing` 归档替换；如存在损坏的托管 receipt 或本地修改，确认需要恢复仓库版本后再加 `--repair-existing`（保留旧内容）。详见 [中断恢复](hosts/universal-installer.md#interrupted-installation)。若已存在同名 Skill（含符号链接），默认停止并显示冲突路径。为统一试验版本，关闭宿主后可明确在 install 命令末尾添加 `--replace-existing`（先归档旧入口，再安装烛龙版本；不修改链接目标），随后正常 verify 全量。若希望保留原入口，使用 `--skip-conflicts` 安装及校验其他项，partial 不代表全量成功。参见 [冲突处理](hosts/universal-installer.md#existing-skill-conflicts)。退出旧宿主会话，在独立业务试验目录重新打开宿主，确认实际 Skill 来源。选择安装用重复 `--select NAME` 替代 `--all`，项目级使用 `--scope project --project "现有项目目录"`。详见 [分系统安装及故障处理](hosts/universal-installer.md)。

### 3. 直接调用

Codex 新会话中，例如：

```text
$zhul-sales-assistant
虚构场景：客户询价 AX-7，采购尚未确认价格和库存。
请分析客户需求，给出沟通建议及自然英文回复。
仅使用提供的信息，不联网、不发送、不写业务系统。
```

**销售助手联网实践试验（独立候选）**：安装全库后，在新会话明确调用：

```text
$zhul-sales-assistant-practice
我同意 v0.1.0-practice.2 Draft 试验，使用 Practice Mode。
本任务授权公开搜索和阅读西门子制造商公开产品资料，仅用公开型号作为搜索词。
查询 6ES7214-1AG40-0XB0 官方规格并引用实际来源，给出英文沟通建议。
不读取私有数据、不写文件、不发送消息。
```

仅真实宿主读工具可用且已授权时研究；缺工具、拒绝或访问受限时停止，不使用 Shell 绕过。Codex 的 `$zhul-sales-assistant` 仅用于离线模拟。见 [权限模型](docs/capability-permission-model.md) 和 [实践验收](applications/sales-assistant/practice-validation.md)。

其他入口示例：`$first-principles`、`$socratic-questioning`、`$root-cause-analysis`。明确同意 Draft 后才进行对应工作。确认实际加载所需参考；缺少仓库级规范、知识资产或工具时如实降级，不假定自动编排。工程校验/真实宿主发现/正式行为验收分别记录。

### 4. 管理整个能力库

macOS / Linux：

```bash
python3 install.py list --host codex
python3 install.py update --host codex --all --allow-draft --confirm
python3 install.py verify --host codex --all
python3 install.py uninstall --host codex --all --allow-draft --confirm
```

Windows PowerShell：

```powershell
py -3 install.py list --host codex
py -3 install.py update --host codex --all --allow-draft --confirm
py -3 install.py verify --host codex --all
py -3 install.py uninstall --host codex --all --allow-draft --confirm
```

上述是各项独立操作示例，不要连续执行卸载。升级前先取得并审核可信源码版本；只处理完整性可核的托管入口。卸载归档而不永久删除，备份在技能发现目录之外。不是自动升级；已移除的注册项及历史备份由操作者另行核对。选择安装与归档恢复见 [安装管理](hosts/universal-installer.md)。

### 5. 开发者检查（可选）

按模块说明安装经审阅依赖后执行：

```bash
python3 scripts/run_checks.py
```

Windows 使用 `py -3 scripts/run_checks.py`。完整检查见 [CI 与治理](.github/ENGINEERING.md)。

## Architecture

### Target Architecture · 长期目标蓝图

![ZHUL 目标架构](docs/assets/architecture/target-architecture.svg)

在保留现有智能能力运行与研发进化体系的基础上，规划企业知识库、企业系统集成和跨部门智能应用。浅色实框为现有资产或约束（仍待独立验收），琥珀虚框为规划能力；不代表已实现、已排期或获准接通生产系统。

| 阶段 | 交付目标 |
|---|---|
| Phase 1–3（现有研发阶段） | 基础工程、业务验证与销售助手集成；保留既有独立验收门禁 |
| Phase 4（Draft 工程已集成） | 企业知识体系与知识价值链；真实来源、独立行为及商业验收仍开放 |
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
    D["Domain · 领域技能<br/>销售 / 知识工程 / 独立站 / 未来其他领域"]:::skill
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

### 3. Capability Permissions · 能力权限与运行模式

![烛龙能力权限模型](docs/assets/architecture/capability-permission-model.svg)

[权限协议 v1.0](docs/capability-permission-model.md) · [ADR-0023](docs/adr/0023-capability-permission-model.md)。生命周期与模式、操作授权独立；首个独立销售 Practice Draft 支持授权公开读。离线参考决策函数与手工宿主指令不是强制权限控制器，真实联网及行为验收待执行。

## Capabilities

### Business Applications · 业务应用

| 应用 | 业务目标 | 当前状态 |
|---|---|---|
| [烛龙客户背调](applications/customer-due-diligence/README.md) | 客户真实性、背景与跟进价值调查 | v0.1.0 Draft；已注册，本地人工工作流 |
| [烛龙销售助手](applications/sales-assistant/README.md) | 客户解读、英文沟通、销售协作 | Codex v0.1.0 · 模拟询盘 |
| [销售助手 v0.2.0](applications/sales-assistant/integration-plan.md) | 主动销售、专项协作、个性化、陪练 | 候选设计与评估准备；正式集成未通过门禁 |
| [烛龙知识助手](applications/knowledge-assistant/README.md) | 学习、知识价值判断、比较、蒸馏和登记提案 | Codex v0.1.0 · 材料分析 |
| [烛龙内容助手](applications/content-assistant/README.md) | 基于获准知识的内容创作与产品交接 | Codex v0.1.0 · 辅助起草 |

[知识助手](applications/knowledge-assistant/README.md) 与 [内容助手](applications/content-assistant/README.md) 已有手工/离线 Draft，其他业务应用按价值规划，见 [应用目录](applications/README.md)。独立 Skill 与已注册应用不是同一概念。

### Sales Assistant · 企业知识与 SOP 集成（Draft）

![Sales enterprise knowledge integration](docs/assets/architecture/sales-enterprise-knowledge-integration.svg)

[集成规范与手工候选](applications/sales-assistant/enterprise-knowledge-integration.md)：复用通用技能，按授权提供企业配置、SOP、行动指南及客户事实；未接入真实 SOP、ERP 或持久化记忆，未完成行为验收。

[统一编排独立候选（Draft）](applications/sales-assistant/unified-orchestration-pilot.md)：复用既有集成视图；合成计划与回执结构预检，无实际模型执行或宿主权限实现。

[执行与交互手工候选（Draft）](applications/sales-assistant/execution-packet-pilot.md)：15项资源固定清单、按需字节校验及合成提示包；未接实际模型、分类器或ERP，仍采用上方集成视图。

### Sales Assistant · 客户记忆与 ERP 交接（Draft）

![Sales customer context handoff](docs/assets/architecture/sales-customer-context-handoff.svg)

[客户记忆与 ERP 交接契约](applications/sales-assistant/customer-context-handoff.md)：宿主保留业务数据、权限和持久化；烛龙提供有界上下文分析及草稿。仅合成离线参考，未实现真实宿主或生产。

### Skill Library · 技能库

截至 2026-12-22，注册表包含 **40 个 Draft Skills**，不表示已通过行为验收。

| 层级 | 数量 | 代表能力与入口 |
|---|---:|---|
| [Core](skills/core/README.md) | 12 | 第一性原理、苏格拉底式提问、批判性思维、系统思维、战略思维等 |
| [Domain](skills/domain/README.md) | 19 | 11 项销售领域技能 + 6 项知识工程技能 + 2 项独立站技能（均为 Draft） |
| [Meta](skills/meta/README.md) | 9 | 开源研究、分析、评估、蒸馏、技能创建、测试、评审、发布和进化 |
| [Enterprise](skills/enterprise/README.md) | 0 | 企业专属能力扩展位置；配置另行管理 |

[技能完整清单](skills/README.md) · [注册表](registry/skills.json) · [思维技能包](docs/thinking-skills-pack.md) · [方法论技能包](docs/mao-methodology-pack.md)

### Knowledge · 知识资产

| 资产 | 定位 |
|---|---|
| [Worldview](knowledge/worldview/README.md) | 通用认知与决策设计参考 |
| [Sales Knowledge Base](knowledge/sales/README.md) | 销售思想、方法论、分析模型、行动指南和合成案例 |
| [Enterprise Profiles](profiles/README.md) | 企业身份、政策与参数，审批和版本独立 |

知识默认不自动注入运行时。Fouwell 配置仍有待审批提案，不能据此承诺价格、评分或其他业务条件。

## Knowledge Engineering

**烛龙知识库工程化 · Phase 4 K01–K06 Draft**

从个人、企业及获准外部知识源出发，经过采集、价值评估、资产对照、蒸馏、评审及登记提案，形成可版本化的知识参考资产；按需供给 Skills 和业务应用，也可经单独授权进入原创内容与知识产品流程。GitHub 保存工程资产，不替代个人 Wiki 或企业原始知识库；ERP、CRM、OA 独立管理业务主数据。

[知识资产目录](knowledge/catalog.md) · [知识规范](docs/knowledge-standard.md) · [知识价值链工程入口](workflows/knowledge_value_chain/README.md) · [集成验收](docs/phase4-consolidation.md)

### 1. Knowledge Collaboration · 知识协作架构

![Knowledge Collaboration Architecture · 知识协作架构](docs/assets/architecture/knowledge-collaboration-architecture.svg)

[知识协作架构](docs/knowledge-collaboration-architecture.md) · [K03 盘点计划](knowledge/phase4-k03-plan.md) · [K03 审计](knowledge/phase4-k03-review.md)。个人、企业及外部知识经受控工程形成版本化资产，Skill 显式引用；来源覆盖、权利与独立审查仍开放。

### 2. Knowledge Value Chain · 知识价值链

![Knowledge Value Chain · 知识价值链](docs/assets/architecture/knowledge-value-chain.svg)

[知识价值链](docs/knowledge-value-chain.md) · [离线工程与合成试验](workflows/knowledge_value_chain/README.md)。多格式受控输入、人工编辑证据、渠道草稿、产品与反馈；合成试验不代表真实变现。

### 3. Online Knowledge Engineering · 在线知识工程

![Online Knowledge Engineering · 在线知识工程](docs/assets/architecture/online-knowledge-engineering.svg)

[在线知识工程](docs/online-knowledge-engineering.md) · [采集契约](workflows/knowledge_value_chain/online-intake.md)。Skill 按能力、Adapter 按来源、Application 按业务目标编排。六项知识工程 Draft：Collector / Evaluator / Analyzer / Distiller / Reviewer / Publisher；[KE-001](evals/knowledge-engineering-001/README.md) 独立行为评估仍待执行。

### 4. ZHUL Knowledge Assistant · 烛龙知识助手

![ZHUL Knowledge Assistant Architecture · 知识助手应用架构](docs/assets/architecture/knowledge-assistant-architecture.svg)

[应用说明](applications/knowledge-assistant/README.md) · [手工试用](applications/knowledge-assistant/manual-pilot.md) · [KA-001](evals/knowledge-assistant-001/README.md)。手工应用及离线单步计划候选；不等于自动模型调用、安装或登记。

### 5. Online Knowledge Integration · 在线知识集成

![ZHUL Online Knowledge Integration · 在线知识集成架构](docs/assets/architecture/online-knowledge-integration.svg)

[桥接契约](workflows/knowledge_value_chain/online-integration.md) · [真实知识试验](workflows/knowledge_value_chain/real-knowledge-pilot.md)。获准 URL 记录或实际提供文本的独立来源契约、正文摘要校验、单步计划与可选私有编辑候选；真实网络/内容安全验收仍开放。

### 6. Native Knowledge Tool Integration · 原生知识工具集成

![Native Knowledge Tool Integration · 原生知识工具集成](docs/assets/architecture/native-knowledge-tool-integration.svg)

[原生工具契约](docs/native-tool-integration.md) · [Codex 试验指引](applications/knowledge-assistant/native-pilot-instructions.md)。固定工具入口与允许范围；不新增 MCP 或独立运行时。微信 RKP-001 真实尝试遇到访问验证，未获得正文，目前暂停；不重试绕过。

### 7. Host Capability Integration · 多宿主能力适配

![Host Capability Integration · 宿主能力适配](docs/assets/architecture/host-capability-integration.svg)

[宿主架构与契约](docs/host-capability-adapter.md) · [跨宿主试验](applications/knowledge-assistant/host-pilot-instructions.md)。四平台 ChatGPT、Codex、Claude Code、WorkBuddy；分别识别 Chat/Work、Codex local/cloud 等模式，按实际授权选择原生浏览或脚本、失败停止。当前为 Draft，不能根据宿主名称推定能力或网络权限；正式跨宿主验收未完成。

### 8. Open Capability Strategy · 开放能力复用

![Open Capability Implementation · 开放能力实现](docs/assets/architecture/open-capability-implementation.svg)

[开放能力复用策略](docs/open-capability-strategy.md) · [ADR-0019](docs/adr/0019-open-capability-strategy.md) · [WeChat 工具复用候选](workflows/knowledge_value_chain/wechat-adopt-first.md)。先评估不做/内部复用，再评估 Adopt、Adapt、Distill、Build；固定版本、契约优先、可替换实现、证据驱动。无自动切换或已验证真实来源的宣称。

### 9. Content Factory · 烛龙内容助手

![Content Assistant Architecture · 内容助手应用架构](docs/assets/architecture/content-assistant-architecture.svg)

[内容助手](applications/content-assistant/README.md) · [手工协作指令](applications/content-assistant/mvp-instructions.md)。按批准知识与用途组织人工编辑的文章、图文和口播稿，不自动发布；真实模型与原创质量待独立验证。

### 10. Knowledge Products & Feedback · 知识产品与反馈

![Knowledge Products & Feedback · 知识产品与反馈集成架构](docs/assets/architecture/knowledge-products-feedback-integration.svg)

[分阶段运行契约](workflows/knowledge_value_chain/content-products-feedback.md) · [CF/KP 评估](evals/content-products-001/README.md) · [多形态知识产品策略](docs/knowledge-product-format-strategy.md) · [知识产品设计规范](docs/knowledge-product-design-standard.md) · [互联网原生视觉规范](docs/internet-visual-design-standard.md)。One Knowledge, Multiple Products；按实际用户任务选择载体，不把清单和模拟反馈当作真实商业验证。

上述十张知识工程视图为已入库的逻辑架构与 Draft 工程候选，不是全部自动运行的生产调用链。正式行为计数与门禁统一见[当前交接](context/HANDOVER.md#当前状态)，评估条件见[验收矩阵](docs/phase4-integration-acceptance.md)。

## Distribution

一次研发，通过宿主适配交付；不假定各平台拥有相同的能力。

![Distribution Architecture · 多平台适配与分发](docs/assets/architecture/distribution-architecture.svg)

<details>
<summary>Mermaid source · 逻辑图源码</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
    R["GitHub · 可信工程源码"]:::infra
    P["Universal Installer · 全库收集 / 分发校验"]:::app
    R --> P
    P --> C["ChatGPT · Project 资源包"]:::infra
    P --> N["ChatGPT · 独立 Skill ZIP 套件"]:::infra
    P --> D["Codex · 用户级 / 项目级 Skills"]:::infra
    P --> L["Claude Code · 用户级 / 项目级 Skills"]:::infra
    P --> W["WorkBuddy · 独立 Skill ZIP 套件"]:::infra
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

实线表示仓库现有导出或打包路径（不同应用支持范围不同）；虚线表示需实际宿主确认。统一安装器候选支持 Codex / Claude Code 用户级及显式项目级全库文件安装；ChatGPT / WorkBuddy 为逐入口 ZIP 导出，实际导入仍待验收。旧客户背调项目管理器契约不变。

| 平台 | 分发入口 | 当前边界 |
|---|---|---|
| [ChatGPT](hosts/chatgpt/README.md) | 全库独立 ZIP 导出；Project 手工试用 | 原生安装与发现待验收；账户须具备 Skills 权限 |
| [Codex](hosts/codex/README.md) | 统一安装器（用户/项目级） | 全库文件安装候选；宿主发现与执行待验收 |
| [Claude Code](hosts/claude-code/README.md) | 统一安装器（用户/项目级） | 全库文件安装候选；宿主发现与执行待验收 |
| [WorkBuddy](hosts/workbuddy/README.md) | 全库独立 ZIP 导出 | 手工上传，实际宿主待验收 |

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

[全局验收开关](zhul.config.json) 的 `acceptance.enabled` 设为 `false` 暂停强制业务及模型验收，改为 `true` 恢复。运行 `python3 evals/engine.py status` 查看当前状态。工程 CI 和发布审批始终保留。[适用范围](docs/rd-collaboration-standard.md#acceptance-switch)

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

当前 base/main、各线真实行为计数、已验范围、门禁与本轮下一步统一维护于[交接快照](context/HANDOVER.md#当前状态)；研发方向与验收条件分别见 [Roadmap](docs/roadmap.md) 和[验收矩阵](docs/phase4-integration-acceptance.md)。

已记录的工程证据：[CI #1087](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43679033428)（上一轮双体系架构提交的静态及工程测试成功，限定受测版本）；[CI #1050](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43676070303)（180 项单元测试通过，限定受测版本）；[SAI 工程验证](evals/sales-integration-001/engineering-validation.md)。

Phase 4 早期工程合并证据：[PR #16](https://github.com/zhul-cloud/zhul-ai-skills/pull/16)，PR head `7e99f1b` 的 [CI #1324](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43703185823) 成功，合并 commit `f096943`。这是已合并离线 Draft 的工程证据，真实门禁未通过。本轮五项修复与跨平台 CI 的结果另见 [当前交接](context/HANDOVER.md#windows-integrity-review)。

执行范围以[当前交接](context/HANDOVER.md#当前状态)及明确授权为准；长期研发入口见 [Roadmap](docs/roadmap.md)、[Codex Handover](applications/sales-assistant/codex-handover.md) 与 [HANDOVER](context/HANDOVER.md)。

## Governance · 协作与安全

贯穿运行与研发的 [评估门禁](docs/evaluation-protocol.md)、[发布协议](docs/release-protocol.md)、[对客沟通质量](docs/human-communication-standard.md) 和 [知识版本引用](docs/worldview-reference-standard.md) 是现有治理规则，不代表已实现统一权限服务或自动审核器。宿主权限、人工确认、数据隔离及工具授权分别负责各自边界。

遵守 [AGENTS.md](AGENTS.md)、[开源借鉴规范](docs/open-source-policy.md)、[应用调用协议](docs/application-invocation-protocol.md) 与 [CHANGELOG](CHANGELOG.md)。GitHub 是工程资产的唯一可信源；真实客户资料、原始报告、敏感交易信息及凭据不得进入仓库。未经授权不公开仓库、不发布、不执行外部业务操作。许可证与公开分发须经独立审查。

每次重大架构更新必须在同一变更中同步根 README 的架构图、职责与状态说明及权威文档链接，并按文档规范检查。README 表达项目定位、导航和逻辑架构；执行规则以 SKILL.md、正式规范、注册表及冻结清单为准。
---

ZHUL AI Skills · 从人的专业经验到可持续进化的企业智能能力。
