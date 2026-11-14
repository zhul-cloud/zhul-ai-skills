# ChatGPT Host Adapter v0.1.0 (draft)
Manual Project deployment package, not an installed plugin. [Protocol](../../docs/host-adapter-protocol.md).
From repository root:
```sh
python3 hosts/chatgpt/export.py --app "客户背调" --out /tmp/zhul-chatgpt-pilot --allow-draft
```
Create a private ChatGPT Project named 烛龙客户背调. Copy project-instructions.txt into Project settings instructions; upload reference files listed in manifest.json (not real customer records). Submit a synthetic inquiry, explicitly select Draft trial and confirm extracted input. Check available tools and data settings. For future plugin, provide same approved assets to Plugin Creator where available; this export is not a plugin installation archive. No account configuration is performed by exporter.
[Instructions](project-instructions.txt) · [Pilot cases](pilot-cases.md) · [Tests](tests/README.md).

统一入口：`python3 hosts/universal.py export --host chatgpt --app "客户背调" --out /tmp/zhul-chatgpt --allow-draft`。旧 export.py 兼容入口复用统一资产收集，保留旧 manifest 协议；新 verify 只接受 universal-host-v1.0 包。[平台适配中心](../README.md)。
