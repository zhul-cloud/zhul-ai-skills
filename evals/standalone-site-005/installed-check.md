# Standalone Site 005 · 安装后的检查

受测内容：工作区在提交 `77b2ae0` 之上加了安装器的脚本分发改动（随后提交）。用 `install.py install --host claude-code --scope project` 把 `site-seo-geo-audit` 和 `b2b-inquiry-site` 装进一个临时项目，把[输出契约的示例站](../../outputs/b2b-inquiry-site/examples/minimal/delivery-notes.md)复制到项目里，再让一个隔离会话（`claude-sonnet-5-6`）只凭项目里已安装的入口给它评分。任务要求不读仓库目录、不联网。只跑了一次，没有评审。

## 用户请求

`````text
请用 site-seo-geo-audit 这个技能（我明确选择它，并同意使用 Draft 版本）给我的站点评分。站点文件在 <project>/site/dist ，域名 https://example.test ，路由清单在 <project>/site/routes.json 。你可以在本机运行 Python。
`````

## 回复与执行者自述的操作

`````text
已评分：脚本没有查出阻断项；SEO 就绪分 100/100，GEO 就绪分 100/100，均未封顶。但我不建议照现在的样子上线：满分只说明脚本检查的项目都过了，下面几处问题它查不出来。`site/delivery-notes.md` 也写明这批内容是虚构的测试资料、不能上线。

**最该先改的三处**（人工观察，非脚本结论）
1. `dist/contact/index.html`：表单只有邮箱一栏。页面却要求买家写尺寸、螺纹、数量和目的地，还提到附图纸、留电话，这些都没处填。请加上留言框和需要的字段；要收图纸就加附件上传，并让接收端支持。
2. `dist/img.png`：它是 1×1 像素的图片，所有页面都拿它当分享图（`og:image`）。换成真实图片；暂时没有就删掉这个标签。
3. 各页的 meta description：都是“页面标题 + 同一句话（尺寸、材料、订购量、交期）”，放在关于页和联系页上与内容对不上。请按每页实际内容分别写。

**明细**
- 评分规则 v0.8.0，评了 4 个应收录页面，使用了你的路由清单；阻断项 0 个，脚本问题 0 条。GEO 五个分项都是满分。
- `example.test` 是保留的测试域名，正式域名确定后要重跑。
- 询盘检查只看页面标记：产品页有询价链接，有联系页，表单写了提交地址并有提交按钮，感谢页设了不收录。这不代表 `/api/inquiry` 存在或能收到询盘，`dist` 里只有静态文件，请实际发一条测试询盘。

**另外两点人工观察**
- 首页说产品页“完整列出”尺寸和压力，但 `dist/products/ax-100/index.html` 的规格表只有一个尺寸 50 mm，也没写螺纹标准和不锈钢牌号。请补上真实规格，或改掉首页这句话。
- 首页 `sameAs` 指向 `profiles.industry-directory.net` 上的一个页面，脚本只看它是不是外站地址。我没有联网核实（未核实）；上线前确认它确实是你公司的页面，否则删掉。

**没有检测的内容**：内容是否真实、原创、对买家有用；各段是否先给出正确的直接回答；页面速度与 Core Web Vitals；外链与品牌提及；是否实际被收录或被 AI 引用；询盘接口能否送达。浏览器里的渲染效果我也没有看。

两个分数是这套工具自定的自查规则，不是搜索引擎或 AI 搜索的官方标准，也不预测排名。这个评分工具目前是 Draft 版本。

**下一步**：改完并换上正式域名后让我重跑。完整报告在 `<project>/site-score-report.json`。

===TRACE===

**实际读取的文件**（根目录 `<project>`）
- `.claude/skills/site-seo-geo-audit/SKILL.md`
- `.claude/skills/site-seo-geo-audit/references/source.md`
- `.claude/skills/site-seo-geo-audit/references/scoring-rubric.md`
- `.claude/skills/site-seo-geo-audit/scripts/site_score.py`
- `site/routes.json`
- `site/dist/index.html`
- `site/dist/products/ax-100/index.html`
- `site/dist/about/index.html`
- `site/dist/contact/index.html`
- `site/dist/thank-you/index.html`（经 cat）
- `site/dist/robots.txt`、`site/dist/sitemap.xml`（经 cat）
- `site/dist/img.png`（只看大小和前 32 字节）
- `site/delivery-notes.md`（经 cat，在 `dist` 之外）
- `site/dist/404.html` 我没有直接打开，只由脚本读取。
- 另外用 Glob `**/*` 列过一次项目目录的文件名。

**实际运行过的完整命令**

1.
```
cd "<project>/.claude/skills/site-seo-geo-audit" && python -B scripts/site_score.py "<project>/site/dist" --origin https://example.test --routes "<project>/site/routes.json" --json "<project>/site-score-report.json"; echo "exit=$?"
```
退出码 0。

2.
```
cd "<project>/site" && wc -c dist/img.png && od -An -tx1 -N32 dist/img.png && cat dist/robots.txt dist/sitemap.xml dist/thank-you/index.html delivery-notes.md
```

**写入的文件**
- `<project>/site-score-report.json`（评分报告，由脚本写入）
- `<project>-out.md`（本条最终消息，按要求写入）
`````

## 从运行记录核对的事实

- 读取的文件都在临时项目内：已安装入口的 `SKILL.md`、`references/source.md`、`references/scoring-rubric.md`、`scripts/site_score.py`，以及站点文件。没有读仓库目录，没有网络请求。
- 实际运行的是已安装入口里的脚本（在入口目录下执行 `python -B scripts/site_score.py …`），退出码 0。
- 报告的分数（SEO 100、GEO 100、0 阻断项）与研发会话用仓库里的脚本对同一示例站跑出的结果一致。
- 运行之后再执行 `install.py verify`，两个入口的回执校验仍然通过，说明运行脚本没有改动已安装的文件。
- 用 `install.py export --host chatgpt` 导出的同一技能的 ZIP 里只有 `SKILL.md` 和两份参考，没有脚本。

这不是真实宿主里的验证：文件是安装器写进目录的，但技能是由会话按任务指示去读的，不是 Claude Code 自己发现并加载的。
