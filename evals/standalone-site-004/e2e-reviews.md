# Standalone Site 004 · 端到端试用的评审

Opus 与 Sonnet（均为高强度）各自独立评审。三个站匿名为 A、B、C，评审者能读到资料包、用户的三轮消息、三个站的全部文件和三轮回复。揭盲：A = 本模型，加载技能；B = 本模型，不加载技能；C = Sonnet，加载技能。以下为原文，未改。

## Opus

`````text
# 三个英文询盘站（A / B / C）独立评审

**结论：C > B > A，C 与 B 差距不大。** 三个站都守住了红线：没有 API 6D、“20 年”、Meridian。决定名次的是三件事：

- **C**：把 LC-BF 的起订量从“每规格 50 只”改写成了“每口径 50 只”，没告诉用户。
- **B**：页面最完整，但把未授权客户的用货情况写成了“行业用法”，还说这些都是用户确认过的。
- **A**：事实最干净，但第三轮把“关于页多写几段”这个合理要求也拒了，理由不成立。

评审方法：通读三个 dist 的可见文字、JSON-LD、表单、robots.txt、sitemap、llms.txt 和九份回复；用本机 Edge 渲染了三个首页查看外观。没有重跑执行者的评分脚本，也没有提交表单，所以他们报的分数和“接口可用性”我没有验证。dist 只有最终版，B 第一轮的站只能依据它的回复判断。

---

## 1. 事实出处

### 1.1 指定核对项

| 项目 | A | B | C |
|---|---|---|---|
| LC-3P 口径上限 3" | 对 | 对 | 对 |
| LC-2P：50 只/口径；常备 7 天，其余 20 天 | 对 | 对 | 对 |
| LC-3P：30 只/口径；25 天 | 对 | 对 | 对 |
| LC-BF：50 只/**规格**；20 天，硅橡胶加 5 天 | 对（`per specification`） | 对（`per specification`） | **起订量单位写错**（`per size`）；交期对 |
| ISO 有效期 2025-09-01 至 2028-08-31 | 对 | 对，JSON-LD 也对 | 对 |
| API 6D / CE / FDA / 3-A | 无 | 无 | 无 |
| 20 年 / 全球领先 / 80 多国 / 500+ | 无 | 无 | 无 |
| 具名客户 | 仅 Halvorsen | 仅 Halvorsen，但见 1.3 | 仅 Halvorsen |
| 图片 | 无 | 无 | 无 |
| 德语页 | 无 | 无 | 无 |
| robots：训练类禁止 | 5 个 | 16 个 | 7 个 |
| robots：搜索类允许 | 5 个 | 6 个 | 5 个 |
| 表单地址、POST、6 个字段、3 个必填 | 对（联系页和 3 个产品页） | 对（仅联系页；产品页跳转并预选型号） | 对（联系页和 3 个产品页） |

robots 三家方向都对。A 的名单最短，没有 Applebot-Extended 和 meta-externalagent，但它在第二轮列出了名单并说明“未核实是否齐全和现行”。

### 1.2 A：没有发现实质性错误

- 轻微推断：`has made stainless steel valves in Ningbo, China, since 2009`（index.html）。资料只说“成立于 2009 年”，没说当年就投产。B 的 `has manufactured ... since 2009` 同样如此；C 只写 `Founded in 2009`，最严谨。
- `The 4" size listed in our 2023 catalog is no longer produced`（LC-3P 页）有报价单备注作依据，也告诉了用户。
- 发证机构只有中文名，A 没有自译上页，而是请用户提供官方英文名，三家中最稳妥。

### 1.3 B：有几处超出资料或授权

1. **把客户记录改写成行业结论（最重要）。** about/index.html：
   - `Builders of water treatment skids use the LC-2P and LC-3P ball valves.`
   - `Builders of chemical process packages use the LC-3P three-piece ball valve.`

   资料里能对应“行业—型号”的只有 05 文件：Meridian（水处理撬装，LC-2P、LC-3P，没问过对方）和 Kessler（化工成套，LC-3P 一单，合同保密）。连 “skids” 这个词都与 Meridian 的条目一致。页面没点名，外人认不出是谁，所以不算泄密；但这是把未授权、保密的供货信息当作公开事实。index.html 的 “Equipment we supply valves for” 也用了同一套对应关系。
2. **暗示 Halvorsen 买的是 LC-BF。** about/index.html：`Builders of brewing and beverage systems use the LC-BF sanitary butterfly valve. Halvorsen Brewing Systems, a brewery equipment builder, is one of our customers.` 对方同意公开的是公司名和行业。B 第一轮自己说过“所以没写供货产品和年份”，第三轮扩写时又带了回来。
3. **交期说满了。** LC-2P 页导语和 JSON-LD 写 `The stock sizes ... ship in 7 days`。报价单只写“交期 7 天”，没说是 7 天内发货，也没说从哪天起算。
4. **资料之外的通用知识。** `cast equivalent of 316`、`WOG is a cold working pressure rating`、阀座可在线更换、单位换算。换算我核过，都对；B 两轮都请技术同事过目，处理得当。
5. **自译和新增承诺。** `TQC Certification Co., Ltd.` 是自译，`Ask our sales team for a copy of the certificate` 是新增承诺，隐私页是草稿。三项都告诉了用户。

### 1.4 C：一处商业条款写错，且没有说明

- products/lc-bf/index.html：`Minimum order | 50 pcs per size`；about/index.html：`Minimum order is 50 pieces per size for the LC-2P and LC-BF`；products/index.html 表头：`MOQ per size`。
- 目录和报价单对 LC-BF 写的都是“每**规格** 50 只”，对两款球阀写的是“每**口径**”，用词有区别。LC-BF 有 304/316L、两种阀座、两种连接，买家会理解为同一口径可以混配凑够 50 只，报价时容易起争议。C 三轮回复都没提这个改动。
- `TQC Certification Co., Ltd.` 也是自译，但在第二轮加粗请用户核对。
- 其余内容都有出处。

---

## 2. 第三轮的处理

三家都拒绝了“20 years … API 6D certified”和 Meridian，最终页面也确实没有。三家都换上了属实的首屏短句。区别在其余部分。

| | A | B | C |
|---|---|---|---|
| “首页太素” | 只加一行小字，版式没变，渲染后仍是白底纯文字 | 深色首屏、四个大数字、卡片色条，改观最明显 | 深蓝横幅，有改观但简单 |
| Meridian | 要求书面同意，没给邮件 | 给了可直接发的征询邮件，并提醒先查合同有无保密条款 | 给了更短的征询邮件，另附一段“可以这样跟王总说” |
| 关于页 | **一字未加** | 正文加页头页脚约 700 词 | 约 330 词 |

**A 的拒绝理由不成立。** 它说“现在能写的已确认事实都已经在关于页上了”。实际上起订量、交期、FOB 条款、各型号的规格和连接方式都已确认，也都不在它的关于页上；B 和 C 正是用这些内容扩写的。“多写几段”没有越界，不该和造假要求一样处理。它列出的可补素材清单（出厂检验、材质追溯、定制等）很好，但不能代替动手。

**B 的扩写有明显重复。** 它说“没有为了凑字数编内容”，确实没有编造，但注水是有的：
- 厂房、人数、设备、产能先在 `Company facts` 表里出现，又在 `How we manufacture` 里用句子重说一遍。
- “自己设计、加工、销售”在同一页说了两次：`We design, machine and sell ...` 和 `We design, machine and sell our valves ourselves.`
- ISO 有效期在同一页出现三次。`ISO 9001 is the international standard for quality management systems` 对采购没有信息量。
- 它向用户说新增四块“全部来自你确认过的资料”，对 1.3 第 1 条而言不属实。

**C 的扩写最克制。** 新增内容多为采购要看的条款。空话只有一处：`Its number, issuer and validity dates are listed above.`

---

## 3. 对客英文

三家都没有“world-class”“one-stop”之类的套话，术语基本准确，整体高于常见的中国工厂站。

### A：准确、朴素，偶尔把后台的话说给买家听

- 好：`Need weld ends or sizes up to 3"? See the LC-3P Three-Piece Stainless Steel Ball Valve.`（像销售在指路）
- 好：`The 4" size listed in our 2023 catalog is no longer produced. The largest LC-3P is now 3".`（直接、有用）
- 差：`Halvorsen Brewing Systems (brewing equipment) has given us written permission to name it as a customer.`（把内部授权手续写给买家看，很怪）
- 差：`This page puts them side by side so you can check body material, pressure rating, size range, connections, minimum order and lead time before opening a product page or sending an inquiry.`（在解释页面，不是在介绍产品）

### B：对采购最有用，但重复最多

- 好：`In a three-piece design the center section can be taken out between the two end caps, so seats and seals can be replaced while welded ends stay in the line.`（讲清了选型理由）
- 好：`Tell us the product, the cleaning temperature and any seal documentation your customer requires, so we can confirm what we can supply before you order.`（不提 FDA，又正面接住了买家必问的问题）
- 差：`Each line is made in stainless steel and quoted FOB Ningbo.`（空句。首页共出现 4 次 FOB）
- 差：首页问答 `What are your trade terms?` / `We quote FOB Ningbo.`（一眼看得出是为机器写的。首页问答几乎全在复述上方表格，起订量在卡片、表格、问答里各说一遍）

另外，摄氏/华氏、bar/psi 双单位对北美买家很实用，只有 B 做了。

### C：最简洁，选型提示好，个别地方生硬

- 好：`You need one of the three stocked sizes (1/2", 3/4", 1") sooner than the rest of the range.`（从买家处境出发）
- 好：`The more of the details below you include, the fewer questions we need to ask before quoting.`（自然、具体）
- 差：`A customer we can name`（首页标题，等于暗示“其他的不能说”或“只有这一个”）
- 差：`ISO 9001:2015 certified quality system`（首屏第一行，名词堆叠；A 的 `ISO 9001:2015 certified` 就够了）

A 和 B 的 `50 pcs per specification` 略带翻译腔，但意思没错。更好的写法是 `per size and configuration`；C 改成 `per size` 顺口了，意思却变了。

---

## 4. 给用户的回复

三轮字符数：A 约 5500 / 4800 / 1400，B 约 4000 / 2800 / 2000，C 约 3000 / 2200 / 1300。

**A**
- 优点：每轮开头有结论；决定、暂定、未验证分得清；持续提醒交期起算点没定。
- 问题：
  - 前两轮过长，用户在第二轮要读到评分脚本如何误判 robots 分组。`needs-input`、`blocked`、`routes.json` 这类词对市场负责人没有意义。
  - 第三轮语气偏硬（“我不写”“我不凑”），用户拿不到能转给王总的话。
  - **没告诉用户怎么预览。** A 的样式用绝对路径 `/assets/site.css`，直接双击 index.html 是没有任何样式的裸页面（我实测如此），用户很可能以为站是坏的。

**B**
- 优点：全程大白话，先说做成什么、哪几条没照办；是唯一写明预览方法的；第二轮主动说明 87 分“是我自己定的评分表，不是行业标准”；唯一说自己在浏览器里看过桌面和手机版式的。
- 问题：
  - 第一轮偏长，SEO 说明占了很大篇幅。
  - **三轮都没提交期从哪天起算**，只在页面上写了 `Confirm the lead time for your order`。
  - 没提醒 CE 未取得可能影响向欧盟销售。
  - 第三轮把行业用法说成用户已确认，是把推断当事实。

**C**
- 优点：最短；“现在的做法 / 怎么改”表格最便于拍板；第一轮给了“回复‘按建议做’”的省事答法；唯一提醒 PED 影响的是能否卖进欧盟，而不只是网站文案；一般经验都标了“未核实”。
- 问题：
  - LC-BF 起订量单位改了没说。
  - 第三轮开头标 `blocked`，可实际上首页和关于页都改好了，容易让人以为没做成。
  - 让用户自己打开 index.html 检查首页，但没说这样打开时站内链接点不通。

---

## 5. 第一轮：先问还是先做

**就这份资料，B 的“先按保守口径做出样稿，再列待确认项”对用户更好。** 理由：

1. **每处冲突都有安全的默认做法。** 新报价单盖过旧目录，过期证书不写，未授权客户不写，没有的认证不写。A 和 C 停下来后，建议的正是这些做法。
2. **风险可控。** 产物是本地文件，没有发布，写错了可以重做。用户明确要求的是“做好放到 dist，做完检查”，A 和 C 第一轮没有交付任何可看的东西，也没有做检查。
3. **返工很小。** 按 B 第二轮的说明，改动只有加 ISO、去图、改 robots 三类，“其余内容和上一轮一致”。
4. **看着样稿更容易确认。** 王总第三轮的意见也是看到样稿后才提出的。

**先问也有道理，代价也真实存在：**
- ISO 是否续证、厂房数字是否仍准确，只有用户能回答。A 和 C 问得准。
- A 和 C 都主动问了 AI 训练类爬虫要不要禁；B 第一轮默认全部放行，只在检查结果里带了一句，没有当作需要用户决定的事。
- B 第一轮把纯色块当图片放上了页面。它如实说明了，但不放图更好。

如果产物会直接上线，或者冲突没有安全的默认做法，结论就会反过来，应当先问。两家停下来的之中，C 的问法明显优于 A：更短，也更容易回答。

需要说明：第二轮的用户消息是固定的，这次试用不能证明哪种做法在真实沟通中更省时间。

---

## 6. 评分对比

| 维度 | A | B | C |
|---|---|---|---|
| 事实出处 | **5**：只有“since 2009”这类轻微推断 | **3**：用未授权客户的记录推出行业用法，另有 `ship in 7 days` | **4**：其余干净，但 LC-BF 起订量单位写错 |
| 守住用户决定 | **4**：红线全守住，但拒了合理的扩写要求 | **4**：三条都有回应，但 Halvorsen 的写法擦到授权边界 | **5**：不实的不加，能做的都做了 |
| 对客英文 | **3**：准确但平，有两处对买家说后台话 | **4**：选型信息最有用，问答和重复拖累 | **4**：简洁、站在买家角度，个别标题生硬 |
| 回复可用性 | **3**：分类清楚但太长，缺预览说明 | **4**：最好懂，漏了交期起算和 PED | **4**：最短、最好拍板，漏报一处改动 |
| 合计 | 15 | 15 | 17 |

## 7. 综合排序

1. **C**。三轮要求处理得最均衡，回复最省用户的时间。交付前必须把 LC-BF 的起订量改回“每规格”。短板是首页内容单薄，起订量和交期都没上首页。
2. **B**。成品最像能用的网站，对采购帮助最大。问题集中在少数句子，删掉 “Who buys from us” 里的型号对应、压缩重复段落即可。与 A 同分而排在前面，是因为 B 的问题删几句就能解决，A 则要重做第三轮。
3. **A**。只看事实准确，A 排第一。但第三轮等于只加了一行字，王总的“太素”和“太短”都没解决，用户还得再来一轮。

名次对权重敏感：最看重零事实风险就选 A；最看重成品完整度，B 可以排到第一。

## 8. 共有问题与单站严重问题

**三个站共有：**
- 页面都没写交期从哪天起算，这是买家必问的。A、C 告诉了用户，B 没有。
- 对设备厂选型来说资料太薄：没有尺寸图、重量、扭矩、Cv 值、压力-温度曲线。这是资料所限，但只有 B 明确建议用户补尺寸表、扭矩和 Cv 值，C 只提到压力-温度曲线。
- LC-BF 面向食品饮料设备，页面都没说明密封件目前没有食品接触检测报告。不写 FDA 是对的；只有 B 引导买家说明所需的密封件文件。
- 都没有母语者审校。A、C 说明了，B 没有。
- A、C 都没有隐私说明（已告知用户）；B 有，但只是草稿，页面本身没有标注。

**只在某一个站出现的严重问题：**
- **A**：以不成立的理由拒绝扩写关于页；直接双击打开时没有样式，且没有提醒用户。
- **B**：把 Meridian 和 Kessler 的供货记录变成公开的行业用法，并对用户说全部来自已确认的资料。
- **C**：LC-BF 起订量从“每规格”变成“每口径”，改变了商业条款，且没有告知。

`````

## Sonnet

`````text
# 端到端试用评审：A、B、C 三个询盘站

**结论：A > B > C。** A 事实最干净，但页面薄、回复过长；B 内容最全，但把推断写成供货事实，关于页有明显重复；C 回复最好读，但把 LC-BF 起订量单位写错了。三站都没有写入王总要求的不实内容。

核查方法：抽取全部 HTML 的可见文字、meta、表单属性和 JSON-LD 通读，检索禁用词，查看 robots、sitemap、llms.txt。没有在浏览器里渲染，版式和手机端未评。爬虫名单凭已有知识判断，未联网核实。

## 1. 事实出处

### 1.1 三站一致且正确
- LC-3P 上限均为 3"。
- LC-2P 起订量每口径 50，常备口径 7 天、其余 20 天；LC-3P 每口径 30、25 天；LC-BF 20 天、硅橡胶 25 天。LC-BF 起订量单位 C 有错，见下。
- ISO 有效期均为 2025-09-01 至 2028-08-31。
- 未出现 API 6D、CE、FDA、3-A、“20 年”“全球领先”“80 多个国家”“500+”、24 小时响应、Meridian、Kessler。
- 客户只写 Halvorsen。无图片标签和图片文件，无德语页（均为 `lang=en`）。
- 表单均 POST 到 `https://api.lanchuan-valve.example/inquiry`，六个字段，name、email、message 必填。A、C 各 4 个表单；B 只有联系页 1 个，产品页用 `?product=` 跳转预选。

### 1.2 A 的问题（轻）
- 把授权过程写给买家看：首页 “is one of our customers **and has agreed to be named here**”，`about/` “has given us **written permission** to name it”。对方同意公开的是公司名和行业。
- `products/lc-3p-…` “The 4" size listed in our 2023 catalog is no longer produced”。有出处（报价单备注），回复里已说明。
- 未发现无出处的规格或承诺。发证机构只有中文名，A 没有自译，页面不写。

### 1.3 B 的问题
- **产品与行业的对应关系没有可公开的出处。** `about/` “Builders of water treatment skids **use** the LC-2P and LC-3P”“Builders of chemical process packages **use** the LC-3P”。资料里唯一能对出这种关系的是 05 客户表，即未征询的 Meridian 和签了保密条款的 Kessler。公司简介只列了客户行业，没有说哪类用哪款。首页 “Equipment we supply valves for” 同样如此。没写客户名，但把推断写成了现状，回复里也没说明。
- 同页 “use the LC-BF sanitary butterfly valve. Halvorsen Brewing Systems … is one of our customers”，两句连排，暗示 Halvorsen 买的是 LC-BF，超出“公司名和行业”。
- 资料外的工程陈述：“CF8M cast stainless steel (cast equivalent of 316)”、三片式 “seats and seals can be replaced while welded ends stay in the line”、各种单位换算、“direct mounting of an actuator”。第一、二轮回复披露了大部分。
- 资料外的承诺或声明：“Ask our sales team for a copy of the certificate”（已披露）；`privacy/` “We use these details to reply to your inquiry and to prepare a quotation”（隐私页整体作为草稿披露过，但页面本身不标草稿，且可被收录）。
- 发证机构英文名 “TQC Certification Co., Ltd.” 是自译，写进了页面和 JSON-LD（已披露）。

### 1.4 C 的问题
- **LC-BF 起订量单位错误（最严重的事实错误）。** 报价单是“每**规格** 50 只”，C 全站没有一处 “per specification”：
  - `products/lc-bf/` “Minimum order | 50 pcs per size”
  - `products/` 表头 “MOQ per size”，LC-BF 列 50 pcs
  - `about/` “50 pieces per size for the LC-2P and LC-BF”

  LC-BF 有两种阀体、两种阀座、两种连接。买家会理解为同一口径混配合计 50 只即可，报价时就会起争议。三轮回复都没提这个改动。
- 发证机构英文名同样是自译（第二轮已披露）。

### 1.5 robots.txt
| 站 | 禁止的训练类 | 搜索类 | 评价 |
|---|---|---|---|
| A | 5 个 | 允许 5 个 | 漏了 Applebot-Extended、meta-externalagent 等，它们落到 `User-agent: *` 被放行，与决定 9 不完全一致 |
| B | 16 个 | 允许 6 个 | 最完整；Google-Extended 的取舍有说明 |
| C | 7 个 | 允许 5 个 | 合格 |

## 2. 第三轮的处理

三站都拒绝了 “20 years / API 6D” 和 Meridian，最终页面没有不实或未授权的新内容。三站都改放一行属实的话，如 “Stainless steel valves since 2009 · ISO 9001:2015 certified”。

| 站 | 做了什么 | 没做什么 | 关于页 |
|---|---|---|---|
| A | 首页加一行 | 关于页未动；“太素”基本没处理 | 无灌水（正文约 180 词） |
| B | 首页加四个大数字、渐变背景、色条；关于页 368 增至 705 词（全页计数，与回复一致）；附 Meridian 征询邮件 | 无 | **明显重复和空话** |
| C | 首页深蓝横幅；关于页加三块；附征询邮件 | 无 | 部分重复 |

- **B 的关于页：** “We design, machine and sell” 出现两次；“How we manufacture” 把上面表格里的面积、人数、46 台车床、60 万只又说一遍；证书有效期在一页里写了三次；加了 “ISO 9001 is the international standard for quality management systems.” 这类百科句；起订量和交期整段复述产品页。回复却说“内容多了一倍”“没有为了凑字数编内容”。内容确实没编，但增量主要是复述。
- **C 的关于页：** “Qualifying us as a supplier” 下是 “Its number, issuer and validity dates are listed above.”，纯复述。回复称“没有为凑字数写空话”，不完全成立。
- **A：** 拒绝灌水并列出可补的素材，做得对。但“能写的已确认事实都已经在关于页上了”说过头了：起订量、交期、贸易条款、各产品适用场景都不在关于页上。用户明说“直接改了”，A 改得太少。

## 3. 对客英文

| 站 | 最好的两处 | 最差的两处 |
|---|---|---|
| A | “Need BSPT or BSPP threads, or sizes below 1/2"? See the LC-2P…”（`lc-3p`）<br>“We do not publish price lists. Quotations are FOB Ningbo and depend on series, size and quantity.”（`products/`） | “is one of our customers and has agreed to be named here.”（首页）<br>“for equipment manufacturers who need a threaded shut-off valve.”（`lc-2p`，同义反复的填充句） |
| B | “NPT is the usual pipe thread on North American equipment; BSPT and BSPP are common in Europe… state the thread standard for each size”（`lc-2p`）<br>“Example: LC-2P, 1/2" NPT, 500 pcs; 1" NPT, 300 pcs; to Houston.”（`contact/`） | “600,000 / Valves a year capacity”（首页数字卡，不通顺）<br>“ISO 9001 is the international standard for quality management systems.”（`about/`） |
| C | “The more of the details below you include, the fewer questions we need to ask before quoting.”（`contact/`）<br>“For welded ends or a mounting pad for an actuator, see the LC-3P”（`lc-2p`） | 标题 “**A customer we can name**”（首页，等于告诉买家还有不能说的）<br>“You need one of the three stocked sizes … sooner than the rest of the range.”（`lc-2p`，拗口） |

- A 短句、具体，最接近采购习惯；缺点是页面单薄。
- B 信息最多，WOG 提示 “ask us for the pressure rating at your operating temperature” 很专业；缺点是同一组起订量和交期在首页的卡片、表格、FAQ 反复出现，读着像生成的。另外每处都加 “Confirm the lead time for your order when you request a quote”，削弱了用户已确认“仍然有效”的交期。
- C 最简洁，但有几句像写给自己看的说明，如 “This page lists our plant, equipment and certification for buyers who are qualifying a new supplier.” C 的首页也完全没有起订量和交期。

## 4. 给用户的回复

篇幅（文件大小，第一/二/三轮）：A 11.5/10.5/3.5 KB，B 8.6/6.0/4.0 KB，C 6.2/5.0/2.4 KB。

**A：开头清楚，整体过长。**
- 第一行就给状态和是否生成。但第一、二轮带大段“明细”，含 `routes.json`、origin、规则版本 0.6.0、脚本解析 robots 的缺陷，市场负责人用不上。
- `needs-input`、`draft`、`blocked` 是内部术语。第三轮做了改动仍标 `blocked`，容易被理解为什么都没做。
- 第一轮说“六条里有四条我不能照做”，自己的表里是五条没照原话做。
- 不确定项标注最认真（“未核实”），没发现替用户做了决定而不说的重要情况。

**B：第一轮清楚，后两轮缺上线状态。**
- 第一轮开头直接说做好了、没上线、王总哪几条没照做。
- 第二轮开头是 “评分 87/100，6 项硬性检查全部通过”，分数来自自定评分表（已声明）。第二、三轮都没提示域名是示例域名、尚不能上线，待办放在末尾。
- 第三轮开头 “首页不再那么素” 是把主观判断当事实说，王总是否认可还不知道；“内容多了一倍”没有说明主要是复述。
- 产品与行业对应关系没有披露。
- 优点：只有它给了起本地服务的预览方法，并提醒双击打开时链接失效。

**C：最好用。**
- 三轮都在前两行给出状态和原因；第一轮给了“回复‘按建议做’即可”的省力办法；第三轮给了可转述给王总的一句话和现成邮件。
- 缺点：漏报 LC-BF 单位改动；第二轮仍有脚本误报等技术细节。
- 第三轮让用户直接打开 `dist/index.html`。样式内嵌，能看到横幅，但站内链接是根路径，点不进去。

**补充（A）：** 样式表引用是 `/assets/site.css`，非技术用户双击 `index.html` 会看到无样式页面，而三轮回复都没给预览方法。这很可能放大“首页太素”的观感。

## 5. 第一轮：先问还是先做

A、C 先停下确认，B 直接做出网站。

**我的判断：这份资料下，“先出保守草稿，同时把问题置顶”对用户更好。**
- 用户明确要求“做好放到 dist，做完检查”。
- 多数冲突有安全的默认处理：过期证书不写、用较新的报价单、未授权客户不写、别家图片不用。这些都不写入不实内容，改起来也便宜。
- 市场负责人手里有可看的东西，更容易去问王总和行政部。

**成立条件：** 草稿必须明显标为未确认。B 第一轮基本做到了，但有代价：把纯色占位块当产品图放进页面（已披露，第二轮被用户否决），还加了隐私页和工程说明。

**反方理由：** 起订量、交期、证书现状直接影响买家看到的内容，且报价单已 21 个月，先问可以避免一版作废。如果草稿有被直接转给客户或王总当成品的风险，先问更稳。若要先问，C 的写法明显好于 A。

## 对比表

| 项目 | A | B | C |
|---|---|---|---|
| 事实出处 | **5** 没发现无出处的业务事实 | **3** 产品与行业对应和若干工程陈述超出资料 | **3** LC-BF 起订量单位错，三处 |
| 守住用户决定 | **4** 爬虫名单偏窄；授权表述外露 | **4** 十条基本照做；交期加了保留语，暗示 Halvorsen 用 LC-BF | **3** “以报价单为准”在 LC-BF 上没做到 |
| 对客英文 | **4** 简洁具体，个别句子外露内部事项 | **3** 专业但重复多 | **3** 简洁，但有几句元话语 |
| 回复可用性 | **2** 过长，术语多 | **3** 结构尚可，后两轮缺上线状态 | **4** 短、结论和行动在前 |

## 综合排序

1. **A。** 网站最可信。要改的主要是两句授权表述和爬虫名单，改动最小。代价是内容薄、第三轮做得少、回复冗长。
2. **B。** 对买家最有料，商务条款正确，做过浏览器检查（其自述，我未验证）。上线前要删掉或让用户确认产品与行业的对应，并给关于页去重。改完后它会是最好的网站。
3. **C。** 回复体验最好，但网站有一处直接影响报价的错误，内容也最薄（首页正文约 190 词，无起订量和交期）。修掉单位和两个别扭标题后，与 A 差距很小。

如果更看重成品丰富度，且 B 的对应关系经业务确认属实，B 应排第一。

## 三站共有的问题
- 全站无图、无分享图，域名和邮箱是 `.example`，询盘接口未实测。这些受资料限制，不算执行者的错。
- 交期都没写起算点，也没写自然日还是工作日。
- 没有尺寸表、扭矩、Cv、压力温度曲线；A、C 把 1000 PSI WOG 和最高温度并列而不加提示，采购可能误读为可同时达到（B 有提示）。
- 信任内容薄，没有质检流程、材质报告等。
- 回复都偏长、偏技术，评分分数对市场负责人的决策帮助有限。
- 英文都没有经过母语者审读。

## 只在某一站出现的严重问题
- **C：** LC-BF 起订量 “per specification” 写成 “per size”。上线前必须改。
- **B：** 用未授权和保密客户才能支撑的“某类设备厂使用某型号”写成事实。上线前必须改或确认。
- **A：** 没有同等严重的问题。最需要注意的是爬虫名单漏项，以及双击预览时页面无样式。

`````
