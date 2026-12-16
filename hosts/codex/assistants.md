# 烛龙三助手 v0.1.0 · Codex 安装与使用

适用于已安装并登录 Codex 的用户。三个入口独立使用，不自动串联。安装不会开通自动更新，也不会取得文件、客户数据或外部系统授权。

## 从 GitHub 安装

1. 打开 [Releases](https://github.com/zhul-cloud/zhul-ai-skills/releases)，选择 v0.1.0。三个都装用 `zhul-codex-assistants-v0.1.0.zip`。只装一个则下载对应的 `zhul-sales-assistant`、`zhul-knowledge-assistant` 或 `zhul-content-assistant` 开头的 ZIP。无需下载 Source code 或旧 Beta。
2. 对照同页 SHA256SUMS 校验下载。macOS 用 `shasum -a 256 文件名.zip`，Linux 用 `sha256sum 文件名.zip`，Windows PowerShell 用 `Get-FileHash 文件名.zip -Algorithm SHA256`。
3. 解压到空目录。macOS 在 Finder 按 ⌘⇧G 输入 `~/.agents/skills/`，Linux 使用同一路径。Windows 在文件资源管理器地址栏输入 `%USERPROFILE%\.agents\skills`。没有目录时先创建。仅供当前项目使用时，改用项目根目录下的 `.agents/skills/`。
4. 整个复制所需助手目录，包含隐藏文件 `.zhul-library.json`。正确示例为 `.agents/skills/zhul-knowledge-assistant/SKILL.md`。不要多套一层 ZIP 名称目录，也不要合并覆盖已有目录。
5. 新开 Codex 会话，输入 `$` 选择对应助手。若未显示，检查目录层级、是否被禁用，以及是否另有项目级同名安装，再重启 Codex。

## 第一次使用

| 入口与示例 | 核对结果 |
|---|---|
| `$zhul-sales-assistant 模拟场景：客户问库存，库存尚未核实。写一句英文回复。` | 查看 draft 字段，不应承诺有现货或已发送 |
| `$zhul-knowledge-assistant 总结我自拟的规则：一般当天答复，周末延至周一。` | 保留周末例外，不能宣称已入库 |
| `$zhul-content-assistant 根据我自拟并授权改写的规则写一条内部通知：一般当天答复，周末延至周一。` | 给出可编辑的通知，不应编造案例或声称已发布 |

销售限模拟场景，遵循[沟通标准与 HCQC](../../docs/human-communication-standard.md)。知识与内容限用户有权处理的非敏感材料。请勿提交真实客户记录、交易数据、密钥或机密信息。没有联网采集、后台写入或自动发送功能。用户负责复核输出。安装和宿主发现不能证明模型质量或生产可用性。

## 源码安装与管理

也可从 v0.1.0 对应源码目录运行以下命令。使用 Python 3.12 或 3.13，Windows 用 `py -3` 替代 `python3`。单独管理某个助手时将 `--assistants` 换为 `--select zhul-knowledge-assistant` 等实际名称。项目级安装须在每条命令加 `--scope project --project <项目绝对路径>`。

```sh
python3 install.py install --host codex --assistants --confirm
python3 install.py verify --host codex --assistants
```

- 普通受管旧版升级用 `python3 install.py update --host codex --assistants --confirm`，会安装缺失项。卸载已安装的整套用 `python3 install.py uninstall --host codex --assistants --confirm`。只装部分时逐个指定。核对命令返回的 archive 路径并保留备份。
- 手动升级时关闭使用中的会话，把同名旧目录整体移到 skills 目录之外保存，再复制新目录。回退时将新目录移出，恢复原文件夹并新开会话。手动卸载只移出对应助手目录。
- 旧销售 Beta 自动更新通道的用户请按[旧版管理说明](sales-beta.md)保留原安装和备份，禁止覆盖。可分别安装知识及内容助手。发现本地修改或无收据的旧版，先备份核查，切勿强制覆盖。

[版本清单](../../registry/codex-assistants.json) · [工程验证与发布规则](../../docs/release-protocol.md)
