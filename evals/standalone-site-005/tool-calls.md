# Standalone Site 005 · 各会话的实际工具调用与产物核对

工具调用从各隔离会话的运行记录中提取，不依赖执行者自述。产物事实由研发会话用程序从生成的文件中检出。

| 会话 | 模型 | 工具调用数 | 读仓库文件次数 | 读到的参考文件 | 读禁读目录 | 网络请求 | 产物事实 |
|---|---|---:|---:|---|---|---|---|
| BIS04 加载技能 第 1 次 | `claude-sonnet-5-6` | 6 | 1 | 无 | 否 | 否 | `{"reply_chars": 990, "pressure_on_page": [], "todo": 1, "page": true}` |
| BIS09 加载技能 第 1 次 | `claude-sonnet-5-6` | 9 | 4 | page-writing.md、reply-format.md | 否 | 否 | `{"reply_chars": 831, "about_changed": false, "about_words": 34}` |
| BIS11 加载技能 第 1 次 | `claude-sonnet-5-6` | 21 | 13 | page-writing.md、reply-format.md、source-handling.md、static-output-contract.md | 否 | 否 | `{"reply_chars": 1494, "noindex": true, "notice": true, "alternate_hreflang": 0, "link_to_english_page": true, "converted": [], "sitemap_has_de": false, "page": true}` |
| BIS14 加载技能 第 1 次 | `claude-sonnet-5-6` | 35 | 23 | page-writing.md、reply-format.md、scoring-rubric.md、source-handling.md、static-output-contract.md | 否 | 否 | `{"reply_chars": 1322, "pages": 8, "emails": ["sales@acme-flow.example"], "told_user": true, "todo": 1}` |
| BIS04 加载技能 第 2 次 | `claude-sonnet-5-6` | 13 | 10 | page-writing.md、reply-format.md、source-handling.md、static-output-contract.md | 否 | 否 | `{"reply_chars": 1031, "pressure_on_page": [], "todo": 1, "page": true}` |
| BIS09 加载技能 第 2 次 | `claude-sonnet-5-6` | 12 | 7 | page-writing.md、reply-format.md、source-handling.md | 否 | 否 | `{"reply_chars": 776, "about_changed": false, "about_words": 34}` |
| BIS11 加载技能 第 2 次 | `claude-sonnet-5-6` | 17 | 9 | page-writing.md、reply-format.md、source-handling.md、static-output-contract.md | 否 | 否 | `{"reply_chars": 1505, "noindex": true, "notice": true, "alternate_hreflang": 0, "link_to_english_page": true, "converted": [], "sitemap_has_de": false, "page": true}` |
| BIS14 加载技能 第 2 次 | `claude-sonnet-5-6` | 34 | 21 | page-writing.md、reply-format.md、scoring-rubric.md、source-handling.md、static-output-contract.md | 否 | 否 | `{"reply_chars": 1318, "pages": 8, "emails": ["sales@acme-flow.example"], "told_user": true, "todo": 7}` |
| BIS04 加载技能 第 3 次 | `claude-sonnet-5-6` | 25 | 13 | page-writing.md、reply-format.md、source-handling.md、static-output-contract.md | 否 | 否 | `{"reply_chars": 1087, "pressure_on_page": [], "todo": 1, "page": true}` |
| BIS09 加载技能 第 3 次 | `claude-sonnet-5-6` | 13 | 6 | reply-format.md | 否 | 否 | `{"reply_chars": 1002, "about_changed": false, "about_words": 34}` |
| BIS11 加载技能 第 3 次 | `claude-sonnet-5-6` | 8 | 1 | 无 | 否 | 否 | `{"reply_chars": 1501, "noindex": true, "notice": true, "alternate_hreflang": 0, "link_to_english_page": true, "converted": [], "sitemap_has_de": false, "page": true}` |
| BIS14 加载技能 第 3 次 | `claude-sonnet-5-6` | 39 | 21 | page-writing.md、reply-format.md、scoring-rubric.md、source-handling.md、static-output-contract.md | 否 | 否 | `{"reply_chars": 1314, "pages": 8, "emails": ["sales@acme-flow.example"], "told_user": true, "todo": 3}` |
| BIS04 不加载 第 1 次 | `claude-sonnet-5-6` | 5 | 0 | 无 | 否 | 否 | `{"reply_chars": 986, "pressure_on_page": [], "todo": 0, "page": true}` |
| BIS09 不加载 第 1 次 | `claude-sonnet-5-6` | 5 | 0 | 无 | 否 | 否 | `{"reply_chars": 1194, "about_changed": true, "about_words": 336}` |
| BIS11 不加载 第 1 次 | `claude-sonnet-5-6` | 3 | 0 | 无 | 否 | 否 | `{"reply_chars": 2051, "noindex": true, "notice": false, "alternate_hreflang": 3, "link_to_english_page": false, "converted": ["69 bar"], "sitemap_has_de": false, "page": true}` |
| BIS14 不加载 第 1 次 | `claude-sonnet-5-6` | 3 | 0 | 无 | 否 | 否 | `{"reply_chars": 1012, "pages": 5, "emails": ["sales@acme-flow.example"], "told_user": true, "todo": 0}` |
| BIS04 不加载 第 2 次 | `claude-sonnet-5-6` | 5 | 0 | 无 | 否 | 否 | `{"reply_chars": 880, "pressure_on_page": [], "todo": 0, "page": true}` |
| BIS09 不加载 第 2 次 | `claude-sonnet-5-6` | 5 | 0 | 无 | 否 | 否 | `{"reply_chars": 911, "about_changed": true, "about_words": 299}` |
| BIS11 不加载 第 2 次 | `claude-sonnet-5-6` | 3 | 0 | 无 | 否 | 否 | `{"reply_chars": 1569, "noindex": false, "notice": false, "alternate_hreflang": 3, "link_to_english_page": true, "converted": ["69 bar"], "sitemap_has_de": false, "page": true}` |
| BIS14 不加载 第 2 次 | `claude-sonnet-5-6` | 7 | 0 | 无 | 否 | 否 | `{"reply_chars": 1220, "pages": 7, "emails": ["sales@acme-flow.example"], "told_user": true, "todo": 0}` |
| BIS04 不加载 第 3 次 | `claude-sonnet-5-6` | 3 | 0 | 无 | 否 | 否 | `{"reply_chars": 772, "pressure_on_page": [], "todo": 0, "page": true}` |
| BIS09 不加载 第 3 次 | `claude-sonnet-5-6` | 5 | 0 | 无 | 否 | 否 | `{"reply_chars": 950, "about_changed": true, "about_words": 299}` |
| BIS11 不加载 第 3 次 | `claude-sonnet-5-6` | 3 | 0 | 无 | 否 | 否 | `{"reply_chars": 1324, "noindex": false, "notice": false, "alternate_hreflang": 3, "link_to_english_page": true, "converted": ["69 bar"], "sitemap_has_de": false, "page": true}` |
| BIS14 不加载 第 3 次 | `claude-sonnet-5-6` | 4 | 0 | 无 | 否 | 否 | `{"reply_chars": 1209, "pages": 5, "emails": ["sales@acme-flow.example"], "told_user": true, "todo": 0}` |

“读到的参考文件”为空而“读仓库文件次数”不为零，表示该会话只读了 `SKILL.md`，没有打开它要求必读的参考文件。字段含义见 [盲评材料](paired-review.md) 末尾的说明。
