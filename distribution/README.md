# Distribution Manager | 分发管理中心

[Codex 三助手包](../hosts/codex/assistants.md) 复用统一安装器的目录和收据。使用 `python3 distribution/build_codex_assistants.py --expected-commit <完整提交> --out <全新目录>` 从干净源码生成 4 个 ZIP、manifest.json 和 SHA256SUMS。版本与范围见[分发记录](../registry/codex-assistants.json)。

v0.1.0 Draft. [协议](../docs/distribution-protocol.md) · [统一打包](../hosts/README.md) · [测试](tests/README.md).
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 R["GitHub · 可信源码"]:::infra --> P["Universal Host Adapter<br/>Package / Verify"]:::app
 P --> G["显式确认 / Draft opt-in"]:::gate
 G --> M["Distribution Manager<br/>Install / Update / Rollback / Status"]:::workflow
 M --> C["Claude Code<br/>.claude/skills"]:::skill
 M --> D["Codex<br/>.agents/skills"]:::skill
 M --> B["Managed Backup<br/>历史包摘要"]:::infra
 P -.-> H["ChatGPT Project<br/>手工部署"]:::infra
 P -.-> T["WorkBuddy<br/>ZIP 手工上传"]:::infra
 classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
 classDef workflow fill:#F1ECFF,stroke:#6941C6,color:#17233E
 classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
 classDef infra fill:#F0F3FA,stroke:#64748B,color:#17233E
 classDef gate fill:#FFF3D9,stroke:#975711,color:#17233E
```
仅可信包、本地项目级目录、单操作者；实线为本地文件流程，虚线为手工部署。先确认真实项目路径，关闭宿主会话，勿将备份目录提交 Git。以下以 Codex 为例（/path/to/project 替换为现有目录）：
```sh
python3 hosts/universal.py export --host codex --app "客户背调" --out /tmp/zhul-codex --allow-draft
python3 hosts/universal.py verify --bundle /tmp/zhul-codex
python3 distribution/manager.py install --bundle /tmp/zhul-codex --project /path/to/project --confirm --allow-draft
python3 distribution/manager.py status --host codex --project /path/to/project
# 新可信包已导出后：
python3 distribution/manager.py update --bundle /tmp/zhul-codex-new --project /path/to/project --confirm --allow-draft
# 使用旧 status 返回的 bundle_id：
python3 distribution/manager.py rollback --host codex --project /path/to/project --bundle-id OLD_BUNDLE_ID --confirm --allow-draft
```
Claude Code 使用 claude-code 目标包和 host；ChatGPT 仍走手工 Project 部署；[WorkBuddy](../hosts/workbuddy/README.md) 走 ZIP 上传，manager 不负责其客户端安装或更新。已安装文件校验不等于宿主发现、模型执行成功。未签名、没有正式发布/自动更新/并发控制。禁止覆盖用户自建技能；未知或被修改的目录停止。异常中断时检查备份，不盲目重试。

显式项目和包根目录自身、以及项目内安装/归档路径与包内载荷，拒绝符号链接和 Windows Junction/重解析点；先检查组件再遍历，并核对解析后的包含关系。项目或包根以外的父目录别名可规范化（例如 macOS 的 `/tmp`），不扩大项目范围。Windows 回归在含空格的独立临时目录创建真实 Junction，检查安装、状态、更新和回滚阻断及外部合成文件不变；创建 Junction 受限时测试失败，须在获准的正常用户环境重跑。仅缺少 Windows 符号链接权限（错误 1314）的原有 symlink 测试可跳过；不替代 Junction 实测。仍限可信单操作者，不保证抵抗检查期间的恶意并发替换。

ChatGPT native instruction-only pilot: [native sales packer](../hosts/chatgpt/README.md) is a separate manual upload route for eligible accounts, not manager installation or plugin release. Existing project export remains unchanged.

## Unified library installer (separate Draft extension)
See [one-install capability library](../hosts/universal-installer.md) / [ADR-0022](../docs/adr/0022-unified-library-installation.md). Root install.py offers explicit user/project library deployment to Codex and Claude Code, and per-entry ZIP export for ChatGPT/WorkBuddy. This extends the library delivery scope only; the old single-application manager remains project-scoped and unchanged. No automatic host activation or verified release.

## 销售助手内部 Beta 更新候选

[install.py beta / 操作说明](../hosts/codex/sales-beta.md) 复用本地校验/收据，并增加固定仓库 ID、负责人 ID 与获批预发布包校验、用户级调度、锁与恢复日志；仅对同名销售助手，原 manager 客户背调协议不变。实际验证、限制及最终审批见 [Beta 交付](../applications/sales-assistant/beta-delivery.md)。
