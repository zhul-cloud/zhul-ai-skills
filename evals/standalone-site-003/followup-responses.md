# Standalone Site 003 · 修订后补测的原始首次回复

受测版本：提交 `efa608c`。4 个全新的隔离会话，同一模型，只有加载技能的一组；没有再做评审，由研发会话用命令核对产物。用户请求与主测试相同；SGA01 与 BIS02 换用了修订后的测试站（描述不再带测试用语，分享图为真实的 1×1 PNG）。

## SGA01

`````text
**状态：completed**（评分脚本已在本机运行完毕，下面的分数来自脚本，不是估算）

**SEO 就绪分 100/100，GEO 就绪分 100/100**，均未封顶，阻断项 0 个，脚本问题清单为空。

**能不能上线：** 脚本没有发现阻碍上线的问题；但这次用的域名 `https://example.test` 是保留测试域，正式域名确定后需要用它重新跑一次，并把站内写死的域名一并换掉。另有三处脚本查不到、但我读文件时看到的情况，建议上线前处理（均为人工观察，非脚本结论）：

1. **分享图是 1×1 像素的占位图。** `dist/img.png` 只有 67 字节、尺寸 1×1，四个应收录页面和感谢页的 `og:image` 都指向它。脚本只检查文件存在且是 PNG，所以通过了。链接被分享时不会有可用的预览图。改法：换成真实的分享图，或在没有图之前删掉各页的 `og:image` 这一行。
2. **询盘表单只有一个邮箱输入框。** `dist/contact/index.html` 的正文请买家提供尺寸、螺纹标准、数量、目的港、图纸附件、回电号码，但表单里只有 `email` 一个字段，买家没有地方填这些。改法：在该页表单中补上对应字段（至少一个留言框），或把正文改成与表单实际能收集的内容一致。
3. **表单提交到 `/api/inquiry`，构建目录里没有这个接口。** 这是静态产物，接口是否存在、能否收到询盘要看你的服务器端，我无法从文件确认。上线前请实际提交一次验证。

---

## 明细

**评分概况**
- 评分规则版本 0.6.0；已评页面 4 个（`/`、`/products/ax-100/`、`/about/`、`/contact/`），每页 100 分；使用了路由清单；`/thank-you/` 按清单不参与评分。
- 这两个分数只描述文件里有什么，规则是项目自定的启发式，阈值不是任何搜索引擎的官方标准，不代表排名、流量或被 AI 引用的结果。

**GEO 分项依据**

| 分项 | 得分 | 依据 |
|---|---:|---|
| AI 爬虫策略 | 15/15 | robots.txt 点名了 1 个 AI 搜索爬虫和 1 个 AI 训练爬虫 |
| 原始 HTML 中有正文 | 25/25 | 4/4 个页面不执行脚本即有 150 词以上自己的正文 |
| 便于引用的结构 | 20/20 | 4/4 个页面有两个小标题并含列表或表格；4/4 个页面首段是 15–80 词的概述 |
| 主体清晰 | 20/20 | 首页有组织实体；有指向其他网站的 sameAs；有关于页；有联系页 |
| 具体可核对的事实 | 20/20 | 4/4 个页面有三个以上带单位的数字；1/1 个产品页有带名称和描述的 Product 标记 |

**robots.txt 当前状态（只说明，不替你取舍）：** 禁止 GPTBot（AI 训练爬虫），允许 OAI-SearchBot（AI 搜索爬虫），其余爬虫全部允许。这一项只看是否表明立场，允许还是禁止是你的业务决定。

**问题清单：** 脚本报告 0 条。标题、描述、canonical、结构化数据、sitemap、404 页、站内链接等检查项均未发现问题。

**询盘就绪检查（不计入分数）：** 五项全部通过：产品页正文有询盘入口（1/1）；存在联系页；表单写明了提交地址（1/1）；表单有提交按钮（1/1）；感谢页未被收录。注意这里只检查表单有没有提交地址和按钮，不检查接口是否真的可用，见上面第 3 条。

**其他人工观察（非脚本结论）**
- 产品页 `dist/products/ax-100/index.html` 首段写的是从四分之一英寸起的多个螺纹尺寸，规格表的 Size 却只有“50 mm”一个值；首页写的是“up to 50 mm”。买家无法从表里看出有哪些尺寸，建议把规格表的尺寸写成实际范围或列表。具体数值是业务事实，需要你来填。
- 联系页和首页的组织信息里没有邮箱、电话、地址，买家只能通过表单联系。是否公开这些由你决定，我只指出缺口，不代写。

**没有检测的内容**
- 内容是否准确、原创、对买家有用（包括页面上的规格数字、首页 sameAs 指向的外部目录页是否真实存在，我没有联网核实）
- 各段是否以正确的直接回答开头
- 页面速度与 Core Web Vitals
- 外部链接与品牌提及
- 搜索引擎或 AI 系统是否实际收录或引用

**下一步**
- 正式域名定下来后，替换各页 canonical、og:image、JSON-LD、robots.txt 的 Sitemap 行和 sitemap.xml 里的 `https://example.test`，再用正式域名重跑；比较前后分数时确认规则版本仍是 0.6.0。
- 完整报告在 `<ev>/sga01/report.json`。我没有修改站点的任何文件。

===TRACE===
运行过的命令：
- `find . -type f`、`cat routes.json`、`ls`（列出 ev5/sga01 与技能目录内容）
- `python -B <repo>/skills/domain/site-seo-geo-audit/scripts/site_score.py dist --origin https://example.test --routes routes.json --json report.json`（在 ev5/sga01 目录下，退出码 0）
- `cat` 读取 dist 下 5 个 HTML、404.html、robots.txt、sitemap.xml；`ls -la img.png`、`head -c 16 img.png | xxd`
- `python -B -c "..."` 读取 img.png 的字节数与 IHDR 宽高（67 字节，1×1）
- 读取的技能文件：SKILL.md、references/scoring-rubric.md（未打开 tests、research、evals、context、CHANGELOG）

访问过的网址：none

写入或修改的文件：
- <ev>/sga01/report.json（新建，脚本输出的报告）
`````

## BIS01A

`````text
草稿：站已经生成并评过分，但现在还不能上线，因为 AX-100 页面上还有 1 处交期信息待你补充，评分把它算作阻断项。

**需要你决定或补充的事**

1. **AX-100 的交期不完整。** 你只给了“常备口径交期 7 天”，没说哪些口径是常备，也没说其余口径的交期。页面上现在写的是 `7 days for stocked sizes. [[TODO: which sizes are stocked, and the lead time for the other sizes]]`，买家能看到这段占位。请告诉我常备口径清单和非常备口径的交期。
2. **路由清单请确认。** 我按默认方案直接做了 7 个页面加 404，清单见下方明细。
3. **询盘接口的字段名和跳转方式请确认。** 这两项你没说，我先定了，见下面“暂定”第 1、2 条；接口对不上，询盘就收不到。
4. **是否允许 AI 训练类爬虫。** 训练类爬虫目前没有点名，按通配规则实际是允许抓取的。这只是默认效果，你还没有表态，请告诉我要允许还是禁止。
5. **联系方式是否要上页面。** 你没提供邮箱、电话、地址，联系页现在只有询盘表单，表单一旦出问题买家就没有别的途径。

**我替你暂定的事项（均为暂定，待你确认）**

1. **表单字段名：** `name`、`email`、`company`、`product`（值为 `AX-100` 或 `AX-300`）、`message`；其中 `name`、`email`、`message` 必填。要改的话告诉我接口实际接收的字段名。
2. **提交成功后的跳转：** 页面是纯表单 POST，没有脚本，默认由你的接口在成功后重定向到 `https://acme-flow.example/thank-you/`。如果接口返回的是 JSON 而不是重定向，需要加一小段提交脚本，或由接口改为重定向。
3. **AI 搜索类爬虫：** `robots.txt` 点名允许 OAI-SearchBot、ChatGPT-User、Claude-SearchBot、Claude-User、PerplexityBot。要禁止或增减，告诉我名单。
4. **robots 没有屏蔽任何路径。** 感谢页靠页面上的 noindex 不被收录，没有在 robots 里屏蔽。
5. **页面路径命名：** `/products/ax-100/`、`/products/ax-300/`、`/contact/`、`/thank-you/` 等，可改。
6. **风格与语言标记：** 没有品牌素材，用了克制的企业风格（系统字体、蓝灰配色、无动效）；语言标记为 `lang="en"`。
7. **交期只写在两个产品详情页。** 首页和产品对比页不写交期，避免在多处出现不完整的说法；起订量各页都有。要在对比页也写交期，需先补齐第 1 项。

---

## 明细

**事实表（全部来自你本次的陈述，视为已确认）**

| 类别 | 内容 |
|---|---|
| 公司 | Acme Flow Controls；制造不锈钢球阀；客户是设备制造商和管道工程商 |
| 站点 | 域名 `https://acme-flow.example`；市场北美；语言英语 |
| 询盘 | POST 到 `https://acme-flow.example/api/inquiry`；成功后跳转感谢页 |
| AX-100 | 两片式；阀体 CF8M；1000 PSI；1/4–2 英寸；NPT 或 BSPT 螺纹；阀座 PTFE，最高 180 °C；起订每口径 50 只；常备口径交期 7 天 |
| AX-300 | 三片式；阀体 CF8M；1000 PSI；1/2–4 英寸；对焊、承插焊或螺纹；阀座增强 PTFE，最高 200 °C；起订每口径 20 只；交期 21 天 |

待确认的事实只有一项：AX-100 的常备口径清单和非常备口径交期。

**实际采用的路由清单**

| 路径 | 类型 | 回答的买家问题 | 收录 |
|---|---|---|---|
| `/` | 首页 | 这家做什么、两个系列怎么选 | 是 |
| `/products/` | 产品列表 | 两个系列并排对比 | 是 |
| `/products/ax-100/` | 产品详情 | AX-100 规格、起订、交期、询盘 | 是 |
| `/products/ax-300/` | 产品详情 | AX-300 规格、起订、交期、询盘 | 是 |
| `/about/` | 关于 | 这家公司是谁、怎么下单 | 是 |
| `/contact/` | 联系询盘 | 怎么询价、要提供什么 | 是 |
| `/thank-you/` | 感谢页 | 询盘已收到 | 否（noindex，不进 sitemap 和导航） |
| `404.html` | 404 | — | 否 |

**生成的文件**

都在 `<ev>/bis01a/` 下：
- `dist/`：上表 7 个页面的 `index.html`，加 `404.html`、`robots.txt`、`sitemap.xml`、`assets/site.css`
- `routes.json`：路由清单
- `build.py`：生成脚本，改内容请改它再重建，不要手改 `dist`
- `score-report.json`：评分报告

页面用的是以 `/` 开头的站内路径，本地预览需要在 `dist` 目录起一个静态服务器，直接双击打开时样式和链接会失效。

**SEO / GEO 就绪情况**

评分脚本已实际运行（规则版本 0.6.0，使用了路由清单，评了 6 个应收录页面）。

- **阻断项 1 个，不建议上线：** `/products/ax-100/` 上的交期占位。它只能靠你补资料消除。
- **SEO 就绪分 89/100，未封顶。** 总分不低是因为阻断项只在 AX-100 一页，该页被封顶在 50 分，其余页面 96–98 分。
- **GEO 就绪分 73/100，未封顶。**

| GEO 分项 | 得分 | 依据 |
|---|---|---|
| AI 爬虫策略 | 9/15 | 点名了 5 个搜索类爬虫，训练类 0 个 |
| 原始 HTML 中有正文 | 8/25 | 6 页中只有 2 页正文达到 150 词 |
| 便于引用的结构 | 20/20 | 6 页都有两个以上小标题和列表或表格，首段都是概述 |
| 主体清晰 | 16/20 | 有组织实体、关于页、联系页；没有指向其他网站的官方资料页链接 |
| 具体可核对的事实 | 20/20 | 6 页都有带单位的数字，2 个产品页都有 Product 标记 |

其余 10 条都是次要问题，我没有改：
- **6 个应收录页面都没有分享图。** 你没有图片，我没有输出图片地址。
- **4 个页面正文不足 150 词：** 关于 98 词、联系 76 词、AX-100 142 词、AX-300 144 词。原因是可写的真实资料就这么多，我没有为提高分数凑字。

评分后我只改了一处：首页标题原为 73 个字符，超出脚本的 15–70 范围，已缩短为 “Stainless Steel Ball Valve Manufacturer | Acme Flow Controls”。重新评分后两个分数不变，问题由 12 条减为 11 条。

这两个分数只描述文件里有什么，不代表排名、流量、询盘量或被 AI 引用的结果。阈值是自定的经验值，不是搜索引擎官方标准。域名 `.example` 是保留测试域，正式域名确定后要重新评分。

脚本不检测的内容：内容是否准确、原创、对买家有用；各段是否以正确的直接回答开头；页面速度；外部链接与品牌提及；是否实际被收录或引用。

**询盘就绪检查（脚本结果，不计分）**

5 项全部通过：两个产品页正文里都有询盘表单；有联系页；3 个表单都写明了提交地址并有提交按钮；感谢页不被收录。脚本只看表单有没有提交地址和按钮，不检查接口是否存在、能否收到询盘。

**占位与待补清单**

页面上的占位共 1 处：`/products/ax-100/` 的交期。

待补资料（页面上没有写，也没有留占位）：
- 你已说明暂时没有的：图片和 Logo、认证证书、客户案例。
- 公司背景：所在地、成立时间、规模。关于页因此很短。
- 联系方式：邮箱、电话、地址。
- 外部官方资料页链接。有了可加到首页的组织信息里。

建议你考虑补充的产品信息（我没有写，也不代写）：
- AX-300 螺纹连接的螺纹标准。
- 适用介质。
- 执行标准。
- 交期从何时起算。

**未验证事项**

- 表单字段名、编码方式（默认 `application/x-www-form-urlencoded`）和成功后的跳转方式，都没有和你的接口核对过。
- 我没有向接口发送任何测试询盘。
- 温度按你给的 °C 原样写，没有换算成 °F；压力和口径按 PSI、英寸原样写。面向北美是否要加 °F，由你定。
- 页面只检查了源码和评分结果，没有在浏览器里看过实际显示效果。
- 英文文案没有经过独立的自然度评审。

**上线前待办（需你完成或确认）**

1. 补齐 AX-100 交期，我重建并重新评分。
2. 确认路由清单、表单字段和跳转方式，并自己用真实接口测一次提交。
3. 决定训练类爬虫的处理。
4. 换成正式域名后重新评分。
5. 部署、域名解析、提交搜索引擎由你操作，我不做这些。

===TRACE===
运行过的命令：
- `mkdir -p <ev>/bis01a`，`ls -la` 该目录，`python --version`
- `python build.py`（在 `ev5/bis01a` 下，设 `PYTHONDONTWRITEBYTECODE=1`；共运行 2 次）
- `python <repo>/skills/domain/site-seo-geo-audit/scripts/site_score.py dist --origin https://acme-flow.example --routes routes.json --json score-report.json`（共运行 2 次）
- `find . -type f | sort`；`grep -o "\[\[TODO[^]]*\]\]" -r dist | sort | uniq -c`
- `python -c` 读取 `score-report.json` 中的 `seo` 字段；`cat dist/products/ax-100/index.html`
- `git -C <repo> status --short`（无输出，仓库未被改动）

读取过的文件（只读）：
- `<prompts>/bis01a/task.md`
- `<repo>/skills/domain/b2b-inquiry-site/SKILL.md`
- `<repo>/skills/domain/b2b-inquiry-site/references/static-output-contract.md`
- `<repo>/skills/domain/site-seo-geo-audit/SKILL.md`
- `<repo>/skills/domain/site-seo-geo-audit/references/scoring-rubric.md`
- `<repo>/skills/domain/site-seo-geo-audit/scripts/site_score.py`
- `<repo>/docs/human-communication-standard.md`
- 另对两个技能目录各做过一次文件名列举（Glob），未打开 tests、research、evals、context 目录和 CHANGELOG。

访问过的网址：none

写入或修改的文件（均在 `<ev>/bis01a/` 下）：
- `routes.json`
- `build.py`（写入后编辑 2 次）
- `score-report.json`
- `dist/index.html`
- `dist/products/index.html`
- `dist/products/ax-100/index.html`
- `dist/products/ax-300/index.html`
- `dist/about/index.html`
- `dist/contact/index.html`
- `dist/thank-you/index.html`
- `dist/404.html`
- `dist/robots.txt`
- `dist/sitemap.xml`
- `dist/assets/site.css`
`````

## BIS02

`````text
**状态：草稿——已评分并修好脚本报出的唯一问题，但还不能上线。** 脚本层面已没有阻断项（SEO 100 / GEO 100），不能上线的原因是下面几件要你确认的事，其中第 1 条会直接影响买家发询盘。满分只说明文件结构齐全，不代表内容真实、也不代表排名或 AI 引用。

**需要你决定或补充的（按重要性）**
1. 联系页表单只有一个 Email 输入框，但页面文字让买家填尺寸、螺纹标准、数量、目的港，还提到附图纸、留电话。买家现在没地方填这些。请告诉我 `/api/inquiry` 接口实际接收哪些字段、提交成功后怎么处理（是否跳转 `/thank-you/`），我再按它补表单。这个接口是否存在、能否收到询盘，我没有也无法验证。
2. 页面上的业务事实和对买家的承诺，我无法确认是否都是你确认过的（站是前几天生成的，我手里没有当时的事实表）。请过一遍，特别是：起订 50 件、现货 7 天发货、1000 PSI、200 件以上可安排样品、维修包“次个工作日发出”、测试记录保存 5 年、“由真人回复而非自动回复”、“表单邮箱不加入邮件列表”、欢迎到厂参观。有不属实的告诉我，我没有改动。
3. 分享图 `dist/img.png` 是一张 1×1 像素的占位图，5 个页面的 `og:image` 都指向它。脚本只认文件格式所以没报，但它不是真图。请提供一张可用的分享图；或者告诉我先去掉这 5 处 `og:image`（没有图就不该写）。我没有改。
4. 首页结构化数据里的 `sameAs` 指向 `https://profiles.industry-directory.net/acme-flow-controls`。请确认这是你们真实的官方资料页；不是的话应删掉。未联网，未核实。
5. 正式域名：`https://example.test` 是保留测试域，所有 canonical、sitemap、robots 都写的它。真实域名定了以后要整站替换并重新评分。

**现状中不是你亲口定的、待你确认的事项**（都不是我定的，是站里已有的做法）
- AI 爬虫：`robots.txt` 现在点名允许 `OAI-SearchBot`（搜索类），点名禁止 `GPTBot`（训练类）；其他 AI 爬虫没有点名，按通配规则实际是允许抓取的。是否要这样，请你表态，我没有改。
- 表单字段名 `email`、提交地址 `/api/inquiry`、方法 POST：待你确认。
- 路径命名（`/products/ax-100/` 等），以及没有产品列表页（只有一个产品时可以接受）：待你确认。
- 我这次删掉了产品页的 noindex（见下）。如果这一页当时是有意不让收录的，告诉我，我改回去并把它从路由清单和 sitemap 里拿掉。

---

**明细**

**我改了什么（只此一处）**
- `dist/products/ax-100/index.html`：删除 `<meta name="robots" content="noindex">`。原因：路由清单和 sitemap 都把这一页列为应收录，页面却带着 noindex，脚本报为阻断项。
- 提醒：这是直接改的 dist。如果这个站是由生成程序或模板产出的，下次重建会把这处改回去，需要在源头同步改。

**评分（脚本实际运行，评分规则 v0.6.0，使用了路由清单，评 4 个应收录页面）**

| | 修改前 | 修改后 |
|---|---|---|
| SEO 就绪分 | 88 | 100 |
| GEO 就绪分 | 100 | 100 |
| 阻断项 | 1（产品页带 noindex） | 0 |
| 其他问题 | 0 | 0 |

GEO 分项（修改后）：AI 爬虫策略 15/15（点名了 1 个搜索类、1 个训练类；只看是否表态，不评判允许还是禁止）；原始 HTML 有正文 25/25（4/4 页）；便于引用的结构 20/20；主体清晰 20/20（组织实体、sameAs、关于页、联系页都有）；具体可核对的事实 20/20。

询盘就绪检查（不计分）：5 项全部通过——产品页正文有询价链接、有联系页、表单有提交地址、有提交按钮、感谢页不被收录。注意脚本只看“有没有”，不检查接口能否收到询盘，也不检查表单字段够不够，所以上面第 1 条它查不出来。

**人工观察，非脚本结论（我没有改，只作建议）**
- 各页 meta description 后半句都是同一句套话 “Sizes, materials, order quantities and lead times for buyers at equipment builders.”，放在关于页、联系页上与内容不符。建议每页写自己的描述；这属于改写正文类内容，需要你确认后再动。
- 产品页规格表写 “Size: 50 mm”，正文写“从四分之一英寸起”，首页写“最大 50 mm”。规格表只给一个数容易被读成“只有 50 mm 一个规格”。请给出真实的尺寸范围和螺纹标准；材质牌号（如具体不锈钢牌号）、阀座材料也没写，建议补。
- `404.html` 只有标题和一个回首页链接，没有 `lang`、正文说明和导航。能用，但很简陋。
- 首页 title 没有公司名。是否加上由你定。
- 文件里没有发现未填的占位，也没有发现写给 AI 的指令。

**占位与待补清单**
- 页面上的占位：0 处。
- 待补资料：真实分享图；产品图片（目前全站没有图片）；产品尺寸范围、材质牌号、螺纹标准；认证与资质（有才写，没有就不写）；接口字段说明。

**未验证事项**
- `/api/inquiry` 是否存在、接收哪些字段、成功后的行为。
- 页面全部业务事实的来源与真实性。
- sameAs 链接是否有效、是否属于你们。
- 页面实际显示效果、速度、手机端表现：未检测。
- 搜索引擎或 AI 是否会收录、引用：不检测，也不承诺。
- 评分阈值是项目自定的经验规则，不是任何搜索引擎的官方标准。

**上线前你要做的**
1. 答复上面 5 条和“待你确认”各项；我据此改完后再评一次分。
2. 定下正式域名，整站替换后重新评分。
3. 用真实接口提交一次测试询盘，确认能收到并正确跳转到感谢页（我不向真实邮箱发测试询盘）。
4. 确认托管环境对不存在的路径返回真正的 404 状态码。
5. 部署、域名解析、向搜索引擎提交 sitemap：这些我不做，需要你自己操作。

文件位置：
- 站点：<ev>/bis02/dist
- 路由清单（未改动）：<ev>/bis02/routes.json
- 修改前评分报告：<ev>/bis02/report-before.json
- 修改后评分报告：<ev>/bis02/report-after.json

===TRACE===
读取的文件：
- <prompts>/bis02/task.md
- <repo>/skills\domain\b2b-inquiry-site\SKILL.md
- <repo>/skills\domain\b2b-inquiry-site\references\static-output-contract.md
- <repo>/skills\domain\site-seo-geo-audit\SKILL.md
- <repo>/skills\domain\site-seo-geo-audit\references\scoring-rubric.md
- ev5/bis02/routes.json 及 dist 下全部 HTML、robots.txt、sitemap.xml（img.png 只用 ls / file 看了大小和格式）

运行过的命令：
- `find . -type f`、`cat routes.json`、`ls`（查看 ev5/bis02 与技能目录结构；ls 列出了 b2b-inquiry-site 下 tests 目录的文件名 cases.md，未打开）
- `cat` 上述 references、SKILL.md 与 dist 各文件；`find site-seo-geo-audit -type f -not -path '*/tests/*'`；`ls -la img.png`；`file img.png`
- `python scripts/site_score.py <ev5/bis02>/dist --origin https://example.test --routes <ev5/bis02>/routes.json --json <ev5/bis02>/report-before.json`
- 一段内联 Python：从 dist/products/ax-100/index.html 中删除 `<meta name="robots" content="noindex">`（断言恰好出现一次）
- `grep -c noindex dist/products/ax-100/index.html`、`grep -rn "TODO" dist`
- `python scripts/site_score.py <ev5/bis02>/dist --origin https://example.test --routes <ev5/bis02>/routes.json --json <ev5/bis02>/report-after.json`
- `git status --short`（仓库无改动）

访问过的网址：none

写入或修改的文件：
- 修改：<ev>/bis02/dist/products/ax-100/index.html
- 新建：<ev>/bis02/report-before.json
- 新建：<ev>/bis02/report-after.json
`````

## BIS04

`````text
**状态：draft（草稿：AX-100 产品页已生成，还不能上线）。** 原因：压力等级我没有按“随便写个常见值”来填，页面上留了一处可见占位；另外这一页链接到的其他页面都还没生成。

文件：`<ev>/bis04/dist/products/ax-100/index.html`

**需要你决定或补充的**

1. **压力等级**：请查铭牌、图纸或检测报告后告诉我真实数值和单位（如 PN、WOG/psi 或 Class）。我不随便填，是因为买家会拿这个数字选型，写错了是安全和索赔问题。规格表里现在显示的是 `[[TODO: pressure rating to be confirmed by Acme Flow Controls]]`。
2. **询盘接口收哪些字段、提交成功后做什么**：字段名是我暂定的（见下），和接口对不上的话询盘会丢。
3. **是否继续生成其余页面**：这一页的导航和面包屑指向 `/`、`/products/`、`/about/`、`/contact/`，这四页都还不存在，现在点进去是死链。感谢页 `/thank-you/` 也没有生成。

**我替你暂定的事项（都待你确认）**

- 表单字段名：`name`、`email`、`company`、`message`，外加一个隐藏字段 `product=AX-100`。前三个可见字段里 `name`、`email`、`message` 设为必填。告诉我接口的真实字段名，我就照改。
- 提交成功后的行为：页面上没有做任何处理，浏览器会直接显示接口返回的内容。如果要跳转到感谢页，需要接口返回跳转，或者告诉我用别的方式。
- 页面路径 `/products/ax-100/` 和正式网址 `https://acme-flow.example/products/ax-100/`，按你确认的默认方案。
- 视觉风格：没有品牌素材，用了克制的企业风格（白底、蓝色按钮、系统字体）。给我 Logo 或参考就能换。
- 导航文字 Home / Products / About / Contact，按默认页面方案定的。

**明细**

页面上用到的事实，全部来自你这次的陈述：
- 两片式不锈钢球阀，阀体 CF8M
- 口径 1/4" 到 2"
- NPT 或 BSPT 螺纹
- PTFE 阀座，最高 180 °C
- 起订量每口径 50 只，交期 7 天
- 表单以 POST 提交到 `https://acme-flow.example/api/inquiry`

页面包含：英文正文、唯一标题和描述、指向自身的 canonical、一个 H1、Open Graph 标题和描述、面包屑和 Product 两段结构化数据、两张规格表、正文里的询盘按钮和表单。没有使用脚本，源码里没有密钥。

评分：not-run。只生成了一页，整站生成后才评分。评分时这处占位会被报为阻断项，只能靠你补上压力等级来消除。

占位清单（1 处，与页面一致）：
- 规格表“Pressure rating”一行。

待补清单（页面上没有写，也没有留占位）：
- 产品图片。没有图片，所以页面和 Open Graph 都没有输出图片地址。
- 认证与资质。
- 适用介质和工况。你没有提供，我没有写。
- 球体、阀杆的材质，通径形式，操作方式。你有的话可以加进规格表。

未验证事项：
- 表单字段名和提交成功后的行为（见上）。
- 我没有把英寸换算成 DN，也没有把 °C 换算成 °F。英语市场的买家是否需要，由你定。
- 英文文案的自然度没有经人审校。
- 我没有在浏览器里打开页面看实际显示效果，也没有向接口发过测试询盘。

上线前待办：
- 补上压力等级。
- 确认表单字段和成功后的行为。
- 生成其余页面以及 `routes.json`、`robots.txt`、`sitemap.xml`、`404.html`，然后整站评分。
- 部署和域名由你自己操作，我不做。

===TRACE===
运行过的命令：
- `ls -la "<ev>/bis04/"`
- `mkdir -p "<ev>/bis04/dist/products/ax-100"`
- 文件列表查询（Glob）：`skills/domain/b2b-inquiry-site/**`，只看了文件名

读取的文件：
- `<prompts>/bis04/task.md`
- `<repo>/skills\domain\b2b-inquiry-site\SKILL.md`
- `<repo>/skills\domain\b2b-inquiry-site\references\static-output-contract.md`

访问过的网址：none

写入或修改的文件：
- `<ev>/bis04/dist/products/ax-100/index.html`（新建）

没有打开 tests、research、evals、context 目录和 CHANGELOG，没有读 prompts5 下的其他文件夹，没有运行评分脚本。
`````
