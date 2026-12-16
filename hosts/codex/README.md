# Codex Host Adapter v0.1.0 (draft)

[Codex 三助手 v0.1.0](assistants.md) 支持销售、知识与内容助手单独或组合安装。

[Practice v0.2 Draft](practice-v0.2-draft-package.md) uses forward slashes in ZIP entries and manifest paths on all platforms.

Native project-scope skill package. From repository root:
```sh
python3 hosts/universal.py export --host codex --app "客户背调" --out /tmp/zhul-codex --allow-draft
python3 hosts/universal.py verify --bundle /tmp/zhul-codex
```
After reviewing the package, copy the whole .agents/skills/zhul-customer-due-diligence directory into chosen project's .agents/skills/ (new target only). Start a new session and explicitly request $zhul-customer-due-diligence or 烛龙客户背调; confirm Draft trial and input. No automatic installation, no plugin archive. Existing local workflow may be used from matching checkout with dependencies and confirmation; not bundled. Host discovery, behavior and tools not tested. [Cross-platform evaluation](../../docs/cross-platform-evaluation.md).

推荐使用 [Distribution Manager](../../distribution/README.md) 管理本地项目级安装及升级；手工复制仍可用但不受管理器管理。

[直接安装销售助手](../../README.md#quickstart) 仅用于模拟试用，不开通定时更新。

## Sales Assistant v0.1.0 Draft（历史基线）
[首页快速开始](../../README.md#quickstart) · [四平台安装说明](../sales-quickstart.md)。使用 hosts/sales_quickstart.py 安装独立项目级 .agents/skills/zhul-sales-assistant，实际 discovery 尚待操作者验证。

## OS-specific installation
[macOS / Windows / Linux 快速开始](../../README.md#quickstart) · [分系统与路径说明](../universal-installer.md)。macOS/Linux 使用 python3，Windows PowerShell 使用 py -3（或已核实版本的 python）；实际客户端与账号可用性需单独确认。WSL 与 Windows 原生环境不共用技能发现路径。

## Sales Practice Draft
通过根安装器安装 `zhul-sales-assistant-practice` 后启动新会话，明确选择 `$zhul-sales-assistant-practice`、同意 Draft、选择 Practice 并授权本任务公开读。仅使用实际获准搜索/浏览，不更改宿主配置；若没有工具或被拒绝，停止并说明。原 `$zhul-sales-assistant` 离线基线不变。[执行指令](../../applications/sales-assistant/practice-instructions.md) · [验收](../../applications/sales-assistant/practice-validation.md)。不代表实际 Codex 已验收。
