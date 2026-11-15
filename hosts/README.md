# Hosts | 平台适配中心
GitHub 为业务资产唯一可信源。[ChatGPT](chatgpt/README.md) · [Claude Code](claude-code/README.md) · [Codex](codex/README.md) · [WorkBuddy](workbuddy/README.md)。统一 [导出入口](universal.py)；均为 Draft 手工部署，未实际安装。
```mermaid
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
 classDef app fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
 classDef workflow fill:#ede9fe,stroke:#9333ea,color:#581c87
 classDef skill fill:#ccfbf1,stroke:#0d9488,color:#134e4a
 classDef infra fill:#f1f5f9,stroke:#94a3b8,color:#334155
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
