# ChatGPT Host Adapter v0.1.0 (draft)
Manual Project deployment package, not an installed plugin. [Protocol](../../docs/host-adapter-protocol.md).
From repository root:
```sh
python3 hosts/chatgpt/export.py --app "客户背调" --out /tmp/zhul-chatgpt-pilot --allow-draft
```
Create a private ChatGPT Project named 烛龙客户背调. Copy project-instructions.txt into Project settings instructions; upload reference files listed in manifest.json (not real customer records). Submit a synthetic inquiry, explicitly select Draft trial and confirm extracted input. Check available tools and data settings. For future plugin, provide same approved assets to Plugin Creator where available; this export is not a plugin installation archive. No account configuration is performed by exporter.
[Instructions](project-instructions.txt) · [Pilot cases](pilot-cases.md) · [Tests](tests/README.md).

统一入口：`python3 hosts/universal.py export --host chatgpt --app "客户背调" --out /tmp/zhul-chatgpt --allow-draft`。旧 export.py 兼容入口复用统一资产收集，保留旧 manifest 协议；新 verify 只接受 universal-host-v1.0 包。[平台适配中心](../README.md)。

## Native Skills distribution pilot v0.1.0
2026-11-15 official sources: [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [Build skills](https://developers.openai.com/plugins/build/skills), [Plugin packaging](https://developers.openai.com/plugins/build/plugins). Eligible Business/Enterprise/Healthcare/Edu workspaces; check actual UI and permissions. Plus not listed. Native skills are distinct from Project exports and plugin submission; no MCP required for instruction-only workflows.
```sh
python3 hosts/chatgpt/native_sales.py pack --out /tmp/zhul-sales-assistant.zip --allow-draft
python3 hosts/chatgpt/native_sales.py verify --bundle /tmp/zhul-sales-assistant.zip
python3 -m unittest discover -s hosts/chatgpt/tests -v
```
Wrapper contains one SKILL.md plus three exact frozen execution references; checks all six MVP pins before packing. No v0.2 candidate, company profile, customer records, scripts, secrets or automatic install. Verify against trusted checkout, review before upload. Eligible account: Plugins > Skills > Create > Upload from your computer; inspect scan and install if offered, then explicitly select assistant and opt in to Draft in a fresh ordinary chat. ZIP layout, reference access, account-wide discovery and observed host behavior still require actual testing. If screen unavailable, use manual three-file instructions or Project; no account workaround. This is not a plugin submission or approved release. Test explicit activation, absent consent, unrelated task, reference failure, direct translation, customer switch, no external action; distinguish observed traces from model claims. v0.2 integration remains evidence-gated.

## Build evidence (2026-11-15)
CI [#1050](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43676070303), job 132696392019, merge 66cc0ae of a08edb7f into main 8f597de39: 180 unit tests passed across 10 suites, including all three new native sales tests (pack/verify, opt-in, extra entry rejection). Six MVP pins matched GitHub metadata. A local user-facing ZIP was assembled from the wrapper text and three fetched references (all three reference Git blobs independently matched), four entries checked by readback and ZIP CRC; not a full local checkout execution. File zhul-sales-assistant-v0.1.0-draft.zip, 7,980 bytes, SHA256 014f21a0fca5312f73d73f2a8151f9eb6e5a870363c09a5c77fc4b980cbaea28. Archive delivered outside Git. No actual account installation/discovery, scan or model behavior verified. Next: eligible operator uploads and records UI result, then synthetic discovery/activation checks; if no entry, use Project/manual fallback. No release or v0.2 adoption.

[统一销售助手快速开始](../sales-quickstart.md)；现有 native_sales.py ZIP 同样作为 WorkBuddy 待验收上传候选，不声明导入成功。

## OS-specific installation
[macOS / Windows / Linux 快速开始](../../README.md#quickstart) · [分系统与路径说明](../universal-installer.md)。macOS/Linux 使用 python3，Windows PowerShell 使用 py -3（或已核实版本的 python）；实际客户端与账号可用性需单独确认。WSL 与 Windows 原生环境不共用技能发现路径。
