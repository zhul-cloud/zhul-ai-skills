# Distribution Manager | 分发管理中心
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

ChatGPT native instruction-only pilot: [native sales packer](../hosts/chatgpt/README.md) is a separate manual upload route for eligible accounts, not manager installation or plugin release. Existing project export remains unchanged.
