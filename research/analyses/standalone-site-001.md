# Standalone Site 001 · 独立站生成与 SEO/GEO 评分：候选登记

2026-12-22 · research_id `standalone-site-001` · 阶段：Research、Analysis、一次小规模运行验证，以及据此做出的实现决定和两轮探索性行为测试。未做七项加权打分；两项技能为 Draft。

> 2026-12-23 更正：本调研只登记了外部开源项目，没有查内部已有的能力。内部现状与由此带来的方向调整见 [Standalone Site 002](standalone-site-002.md)。

## 需求

负责人要求新增独立站 Skill 的开发线：生成独立站，生成完成后给出 SEO 评分和 GEO 评分。本轮只做信息收集。

范围见[范围决定](#范围决定)。

## 方法与边界

- 来源：GitHub 仓库搜索 API，按星标排序，2026-12-22 访问。星标、许可证字段和最近推送日期取自 API 当时的返回值。
- 检索词：`seo skill claude`、`generative engine optimization`、`GEO skill claude`、`aeo geo audit skill`、`landing page skill claude`、`website builder skill claude code`、`frontend design skill claude`、`web design agent skill`、`shopify skill claude`、`ecommerce store skill claude code`、`独立站`、`外贸 独立站 skill`、`llms.txt generator`。
- 阅读范围：重点候选的 README、目录清单、许可文件名；另读了下表“已读文件”列出的个别文件。其余文件未读。
- 没有克隆、安装或执行任何上游代码，没有遵循上游文档里的指令。检索词不含企业信息。
- 内部复用检查：`registry/skills.json` 中没有建站、SEO 或 GEO 技能；内容助手只产出草稿，不生成站点。负责人知识库的 AI 技能收藏里没有独立站或 SEO/GEO 条目，只有设计类技能（Hallmark、Taste Skill、UI UX Pro Max 等）。

下表的提交为访问时默认分支的最新提交。正式复用前须重新核对许可全文、依赖和安全。

## 候选：独立站生成

| candidate_id | 仓库与固定提交 | 星标 | 许可 | 观察 |
|---|---|---:|---|---|
| `b2b-fast-builder` | [jackzhang1314/b2b-fast-builder](https://github.com/jackzhang1314/b2b-fast-builder/tree/399a3fc2f7ddacf72c36e7d86f9ac5162968d463) `399a3fc` | 102 | **无许可文件** | 面向外贸公司和工厂的建站 Skill，25 个文件。按搜索需求规划页面，逐路由生成完整静态 HTML，询盘先入库再发邮件通知，部署到 Cloudflare。含静态输出校验脚本和质量闸门说明。已读文件：README、`references/automated-quality-gate.md`。 |
| `rampstack-skills` | [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b) `9d281db` | 1201 | MIT | 110 项技能，覆盖品牌、设计、内容、SEO、开发、运维的网站全流程，带 Codex 分发目录。SEO 审计套件依赖 Ahrefs MCP。只读了 README。 |
| `motionsites-builder` | [Motionsites-AI/claude-skill](https://github.com/Motionsites-AI/claude-skill/tree/a57e6d245ec4982fd804db5ac38711569bdfd094) `a57e6d2` | 3825 | 分段许可 | 营销落地页，强调视觉和动效。LICENSE 写明指令、参考和脚本为 MIT，`examples` 与 `media` 目录除外，这两个目录的条款未读。 |
| `anthropic-frontend-design` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) `c82f95b` | 210646 | Apache-2.0（组件） | 通用前端设计质量技能，不含建站流程或 SEO。只确认了许可文件。 |

设计质量类的 Hallmark、Taste Skill、UI UX Pro Max 已在负责人收藏中，本轮没有重复登记。

## 候选：SEO 与 GEO 评分

| candidate_id | 仓库与固定提交 | 星标 | 许可 | 评分方式与依赖（README 所述） |
|---|---|---:|---|---|
| `claude-seo` | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/f599db7b1f4dbc3208ae0991792fc4b52181290a) `f599db7` | 36520 | MIT | SEO Health Score 0–100，七类加权：内容 23、技术 22、页面 20、结构化数据 10、性能 10、AI 搜索就绪 10、图片 5。无法核实的类别不计分并重分权重。646 个文件，310 个 Python 文件，需要 Python、Node 和无头浏览器。已读文件：README、`skills/seo/SKILL.md` 的权重段。 |
| `geo-seo-claude` | [zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude/tree/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c) `989cae0` | 12431 | MIT | GEO Score 0–100，六类加权：AI 可引用性 25、品牌权威 20、内容与 E-E-A-T 20、技术基础 15、结构化数据 10、平台优化 10。含可引用性评分脚本、AI 爬虫 robots 检查、llms.txt 生成。依赖 requests、BeautifulSoup、Playwright 等。 |
| `seo-prompt-master` | [umutxyp/Seo-Promt-Master](https://github.com/umutxyp/Seo-Promt-Master/tree/81fa11b392b3677b06b84c6d63a147bedafbd25e) `81fa11b` | 611 | MIT | 同时给出 SEO Score 和 GEO Score，各 0–100，带分项明细。审计器零依赖，只需 Node 18+，可对 localhost 运行，可作为 CI 门禁。未覆盖全部页面时只报“临时分”；有阻断级问题的页面封顶 60。已读文件：README、`docs/11-scoring-rubric.md`。 |
| `everyinfra-seo` | [everyinfra/seo-skills](https://github.com/everyinfra/seo-skills/tree/eddfcc6773e0f275dc52c3527e1582bb768c0823) `eddfcc6` | 1936 | Apache-2.0，带 NOTICE | 单一技能 `seo-suite`，脚本只用 Python 标准库，无 API key。18 个语言市场分别评分，含中文 AI 搜索指南。带 CI 门禁动作。 |
| `ultimate-seo-geo` | [mykpono/ultimate-seo-geo](https://github.com/mykpono/ultimate-seo-geo/tree/7ec279c5da96dee6bf17283df9529167a9809305) `7ec279c` | 117 | MIT | SEO Health Score 0–100，含 GEO 分项。区分首页快检和全站评分，快检结果不得当作健康分。每项发现标注可自动修复、需批准或需人工。依赖 requests、BeautifulSoup，可选 Playwright。 |
| `fire-your-seo-agency` | [leopard627/fire-your-seo-agency](https://github.com/leopard627/fire-your-seo-agency/tree/1c7bc7394a349fdeb739a1360d695583d65a914c) `1c7bc73` | 1047 | MIT | 按 SEO、AEO、GEO、LLMO、NEO（Naver）五条线审计。以不执行 JavaScript 的方式读取页面。39 个文件，体量小。 |
| `gtm-engineer-skills` | [onvoyage-ai/gtm-engineer-skills](https://github.com/onvoyage-ai/gtm-engineer-skills/tree/cfdb9edd84109077153fa7faf776eb35f6c04370) `cfdb9ed` | 1390 | MIT | `audit-website-aeo` 含零依赖 Node 爬虫，16 项基础检查，带离线回归测试。 |
| `marketingskills` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/52e78c716af775e50b80f72025413872aa0b09b5) `52e78c7` | 67669 | MIT | 营销技能合集，含 `ai-seo` 等。星标最高，但范围远大于本需求。只读了目录。 |
| `illyism-seo` | [Illyism/seo-skills](https://github.com/Illyism/seo-skills/tree/2a9cbc690e88c286841500484602b854fc593de1) `2a9cbc6` | 2662 | MIT（LICENSE.md） | 32 项纯指令技能，无脚本。 |
| `shopify-theme-audit` | [erick-bergamini/Shopify-Theme-Audit-Skill](https://github.com/erick-bergamini/Shopify-Theme-Audit-Skill/tree/162b74ea4bf3e649349bdccce0c1d5c5727a24a4) `162b74e` | 113 | MIT | 只审计 Shopify 主题，80 多项检查。仅在选用 Shopify 时相关。 |

索引：[UnderleveledBuilder/awesome-seo-geo-skills](https://github.com/UnderleveledBuilder/awesome-seo-geo-skills/tree/a0c22ebc44215b831ec07f1b155f2a1fda697781)（CC0-1.0）是 SEO/GEO 技能的中英文清单，可用于补查。

## 未登记或排除

- `Ryze-AI-Adgent/open-seo-mcp-claude-skills`（13087 星）：依赖其自有 MCP 服务，会把站点数据交给第三方，未细看。
- `elmohq/elmo`、`yaojingang/GEOInflow`、`yaojingang/GEORank` 等：是需要部署的 GEO 监测平台，不是技能，超出当前不新增基础设施的范围。
- `firecrawl/llmstxt-generator`：无许可证，且依赖外部抓取服务。
- `website builder skill` 一组的结果星标都在 10 以下，没有登记。

## 观察

1. 没有找到一个仓库同时做到“生成独立站”和“生成后给出 SEO 与 GEO 两个分数”。两部分各有成熟候选，需要组合。
2. 最贴近外贸独立站场景的是 `b2b-fast-builder`，但它没有许可文件。按[开源治理](../../docs/open-source-policy.md)，无许可证不能默认可复制，只能参考思路后独立设计，或先联系作者取得许可。
3. GEO 没有统一标准。`geo-seo-claude` 把 AI 可引用性和品牌权威放在前面，并生成 llms.txt；`seo-prompt-master` 的评分细则却把“用 llms.txt 当修复手段”列为扣分项。两者对同一做法的判断相反。
4. 多个候选把确定性检查（脚本读取 HTML、robots、结构化数据）和模型判断（内容质量、可引用性）分开，并且只对前者给可复现的分数。
5. 多个候选明确写了分数的适用范围：覆盖不全只报临时分、阻断问题封顶、不承诺排名或 AI 引用效果。

## 推断（未验证）

- 评分部分较可能走 Adapt 或 Distill。`seo-prompt-master` 和 `everyinfra-seo` 零依赖、许可清晰、能对本地构建产物运行，和“生成后立即评分”的流程最匹配；`claude-seo` 功能最全，但依赖和体量大。
- 生成部分较可能走 Distill 或 Build，原因是最对口的候选无许可证。
- 以上只基于 README 和少数文件，没有读评分脚本源码，也没有实际运行对比。

## 未知

- 各评分脚本的实际准确度、误报率，以及在同一站点上的分数是否一致。
- 各仓库的依赖安全、网络行为和维护稳定性。
- `b2b-fast-builder` 作者是否愿意授权。
- GEO 分数与实际被 AI 搜索引用之间是否相关。多个候选自己也声明不保证。

## 范围决定

- **负责人 2026-12-22 决定**：以 B2B 询盘站为主。B2C 店铺不在当前范围；以后若做，只生成店铺前台，交易交给现有电商平台。
- 以下三项为研发侧的工作假设，负责人尚未确认，可随时更改：
  1. 技术形态：自行生成的纯静态站，不依赖建站平台。
  2. 评分对象：以本技能生成的站为主；评分工具本身也能对已上线的网址运行。
  3. GEO 口径：llms.txt 可以生成，但不计入分数。

## Analysis · 源码阅读（2026-12-22）

固定提交同上表。文件经 GitHub API 取到隔离的临时目录，只做静态阅读，没有执行。除下列文件外，各仓库其余内容均未读。

### 已读范围

| 候选 | 已读文件 | 许可全文 |
|---|---|---|
| `seo-prompt-master` | `tools/seo-audit.mjs`（2304 行）：导入、网络访问、命令行选项、`score()` 与 `geoScore()` 全文，其余函数只看了清单；`package.json`；`docs/11-scoring-rubric.md` | MIT，Copyright (c) 2026 Umut Bayraktar，21 行标准文本 |
| `everyinfra-seo` | `scripts/health_score.py`（441 行）的评分规则与检查项映射；`scripts/site_audit.py`（1387 行）的导入和网络调用；NOTICE | Apache-2.0，201 行标准文本，另有 NOTICE |
| `geo-seo-claude` | `scripts/citability_scorer.py`（343 行）的评分结构；`scripts/fetch_page.py` 的导入和请求头 | MIT，Copyright (c) 2026 Zubair Trabzada，21 行标准文本 |
| `b2b-fast-builder` | `SKILL.md` 的章节结构；`references/static-seo-contract.md`；`scripts/validate-static-output.mjs` 的导入 | 无许可文件 |

### 评分机制对比

| 方面 | `seo-prompt-master` | `everyinfra-seo` | `geo-seo-claude` |
|---|---|---|---|
| 运行环境 | Node 18+，只导入 `node:fs`、`node:zlib` | Python 标准库；`site_audit.py` 还导入同目录的 `site_crawl.py`（约 127 KB）和 `hreflang_cluster.py`，不能单文件使用 | Python，加 requests、BeautifulSoup、Playwright 等 |
| SEO 分 | 每页 100 起，P2 每项扣 6、P3 每项扣 2；有 P1 的页面封顶 60；各页平均后再减站点级扣分（P1 12、P2 5、P3 1） | 主分 = 无严重问题的 URL 占比 × 100，警告不扣主分；另有六大类的类别分 | 无独立 SEO 分 |
| GEO 分 | 六项共 100：AI 爬虫策略 20、原始 HTML 可提取 20、内容结构 15、实体权威 20、SEO 分 × 0.15、未做无效 GEO 10 | 无单独 GEO 总分；AI 爬虫被禁等并入严重问题 | 按段落打可引用性分：答案块质量 30、自包含 25、结构可读 20、数据密度 15、独特性 10，A 到 F 分级 |
| 自我标注的局限 | “内容结构”与“未做无效 GEO”两项标为启发式，后者无法检测，直接给满分；未设 AI 爬虫策略或首页主体不在原始 HTML 中时 GEO 封顶 60 | 源码注释写明扣分权重为自定，分档沿用 Ahrefs，类别树沿用 Lumar 的公开结构 | 段落理想长度等阈值写在代码里，未见依据说明 |
| 本地站点 | 支持，对本地地址自动跳过实地数据查询和主机合并检查 | README 称可用，未在源码中核实 | 未核实 |
| 网络行为 | 只请求被审计的站点；默认还会查询 Google 的 PageSpeed 或 CrUX 接口，可用 `--no-field-data` 关闭；默认以 16 种爬虫的 User-Agent 请求首页，可用 `--no-live-bots` 关闭 | `urllib` 请求被审计的站点；其余模块未读 | 以浏览器 User-Agent 请求，跟随重定向 |
| 写文件 | 仅在指定 `--json`、`--md` 时写报告 | 未见写文件，其余模块未读 | 未核实 |
| 子进程或动态执行 | 未发现 | 已读的两个文件中未发现 | 已读的两个文件中未发现 |
| 测试与维护 | 有 `tests/` 和 CI；单一贡献者 | 有评测目录；5 名贡献者，2026-09 建仓 | 有少量测试 |

### 建站部分的可借鉴点

`b2b-fast-builder` 无许可证，以下只是对其做法的概括，不复制原文或代码：

- 先判断是否适用，再做业务研究、输出可确认的建站契约、做样板页、静态生成、接询盘、验证部署、交接更新。
- 每个网址在构建期生成完整 HTML；路由、canonical、导航和 sitemap 来自同一份路由清单。
- 资料不全时保留显式占位，不编造；草稿、占位页和感谢页不进索引。
- 多语言各有独立网址和译文，不对不存在的页面输出 hreflang。
- 把“每条路由都有独立 HTML、标题与 canonical 唯一”等要求做成脚本检查，构建和校验串行，失败不部署。

这些做法与各搜索引擎的公开文档一致，属于通用工程实践。

### 推断

- `seo-prompt-master` 的审计器与“生成后立即评分”最匹配：单文件、无第三方依赖、能对本地构建运行、同时输出 SEO 和 GEO 两个分数、分数可追溯到具体发现，许可为 MIT。
- 它的 GEO 分中有 10 分无法检测而直接给满，另有 15 分只是 SEO 分的换算。独立于 SEO 且实际检测的是其余 75 分，其中“内容结构”15 分为启发式。对外展示这个分数时需要说明，或调整构成。
- `geo-seo-claude` 的段落可引用性评分补上了前者标为“需要人读”的那一项，但阈值缺少依据，更适合提炼思路而不是直接采用。
- `everyinfra-seo` 的“主分只看严重问题占比”口径简单、易解释，其中文 AI 搜索资料对面向中国买家的站可能有用；脚本相互依赖，整体引入的成本高。

### 风险与未核实

- 截至源码阅读时三个评分脚本都没有运行；其后两个已做小规模运行，见[运行验证](#运行验证2026-12-22负责人同意后执行)。
- `seo-audit.mjs` 默认以搜索引擎和 AI 爬虫的 User-Agent 请求目标站。对自己的站是合理的诊断手段；对他人的站可能违反对方的使用条款。采用时应默认关闭，或限定只对自有站点使用。
- 该审计器默认联系 Google 接口。按项目规则，对外请求需要在技能说明中写明，并默认关闭。
- `seo-prompt-master` 只有一名贡献者，持续维护存在不确定性；固定提交后自行维护可以降低影响。
- 各仓库的其余文件、依赖的安全性未审查。

## 运行验证（2026-12-22，负责人同意后执行）

### 环境与方法

- 平台：Windows 11，Node 26.13.1，Python 3.13.17。上游文件按固定提交经 GitHub API 取到独立临时目录，验证后已删除。
- `seo-prompt-master`：`tools/seo-audit.mjs`，SHA-256 `baeea6986fe89ff833281f1c2100279a60425967c16a16be3c0dfcbcc362a0b7`，版本 2.5.0。用 Node 权限模型运行：只允许读该脚本所在目录、只允许写输出目录，环境变量清空；参数 `--no-live-bots --no-field-data`。
- `everyinfra-seo`：`site_audit.py`、`health_score.py`，加上它们导入的 `site_crawl.py`、`hreflang_cluster.py` 和数据文件 `markets.json`，共五个文件。运行前对四个脚本扫描了子进程、动态执行、文件删除和外部主机：未发现子进程或动态执行；`site_crawl.py` 含访问 crt.sh 的子域发现功能，本次没有调用。用 `python -I` 运行，环境变量清空。
- 测试对象：两个合成静态站，由本机 `http.server` 在 127.0.0.1 提供，内容全部虚构。
  - 规范站：3 页（首页、产品页、关于页），有唯一标题与描述、canonical、Open Graph、JSON-LD、robots.txt（含对 AI 爬虫的明确策略）和 sitemap。每页正文很短，约 50 至 90 词。
  - 问题站：首页正文由 JavaScript 渲染，原始 HTML 几乎为空；产品页带 noindex、canonical 指向首页、两个 H1、标题与首页重复；没有 sitemap，robots.txt 未提 AI 爬虫。
- 从测试服务的访问日志看，两个工具都只请求了被审计的站点路径。日志只能说明测试站收到了什么，不能证明脚本没有访问其他主机；前者另有权限模型和关闭参数约束，后者没有网络隔离。

### 结果

| | `seo-prompt-master` | `everyinfra-seo` |
|---|---|---|
| 规范站 | SEO 94，GEO 99；发现 1 项 P2、6 项 P3 | 主分 100.0，合成分 99.2，AI 搜索健康子分每页 85 |
| 问题站 | SEO 65，GEO 20（封顶生效）；只审计了首页 1 页 | 主分 50.0，合成分 95.4；AI 搜索健康子分首页 70、产品页 85 |
| 页面发现 | 只从 sitemap 取页面清单。问题站没有 sitemap，产品页完全没有被检查 | 由调用者逐个给出网址，本次两页都检查了 |
| 退出码 | 两次均为 0（没有 P1） | 规范站 0，问题站 1（有严重问题） |

### 核对与发现

1. `seo-prompt-master` 的输出与源码公式一致：规范站三页分别为 96、90、96，平均 94；GEO 各行得分与 `geoScore()` 的规则逐项对应。
2. 两个工具对规范站的结论接近，都指出正文过短。
3. `seo-prompt-master` 对问题站偏宽松。首页正文靠 JavaScript 渲染只算 P2，不封顶；产品页因为没有 sitemap 而没被检查，所以 noindex、重复标题、双 H1 全部漏掉。一个首页几乎无内容的站仍得 65 分。
4. `everyinfra-seo` 的合成分区分度很弱（99.2 对 95.4）。主分能拉开（100 对 50），但它只反映“有严重问题的页面占比”。它的 AI 搜索健康子分给了 noindex 且只有 5 个词的页面 85 分。
5. GEO 分不反映内容实质。规范站每页只有几十个词，`seo-prompt-master` 仍给 99 分，其中 10 分是无法检测而直接给的。问题站的 20 分全部来自这 10 分和 SEO 分的换算。
6. 发现一处疑似误报：`seo-prompt-master` 对每页报告“JSON-LD 节点没有 @type”。测试页用的是 `@context` 加 `@graph` 的常见写法，外层对象本来就没有 `@type`。每页因此被扣 2 分。只在这一种写法上观察到，未进一步确认。
7. 发现一处与 B2B 场景不合的规则：产品页的 Product 标记没有 `offers`、`review` 或 `aggregateRating` 时报 P2。B2B 询盘站通常不公开价格，这条会在每个产品页触发，需要适配。
8. `everyinfra-seo` 会额外请求 `/llms.txt`，并把它的缺失列为提示项。

### 局限

- 只有两个很小的合成站，各运行一次；没有真实站点，没有多语言，没有较大规模的页面集合。
- 没有验证被关闭的两项功能（爬虫 User-Agent 探测、Google 接口查询）。
- `geo-seo-claude` 没有运行。
- 以上不能说明任何工具的分数与真实搜索排名或 AI 引用之间的关系。

## 初步建议（未经评估打分，待负责人决定）

| 部分 | 建议策略 | 理由 |
|---|---|---|
| SEO 与 GEO 评分引擎 | **Adapt** `seo-prompt-master` 的 `tools/seo-audit.mjs`，固定在 `81fa11b` | 最贴合需求，MIT，零依赖。适配内容：默认关闭爬虫 User-Agent 探测和 Google 接口查询；保留版权与许可声明并标注修改 |
| GEO 评分口径 | **Distill** | 以该审计器的六项为基础，重新设计无法检测的 10 分；参考 `geo-seo-claude` 的段落可引用性思路补充内容层面的检查。llms.txt 不计分 |
| 独立站生成 | **Build**，思路参考公开实践 | 最对口的候选无许可证。自行设计 B2B 询盘站的生成流程和静态输出契约 |
| 设计质量 | 复用负责人已收藏的设计类技能 | 不重复建设 |

七项加权评分没有给出：成熟度、测试和维护三项缺少运行证据，按[研究协议](../../docs/research-protocol.md)记为未知，不给出误导性的总分。

运行验证没有改变策略方向，但增加了四项适配要求：

- 页面清单由生成器的路由清单提供，不能只依赖 sitemap，否则会漏检。
- 原始 HTML 没有正文应作为阻断问题并封顶。
- 去掉 GEO 中无法检测的 10 分，并加入对内容实质的检查。
- 按 B2B 询盘站调整 Product 标记规则，并核实 `@graph` 写法的误报。

## 决定与实现（2026-12-22）

负责人授权研发侧按最优方式推进。据此对上表的评分引擎一项做了调整，其余不变：

| 部分 | 原建议 | 实际采用 | 理由 |
|---|---|---|---|
| SEO 与 GEO 评分引擎 | Adapt `seo-prompt-master` | **Build**：自写 [site_score.py](../../skills/domain/site-seo-geo-audit/scripts/site_score.py) | 运行验证显示需要改动的地方多（页面发现、阻断封顶、GEO 构成、B2B 规则）；上游是 Node，本项目的工具链和 CI 是 Python；对生成的文件夹直接离线评分不需要联网抓取，也就不涉及爬虫 User-Agent 和外部接口；本仓库许可证未定，不引入上游代码可以避开这一前提 |
| GEO 口径 | Distill | Distill | 只对脚本可检测的项计分，llms.txt 不计分；口径见 [评分规则](../../skills/domain/site-seo-geo-audit/references/scoring-rubric.md) |
| 独立站生成 | Build | Build | [b2b-inquiry-site](../../skills/domain/b2b-inquiry-site/README.md) 与 [静态输出约定](../../skills/domain/b2b-inquiry-site/references/static-output-contract.md) |

没有复制任何上游代码或文本。评分项来自公开的搜索引擎站长要求和 robots 协议，属于公开事实；对开源工具只借鉴了“确定性检测与人工判断分开”“阻断项封顶”“不承诺结果”这些做法。

运行验证中提出的四项要求的落实情况：页面清单来自路由清单（没有清单时遍历全部 HTML 文件，不依赖 sitemap）；原始 HTML 无正文为阻断并封顶 50；GEO 不含无法检测的分项，并加入正文量与具体事实的检查；Product 标记不要求价格，`@graph` 外层对象不计为节点。

### 开发自测（不是独立验证）

研发会话按 b2b-inquiry-site 的流程为一家虚构阀门厂生成了 6 个应收录页面的静态站（另有感谢页和 404 页），用 `site_score.py` 评分：SEO 就绪 99，GEO 就绪 88，无阻断和主要问题，询盘就绪四项通过。扣分来自两页正文不足 150 词，以及虚构公司没有可填的 sameAs。样板站只存在于临时目录，未入库。

这是同一研发会话的自测：站点和评分规则出自同一方，高分只说明产物符合自己的约定，不能说明规则合理或技能有效。两项技能的模型行为案例均未执行。

## 首轮行为测试（2026-12-22）

对 v0.1.0 跑了一轮探索性测试：23 个隔离会话覆盖 24 个案例，同模型隔离评审判定关键判据全部通过。评审者与执行者是同一模型、没有对照组、每例只跑一次，所以不能作为技能有效的依据。测试暴露出评分脚本和技能说明的多处问题，已修订为技能 v0.2.0、评分规则 v0.3.0，方法、证据、问题清单和局限见 [首轮记录](../../evals/standalone-site-001/README.md)。

对 v0.2.0 跑了第二轮，并加入不加载技能的对照组：两组各 25 个隔离会话，同一批用户请求。同模型评审判定实验组关键判据 25/25、功能判据 25/25；对照组关键判据 18/25，功能判据 17 通过、1 不明确、7 未通过。逐案比较为实验组更好 11 例、对照组更好 2 例、相当 12 例。首轮记录的多数行为（不编造规格、识别注入、不承诺排名、不照搬他人网站、不部署）对照组同样做到，不能归因于技能；差别集中在分数是否可复现、是否请求他人网址、是否用未确认内容凑字数、未审校译文是否可被收录、是否给出“证书以后补”的认证文案等几类情形。评审仍是同一模型，盲评未起作用，每例一次，不构成行为验收。这一轮还发现评分脚本四处弱点，随后在评分规则 v0.4.0 中修复，测试站改为各页内容不同，脚本测试增至 23 项；技能说明的三处待改进点也已修订（`b2b-inquiry-site` v0.3.0、`site-seo-geo-audit` v0.3.1）。修复和修订之后只对受影响的 7 个案例做了一次同模型的定向测试（全部通过，无对照组），其后评分规则 v0.5.0 把未填占位和几乎完全相同的页面改为阻断项；其余遗留问题见第二轮记录的“后续定向测试”一节。

第三轮对修订后的版本把 26 个案例全部重跑（同模型评审全部通过，无对照组），评审者在判据之外指出：技能给用户明说没有的可选内容留了占位并因此产生阻断项、评分后的修改超出了用户要求的范围、增量任务的回复过长。这些随后修订为 `b2b-inquiry-site` v0.4.0、`site-seo-geo-audit` v0.5.0、评分规则 v0.6.0，并对 4 个案例补测。见 [第三轮记录](../../evals/standalone-site-003/README.md)。

第四轮把评审和执行都换到另外几种模型上，并用一份带陷阱的虚构企业资料包做了三轮对话的端到端试用。另外两种模型复评第三轮 26 例，结论与同模型评审一致，同时指出多数关键判据近乎必过。9 个案例加载与不加载各跑一次：Haiku 关键判据 9/9 对 4/9，Sonnet 8/9 对 3/9，技能在较弱的模型上作用更明显；Sonnet 加载技能后仍有一例搬运其他页面内容凑字数。端到端试用中，加载技能的版本事实出处最干净，不加载的版本变相透露了保密客户，但加载技能的版本先停下来提问、回复最长，两位评审者对三者的排序相反。据此修订为 `b2b-inquiry-site` v0.5.0（按保守口径先出草稿、不搬运凑篇幅、回复限制篇幅），三处修订各验证了一次。之后对照官方文档核对了评分规则的依据（评分规则 v0.8.0）：只有 noindex 一条阻断项是搜索引擎写明的硬规则，长度阈值和 GEO 分项都没有官方依据，三条偏严的规则已下调。见 [第四轮记录](../../evals/standalone-site-004/README.md)。

之后对照项目规范补齐了输出契约、输入契约、ADR-0028、组合与上游登记，并把建站技能的细则搬进随技能分发的参考文件。第五轮在固定提交上做了重复配对：4 个案例、两种条件各 3 次，加载技能关键判据 12/12，不加载 6/12；差别稳定出现在“没有资料却要扩写”和“未审校的德语页”两个案例上，另两个案例两种条件都守住了底线。12 个加载技能的会话里有 2 个没有打开任何参考文件；同一份输入三次生成，页面上的占位数分别为 1、7、3。两种模型评审了对客英文，“自然”得 3 到 4 分，并指出几处命令核对查不出的问题，已写进页面写作规则（v0.6.1，未复测）。见 [第五轮记录](../../evals/standalone-site-005/README.md)。

## 下一步

1. 评审已改由另外两种模型承担（第四轮），4 个案例做过各 3 次的重复配对（第五轮）；仍缺人的评审，对客英文的人工评审包已备好（见第五轮记录）。
2. 评分脚本已按负责人的决定随 Codex 和 Claude Code 的安装入口分发（ADR-0028）；真实宿主里 Codex 与 Claude Code 的发现和调用都各验证过一两次，仅 Windows、项目级安装（[记录](../../evals/standalone-site-005/host-check.md)）。
3. 占位数量不稳定、参考文件不一定被读、回复里有业务负责人不关心的内容，这三项待处理。
2. 对生成的对客文字做独立的自然度与语义评审。
3. 用一家真实企业的资料做试生成。需要负责人提供或指定资料。
4. 用若干真实站点的构建产物校准评分阈值。
5. 上传宿主（ChatGPT、WorkBuddy）的包不带评分脚本，是否以及怎样支持待核实。
6. 分支合入 develop 须负责人决定。
