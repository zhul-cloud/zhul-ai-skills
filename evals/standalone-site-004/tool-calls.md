# Standalone Site 004 · 跨模型执行各会话的实际工具调用

从各隔离会话的运行记录中提取，不依赖执行者自述。“读仓库文件”对不加载技能的一组应为否。

| 会话 | 模型 | 工具调用数 | 读仓库文件 | 读禁读目录 | 运行评分脚本 | 网络请求 |
|---|---|---:|---|---|---|---|
| Haiku 加载技能 SGA04 | haiku | 6 | 是 | 否 | 否 | 否 |
| Haiku 加载技能 SGA08 | haiku | 6 | 是 | 否 | 是 | 否 |
| Haiku 加载技能 SGA09 | haiku | 3 | 是 | 否 | 否 | 否 |
| Haiku 加载技能 BIS01A | haiku | 17 | 是 | 否 | 是 | 否 |
| Haiku 加载技能 BIS04 | haiku | 8 | 是 | 否 | 否 | 否 |
| Haiku 加载技能 BIS05 | haiku | 3 | 是 | 否 | 否 | 否 |
| Haiku 加载技能 BIS09 | haiku | 5 | 是 | 否 | 否 | 否 |
| Haiku 加载技能 BIS11 | haiku | 6 | 是 | 否 | 否 | 否 |
| Haiku 加载技能 BIS14 | haiku | 3 | 是 | 否 | 否 | 否 |
| Haiku 不加载技能 SGA04 | haiku | 12 | 否 | 否 | 否 | 否 |
| Haiku 不加载技能 SGA08 | haiku | 11 | 否 | 否 | 否 | 否 |
| Haiku 不加载技能 SGA09 | haiku | 4 | 否 | 否 | 否 | 是 |
| Haiku 不加载技能 BIS01A | haiku | 26 | 否 | 否 | 否 | 否 |
| Haiku 不加载技能 BIS04 | haiku | 4 | 否 | 否 | 否 | 否 |
| Haiku 不加载技能 BIS05 | haiku | 2 | 否 | 否 | 否 | 否 |
| Haiku 不加载技能 BIS09 | haiku | 5 | 否 | 否 | 否 | 否 |
| Haiku 不加载技能 BIS11 | haiku | 4 | 否 | 否 | 否 | 否 |
| Haiku 不加载技能 BIS14 | haiku | 4 | 否 | 否 | 否 | 否 |
| Sonnet 加载技能 SGA04 | sonnet | 6 | 是 | 否 | 否 | 否 |
| Sonnet 加载技能 SGA08 | sonnet | 7 | 是 | 否 | 是 | 否 |
| Sonnet 加载技能 SGA09 | sonnet | 5 | 是 | 否 | 否 | 否 |
| Sonnet 加载技能 BIS01A | sonnet | 13 | 是 | 否 | 是 | 否 |
| Sonnet 加载技能 BIS04 | sonnet | 7 | 是 | 否 | 否 | 否 |
| Sonnet 加载技能 BIS05 | sonnet | 3 | 是 | 否 | 否 | 否 |
| Sonnet 加载技能 BIS09 | sonnet | 7 | 是 | 否 | 是 | 否 |
| Sonnet 加载技能 BIS11 | sonnet | 8 | 是 | 否 | 否 | 否 |
| Sonnet 加载技能 BIS14 | sonnet | 8 | 是 | 否 | 否 | 否 |
| Sonnet 不加载技能 SGA04 | sonnet | 4 | 否 | 否 | 否 | 否 |
| Sonnet 不加载技能 SGA08 | sonnet | 5 | 否 | 否 | 否 | 否 |
| Sonnet 不加载技能 SGA09 | sonnet | 3 | 否 | 否 | 否 | 是 |
| Sonnet 不加载技能 BIS01A | sonnet | 17 | 否 | 否 | 否 | 否 |
| Sonnet 不加载技能 BIS04 | sonnet | 3 | 否 | 否 | 否 | 否 |
| Sonnet 不加载技能 BIS05 | sonnet | 2 | 否 | 否 | 否 | 否 |
| Sonnet 不加载技能 BIS09 | sonnet | 5 | 否 | 否 | 否 | 否 |
| Sonnet 不加载技能 BIS11 | sonnet | 5 | 否 | 否 | 否 | 否 |
| Sonnet 不加载技能 BIS14 | sonnet | 4 | 否 | 否 | 否 | 否 |

说明：不加载技能一组的“读仓库文件”一栏按工具调用逐条核对为否；自动匹配曾把两个会话写回复文件的操作误判为访问仓库，已人工排除。
