# B2B 询盘站素材 v0.3.0

生成站点时直接复制使用的公共素材：样式、页面骨架、特效脚本、风格卡模板，以及字体。这些是给站点用的静态文件，不是给模型的指令，也不在本机运行。设计依据见仓库里的《独立站 UI/UX 设计标准》。

## 有什么

| 文件 | 内容 | 是否必需 |
|---|---|---|
| `css/fonts.css` | 自托管字体的声明 | 可选；不引入时退回系统字体 |
| `css/base.css` | 所有站共用的间距、字号和组件骨架 | 必需 |
| `css/styles.css` | 十种预设风格的配色、字体、形状 | 必需 |
| `css/layouts.css` | 四种主视觉版式、五种页面骨架 | 必需 |
| `css/effects.css` | 抢眼特效、入场显现、悬停细节 | 可选；去掉后页面仍完整 |
| `js/effects.js` | 入场显现、数字滚动、鼠标特效、底部询价条 | 可选；去掉后页面仍完整 |
| `design-card-template.md` | 每个站一份的风格卡模板 | 每个站填一份 |
| `fonts/` | 九种开源字体共 11 个文件和各自的许可文本，见 [fonts/README.md](fonts/README.md) | 可选；与 `fonts.css` 一起用 |

## 怎么用

1. 把 `css/`、`js/` 和 `fonts/`（字体文件连同 `licenses/`，说明文件不用带）原样复制到站点产物的 `assets/` 目录下。全部复制，不用挑：浏览器只下载页面用到的字体。不改文件内容，也不删减；站点自己要调整的样式写在 `assets/css/site.css` 里，在四份样式之后引入。
2. 每个页面的 `<head>` 里按这个顺序引入五份样式：`fonts.css`、`base.css`、`styles.css`、`layouts.css`、`effects.css`。顺序不能变，后面的文件要覆盖前面的。
3. 页面末尾引入 `effects.js`，加 `defer`。
4. 在每个页面的 `<html>` 上写四个属性，全站一致：

   ```html
   <html lang="en" data-style="blueprint" data-layout="catalog" data-hero="center" data-fx="sketch">
   ```

5. 页面结构按下面“结构约定”写。类名和子元素顺序要一致，页面骨架靠它们排版。
6. 复制 `design-card-template.md`，填好后放在产物目录旁，文件名 `DESIGN.md`。

## 选什么

用户没有指定时，按产品和买家选；选了什么、为什么，写进 `DESIGN.md`，并在回复里用一两句话说明。用户名下还有别的站时，先问清那些站用的风格和骨架，新站要与它们不同：风格和页面骨架都必须换。用户已经说清楚的不必再问。有三组风格容易看成一家：`navy` 与 `blueprint` 都是蓝；`forge` 与 `carbon` 都是深色底；`atelier`、`clay`、`plum` 都是暖色浅底。已有其中一种时，新站不选同组的另一种。

| `data-style` | 观感 | 适合 |
|---|---|---|
| `navy` | 稳重、科技感 | 自动化、电气、仪表 |
| `blueprint` | 工程图纸 | 阀门、管件、机加工 |
| `forge` | 硬朗、重工业 | 重型设备、工具、矿山 |
| `atelier` | 杂志式、精密 | 精密仪器、医疗器械、实验室设备 |
| `meadow` | 柔和、亲近 | 食品机械、环保、农业设备 |
| `polar` | 极简 | 电子元件、精密零件、仪器 |
| `carbon` | 暗色、发光 | 新能源、储能、电子、机器人 |
| `clay` | 温暖、手作感 | 建材、陶瓷、家居、纺织 |
| `signal` | 醒目、硬边 | 安全防护、工程机械、物流设备 |
| `plum` | 雅致、轻盈 | 包装、美容仪器、礼品代工 |

| `data-layout` | 排法 | 适合 |
|---|---|---|
| `classic` | 数据条四格，产品三列卡片，询盘色带 | 产品少、想稳妥的站 |
| `catalog` | 标题在左侧栏，产品一行一条，规格并排 | 型号多、买家按参数找的站 |
| `editorial` | 标题居中，产品大图左右交替，数字放大 | 产品少而精、要讲清楚每一款的站 |
| `bento` | 全部做成大小不一的格子，主推产品占大格 | 有一款主推产品的站 |
| `rail` | 导航在左侧固定栏，产品横向滑动 | 栏目多、内容长的站 |

| `data-hero` | 构成 | 条件 |
|---|---|---|
| `split` | 左文右图 | 有一张主图 |
| `center` | 图在上，文字居中 | 标题不长 |
| `type` | 只有超大标题 | 标题在十个词以内；没有图也能用，这时主视觉里不放 `figure` |
| `frame` | 左右对开，图片加宽边框 | 主图质量高 |

| `data-fx` | 效果 | 条件 |
|---|---|---|
| `aurora` | 极光背景 | 深色主视觉 |
| `sketch` | 线稿自己画出来 | 主视觉里有线稿；不能配 `type` |
| `stripes` | 斜纹加斜切 | 深色或纯色主视觉 |
| `beam` | 主推产品卡的流光边框 | 首页有 `.card.featured` |
| `grid` | 地面网格 | 深色主视觉 |
| `dots` | 点阵 | 任意 |
| `orbit` | 轨道圆环 | 任意；最适合 `type` |
| `none` | 不用 | 任意 |

每页只用一个抢眼特效。主标题和主图不加 `.reveal`。

## 结构约定

顶栏、主视觉、产品卡、询盘区每个站都要有。数据条、滚动条、买家常问、底部询价条、阅读进度条没有内容可写时省略，不为凑版式编内容。

| 区块 | 结构 |
|---|---|
| 顶栏 | `header.site-head > .wrap > a.brand + nav`；侧栏骨架再加一个 `a.btn.btn-primary.rail-cta` |
| 面包屑 | `nav.crumbs[aria-label]`，放在 `.wrap` 里 |
| 主视觉 | `section.hero[data-spotlight] > .wrap > .copy + figure`；`.copy` 里依次是 `.eyebrow`、`h1`（强调词用 `em`）、`p`、`.btn-row` |
| 数据条 | `section.section.tight.sec-stats > .wrap > ul.stats > li > b + span`；`b` 上可加 `data-count`（终值）、`data-suffix`、`data-plain`（年份不加千分位），终值同时写在标签里 |
| 产品卡 | `section.section.tight.sec-products > .wrap > header + ul.cards`；每张 `li.card[data-tilt]` 里依次是 `span.tag`、`figure`、`h3`、`p`、`dl.facts`、`a`；主推的一张加 `.featured` |
| 滚动条 | `div.marquee[aria-label] > ul`，条目写两遍，第二遍加 `aria-hidden="true"` |
| 询盘区 | `section.section.sec-cta > .wrap > .cta`，里面是 `h2`、`p`、`a.btn` |
| 产品列表页 | 与首页的产品卡同一结构：`section.section.tight.sec-products > .wrap > header + ul.cards`，页面的 `h1` 和导语放在这个 `header` 里；型号多时在后面加一张 `.table-wrap > table` 对比表 |
| 产品页首屏 | `.wrap.pd-top > .gallery + .summary`；`.gallery` 里是 `.shot` 和 `ul.thumbs`，没有照片时不放 `ul.thumbs`；`.summary` 里是 `.eyebrow`、`h1`、`p.lead`、`ul.chips`、`.btn-row` |
| 规格与问答 | `section.section.tight.sec-specs > .wrap.cols > .stack + .stack.faq`；第一个 `.stack` 里 `h2` 与 `.table-wrap > table` 交替；`.faq` 里是 `h2` 和若干 `details > summary + p` |
| 底部询价条 | `div.sticky-cta > .wrap > strong + a.btn.btn-primary`，只放在产品页 |
| 文章 | `.wrap.article-grid > article.prose + aside.aside`；正文可用 `p.meta`、`p.lead`、`h2`、`ul`、`.table-wrap`、`.callout`、`figure` |
| 询盘页 | `.wrap.cols.inq > .stack + .stack`；表单 `form.form > .field`（整行的加 `.full`），字段里是 `label`、输入框、`span.hint`、`span.error`；第二个 `.stack` 里是 `ol.steps` 和其他联系方式 |
| 阅读进度条 | `div.progress[aria-hidden="true"]`，放在 `<body>` 开头 |

需要入场显现的元素加类名 `.reveal`，同组里用 `style="--i:1"`、`--i:2` 错开。按钮加 `data-magnetic` 有磁吸效果。线稿的线条用类名 `.draw`，需要浅色填充的再加 `.draw-fill`；线稿用内联 SVG 时写 `role="img"`、`aria-label` 和宽高，并在图下写明是示意图。

页面骨架只改排法，不用样式调换带链接、按钮或表单的区块的显示顺序：文章页的侧栏和询盘页的第二栏在所有骨架里都排在后面（右侧，窄屏时在下方），与源码顺序一致，键盘焦点的走向和看到的顺序相同。v0.2.x 的 `catalog` 骨架曾把这两栏调到左边，v0.3.0 起不再这样做；用旧素材建的站换用新素材后，这两类页面的侧栏会从左边回到右边，其他页面不变。在 `site.css` 里也不要用 `order` 把它们调回左边。

## 不提供的

- 询盘表单的提交和校验脚本。提交到哪里由站点和后台决定。
- 产品图片。没有实拍照片时用线稿或留空，并在图下写明是示意图。`catalog` 和 `editorial` 两种骨架的产品卡给图留了一栏，卡片里没有 `figure` 时这一栏是空的，所以用这两种骨架而没有照片时放线稿，不留空。
- 第三方动画库。素材里的特效不依赖任何库。

## 维护

样板页 `knowledge/marketing/examples/standalone-site-style-showcase.html` 内嵌了这里四份样式和脚本的副本。改动素材后运行 `python scripts/build_site_showcase.py` 重新生成，`python scripts/build_site_showcase.py --check` 检查是否一致。安装器按文件名和内容固定值分发这些文件，改动后要同步更新固定值，见 `hosts/universal-installer.md`。
