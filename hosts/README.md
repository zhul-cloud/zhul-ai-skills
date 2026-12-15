# Hosts | 平台适配中心
GitHub 为业务资产唯一可信源。[ChatGPT](chatgpt/README.md) · [Claude Code](claude-code/README.md) · [Codex](codex/README.md) · [WorkBuddy](workbuddy/README.md)。统一 [导出入口](universal.py)；均为 Draft 手工部署，未实际安装。
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 C["ChatGPT<br/>Project"]:::app
 L["Claude Code<br/>.claude/skills"]:::app
 D["Codex<br/>.agents/skills"]:::app
 T["WorkBuddy<br/>ZIP 手工上传"]:::app
 C --> H
 L --> H
 D --> H
 T --> H
 H["Universal Host Adapter<br/>资产收集 · 布局 · 摘要"]:::app
 A["Application Invocation / Host-assisted draft"]:::infra
 H --> A
 W["Workflow Engine<br/>可选本地人工交接"]:::workflow
 S["Domain Skills<br/>共享业务指令"]:::skill
 O["Input / Output Contracts · Profiles"]:::infra
 A -.-> W
 A --> S --> O
 classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
 classDef workflow fill:#F1ECFF,stroke:#6941C6,color:#17233E
 classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
 classDef infra fill:#F0F3FA,stroke:#64748B,color:#17233E
```
实线为导出或逻辑引用，虚线为需匹配 checkout、依赖及授权的本地人工交接，不表示自动执行。
## Unified export
```sh
python3 hosts/universal.py export --host chatgpt --app "客户背调" --out /tmp/zhul-chatgpt --allow-draft
python3 hosts/universal.py export --host claude-code --app "客户背调" --out /tmp/zhul-claude --allow-draft
python3 hosts/universal.py export --host codex --app "客户背调" --out /tmp/zhul-codex --allow-draft
python3 hosts/universal.py verify --bundle /tmp/zhul-codex
```
每个输出目录必须是新路径。手工审查并复制；不修改宿主配置、不覆盖已安装目录。摘要检查为本地完整性，不验证作者身份。无自动安装/升级、插件发布、宿主运行或真实业务验收。
[Host protocol](../docs/host-adapter-protocol.md) · [Cross-platform evaluation](../docs/cross-platform-evaluation.md) · [Tests](tests/README.md)。

## Managed native deployment
[Distribution Manager](../distribution/README.md) 支持 Claude Code/Codex 本地显式安装、更新、回滚及文件校验；不是自动更新或宿主验证。ChatGPT 与 WorkBuddy 仍手工部署；WorkBuddy 使用 [ZIP 打包工具](workbuddy/README.md)。

## Native knowledge capability routing (separate Draft)
[Four-platform host capability adapter](../docs/host-capability-adapter.md) · [cross-host pilot](../applications/knowledge-assistant/host-pilot-instructions.md). Complements existing distribution, not a new exporter or install claim. Actual permission, shell/Python, checkout/network or native browser observations are required. No MCP or automatic fallback after denial.

## Sales Assistant quickstart
[四平台统一快速开始](sales-quickstart.md)：冻结 v0.1.0 MVP 独立指令型入口；Codex/Claude Code 由 sales_quickstart.py 首次本地安装和校验，ChatGPT/WorkBuddy 复用现有 ZIP 生成器。非 manager 托管升级，实际宿主未验证。

## Unified library installer

统一入口明确调用即用，按需主动查阅公开资料。见[日常调用规则](../docs/adr/0024-daily-public-read.md)。
See [one-install capability library](universal-installer.md) / [ADR-0022](../docs/adr/0022-unified-library-installation.md). Root install.py offers explicit user/project library deployment to Codex and Claude Code, and per-entry ZIP export for ChatGPT/WorkBuddy. This extends the library delivery scope only; the old single-application manager remains project-scoped and unchanged. No automatic host activation or verified release.
