# Codex Host Adapter v0.1.0 (draft)
Native project-scope skill package. From repository root:
```sh
python3 hosts/universal.py export --host codex --app "客户背调" --out /tmp/zhul-codex --allow-draft
python3 hosts/universal.py verify --bundle /tmp/zhul-codex
```
After reviewing the package, copy the whole .agents/skills/zhul-customer-due-diligence directory into chosen project's .agents/skills/ (new target only). Start a new session and explicitly request $zhul-customer-due-diligence or 烛龙客户背调; confirm Draft trial and input. No automatic installation, no plugin archive. Existing local workflow may be used from matching checkout with dependencies and confirmation; not bundled. Host discovery, behavior and tools not tested. [Cross-platform evaluation](../../docs/cross-platform-evaluation.md).

推荐使用 [Distribution Manager](../../distribution/README.md) 管理本地项目级安装及升级；手工复制仍可用但不受管理器管理。
