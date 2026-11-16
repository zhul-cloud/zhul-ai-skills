# Claude Code Host Adapter v0.1.0 (draft)
Native project-scope skill package. From repository root:
```sh
python3 hosts/universal.py export --host claude-code --app "客户背调" --out /tmp/zhul-claude --allow-draft
python3 hosts/universal.py verify --bundle /tmp/zhul-claude
```
After reviewing the package, copy the entire .claude/skills/zhul-customer-due-diligence directory into the chosen project's .claude/skills/ directory (new target only; do not overwrite existing). Start a new session and explicitly request /zhul-customer-due-diligence or 烛龙客户背调; confirm Draft trial and input. No automatic installation. Use available authorized tools; optionally run existing local workflow from matching repository checkout with dependencies and confirmation. Package includes instructions/references, no executable code. Host discovery, prompt behavior and actual tool execution remain untested. [Cross-platform evaluation](../../docs/cross-platform-evaluation.md).

推荐使用 [Distribution Manager](../../distribution/README.md) 管理本地项目级安装及升级；手工复制仍可用但不受管理器管理。

## Sales Assistant v0.1.0 Draft
[首页快速开始](../../README.md#quickstart) · [四平台安装说明](../sales-quickstart.md)。使用 hosts/sales_quickstart.py 安装 .claude/skills/zhul-sales-assistant；真实宿主未验证。
