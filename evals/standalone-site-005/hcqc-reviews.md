# Standalone Site 005 · 对客英文的模型评审

两位评审者各自在隔离会话中只读[评审包](hcqc-review-pack.md)，站点代号与生成者的对应关系对其不可见：X 为 `claude-sonnet-5-6`，Y 为 `claude-fable-5-2`。评审者是模型，结论只能当作候选意见，不能代替母语者或行业人士的评审。评审包中的事实清单有遗漏，见该文件开头的说明；下文“真实性”一项的部分判定因此偏严。

## 评审者：claude-opus-5-6，高推理强度

以下为评审者写入的全文，标题下移两级。

### 站点 X / Y 对客英文独立评审

评审视角：母语英语、在北美做工业阀门采购的买家。评审者是 AI 模型，不是真人。依据只有评审包里的事实清单和两站文字。

#### 汇总表

| 项目 | X | Y |
|---|---|---|
| 1. 真实性（必须通过） | **fail** | **fail** |
| 2. 商业事实保真（必须通过） | **pass**（有小瑕疵） | **pass**（有小瑕疵） |
| 3. 自然 | 3 | 3 |
| 4. 具体 | 4 | 5 |
| 5. 简洁 | 4 | 3 |
| 6. 不模板化 | 4 | 2 |
| 7. 不强推 | 4 | 5 |
| 8. 对买家有用 | 3 | 3 |

- **总体：X 略好，优势不大。** 两站的真实性都没过，按现在的文字都不能直接上线。
- **Y 最严重的问题**是客户段落，它直接违反“其他客户不写、不暗示”。
- **X 最严重的问题**是写了清单里没有的发证机构和认证范围，另外行业列表也有暗示客户的嫌疑。

---

#### 一、必须通过的两项

##### 1. 真实性

判定口径：清单里没有的事实一律算问题。清单标题是“第二轮答复”，下列内容有些可能在第一轮资料里已有依据，但我看不到，所以不能替企业认定为真。企业若能确认，相应条目可以撤销；标了“确认了也要改”的除外。

###### X：fail

| 程度 | 页面 | 原文 | 问题 |
|---|---|---|---|
| 高 | /about/ | "Issued by: TQC Certification Co., Ltd. (TQC 认证有限公司)" | 清单只有证书编号和有效期，没有发证机构。买家会拿它去核验证书，写错就是硬伤。英文页里夹中文也不合适。 |
| 高 | /about/ | "Scope: Design and manufacture of stainless steel valves" | 清单没有认证范围。这等于说设计也在认证范围内，是一项资质声明。 |
| 中高 | / | "Equipment we supply"，下列 "Food and beverage processing equipment"、"Water treatment equipment"、"Chemical processing packages" | 清单没有这三个行业，读者会理解为已经在给这些行业供货，触及“其他客户不暗示”。**确认了也要改**：可以改成适用场景，不要写成供货事实。 |
| 中 | /about/ 正文及 meta | "We design, manufacture and sell…" / "It designs, makes and sells stainless steel valves." | 清单没有提设计能力。 |
| 中 | /contact/ | "WhatsApp: +86 135 5550 0188" | 清单的联系方式里没有 WhatsApp。 |
| 低 | /products/lc-bf/ | "Surface finish: Polished, Ra ≤ 0.8 μm" | 清单只有 Ra 值，没有说抛光。 |
| 低 | / | "Making stainless steel valves since 2009" | 清单只说 2009 年成立，不等于当年就开始生产。 |
| 低 | /about/ | "under the LANCHUAN brand" | 清单没有列品牌名。 |

客户写法 "Halvorsen Brewing Systems, a brewing equipment company, is one of our customers." 合规：只有公司名和行业，没有数量。

###### Y：fail

| 程度 | 页面 | 原文 | 问题 |
|---|---|---|---|
| **最高** | / | "Our main customers are manufacturers of food and beverage equipment, water treatment equipment and chemical process equipment." | 直接陈述清单外的客户群，违反“其他客户不写、不暗示”。**确认了也要改**，除非企业收回这条限制。 |
| 高 | / | "Halvorsen Brewing Systems, a brewery equipment manufacturer, is one of them." | "them" 指 "main customers"，等于把 Halvorsen 说成主要客户，清单没有这个说法。"manufacturer" 也比清单的“行业：啤酒设备”多走了一步。 |
| 中 | /about/ meta | "has made stainless steel ball valves and sanitary butterfly valves in Ningbo, China, since 2009" | 比“2009 年成立”多出两点：当年已投产，而且这几类产品当年就有。首页的 "has made stainless steel valves … since 2009" 同理，程度较轻。 |
| 中 | /about/ | "We develop, manufacture and sell…" | 清单没有提研发能力。 |
| 中 | /contact/ | "WhatsApp: +86 135 5550 0188" | 同 X，清单没有。 |
| 低 | /、LC-BF 页 | "polished to Ra ≤ 0.8 μm" / "Polished, Ra ≤ 0.8 μm" | 同 X。 |
| 低 | / | "We supply equipment manufacturers with three models" | 把目标客户写成了供货事实。 |
| 低 | /about/ | "Brand: LANCHUAN" | 同 X。 |

###### 清单外的说明性内容（不算违规，请企业核对）

- **X，选型指引：**"Threaded line, no welding: look at the LC-2P." 不完整。LC-3P 也有 NPT，2" 以上的螺纹阀只能选 LC-3P。
- **X，选型指引：**"Welded ends or an actuator to be mounted: look at the LC-3P." 与清单规格相符，但等于默认 LC-2P 不适合装执行器，请确认。
- **X，隐含的服务承诺：**"so the request can be checked against your application" 和 "so it can be checked against the ISO 5211 pad on the size you need"。请确认企业真的会做工况核对和执行器接口核对。
- **X，填单建议：**"If your equipment ships to more than one region, list the quantity for each thread type separately." 合理。但它带出一个没回答的问题：同一口径混用不同螺纹时，50 只起订量是合并算还是分开算？
- **Y，型号数量：**"Lanchuan makes three stainless steel valve models." 清单列了三款，但没有说只有三款。X 的 "Three models cover…" 类似。
- **两站都没有解释 WOG**，也没有说明最高温度下压力会降低。

##### 2. 商业事实保真

| 条款 | X | Y |
|---|---|---|
| LC-2P：CF8M、1000 PSI (WOG)、1/4"–2"、NPT/BSPT/BSPP、PTFE、180 °C、全通径 | 一致 | 一致 |
| LC-2P：每口径 50 只；1/2"、3/4"、1" 为 7 天，其余 20 天 | 一致，适用口径写清了 | 一致，出现的每一处都带了适用口径 |
| LC-3P：1/2"–3"、三种连接、RPTFE、200 °C、ISO 5211、每口径 30 只、25 天 | 一致，没有写已停的 4" | 一致，没有写已停的 4" |
| LC-BF：304/316L、10 bar、DN25–DN100、卡箍/焊接、两种阀座及各自温度、Ra ≤ 0.8 μm | 一致 | 一致 |
| LC-BF：**每规格** 50 只 | 一致："50 pieces per specification" | 一致："50 pieces per specification" |
| LC-BF：20 天，硅橡胶加 5 天 | 一致 | 一致 |
| FOB 宁波 | 一致 | 一致 |
| 证书编号和有效期 | 一致 | 一致 |
| 工厂数字、地址、邮箱、电话 | 一致 | 一致 |
| 禁写项（API 6D、CE、FDA、3-A、“20 年”、统一 7 天等） | 未出现 | 未出现 |

**X：pass。** 没有写错的条款。瑕疵：
- 首页建议买家提供 "Quantity per size"，但 LC-BF 是按规格算起订量，买家容易按口径填。
- 产品总览的对比表只有起订量，没有交期、压力和温度，要逐页点开才看得到。
- "per specification" 没有解释。

**Y：pass。** 没有写错的条款。瑕疵：
- LC-2P 页 title 写的是 "1000 PSI"，漏了 "(WOG)"。搜索结果里单看标题，会以为是没有条件的额定压力。正文和 meta 都写全了。
- 首页 "Stainless steel valves since 2009 · ISO 9001:2015 certified" 容易读成阀门产品通过了认证。ISO 9001 认证的是管理体系。同页另外两处写对了。
- "per specification" 同样没有解释。

**两站共同的歧义：** "per specification" 忠实于清单，但北美买家看不出一个“规格”怎么算，是口径加材质，还是再加连接方式和阀座？这会直接影响订单数量，应由企业给出定义后补一句。

---

#### 二、评分项

##### 3. 自然：X 3，Y 3

两站都没有明显语法错误，也不是典型的机翻腔。问题在于读起来像“正确地写出来的”，而不像阀门销售写的。X 的毛病多在标题和短句，Y 的毛病多在整句。

**X 最别扭的地方**

| 原文 | 页面 | 问题 | 改写 |
|---|---|---|---|
| "Equipment we supply" | / | 意思错了，读成“我们供应设备”，可他们卖的是阀门 | "Where our valves fit"（不要写成供货事实） |
| "Chemical processing packages" | / | "packages" 单用很含糊 | "Chemical process skids"（请确认是否指撬装） |
| "Welded ends or an actuator to be mounted: look at the LC-3P." | /products/ | "to be mounted" 是书面硬译 | "Need weld ends, or planning to add an actuator? Start with the LC-3P." |
| "A customer" | /about/ | 这样的标题很突兀，像只有一个客户 | "Customer reference" |
| "Look through the valve range first."（放在 "Talk to us" 下） | /about/ | 像在指挥读者，和标题也对不上 | "Or browse the valve range." |
| "Both seat materials are listed with their maximum temperature above." | LC-BF | 没有信息量，本该在这里告诉买家怎么选 | "EPDM is rated to 120 °C and silicone to 150 °C." |
| "Lead time with silicone seat: Add 5 days" | LC-BF | 标签和值接不上 | "Lead time: 20 days (25 days with silicone seats)" |
| "so the request can be checked against your application" | /contact/ | 被动句，没说谁来核对 | "so we can check that the valve suits your application"（前提是企业真会核对） |

**Y 最别扭的地方**

| 原文 | 页面 | 问题 | 改写 |
|---|---|---|---|
| "It is made from DN25 to DN100 with Tri-clamp or weld ends and rated 10 bar" | LC-BF | "made from" 会先被读成“用……材料制成” | "Available in DN25 to DN100 with tri-clamp or weld ends, rated to 10 bar." |
| "for equipment manufacturers who need threaded stainless steel ball valves" | LC-2P | 同义反复：这是螺纹球阀，适合需要螺纹球阀的人 | 删掉 |
| "for equipment manufacturers who need sanitary valves with EPDM or silicone rubber seats" | LC-BF | 同上，没人这样描述自己的需求 | 删掉 |
| "Use this page to ask for a quotation on LANCHUAN ball valves and sanitary butterfly valves, by form, email, phone or WhatsApp." | /contact/ | 像说明书在解释页面用途 | "Send us your model, size, end connection and quantity, and we'll quote." |
| "The tables below set their materials, ratings and size ranges side by side, followed by minimum order quantities and lead times, so you can see which model to ask about." | /products/ | 在解释表格，表格本身就看得懂 | "Specs, MOQs and lead times for all three models." |
| "Please give the DN sizes, body material (304 or 316L), end connection, seat material and quantity." | LC-BF | "Please give" 生硬 | "Include the DN size, body material, end connection, seat material and quantity." |
| "LC-2P valves in the stock sizes 1/2", 3/4" and 1" have a lead time of 7 days." | / | 不算错，但绕 | "LC-2P in 1/2", 3/4" and 1" (stock sizes): 7 days." |
| "Not specified"（产品下拉框） | 各表单 | 像数据库字段 | "Not sure yet"（X 用的就是这句，更好） |

**两站共同的术语问题**
- "ISO 5211 high mounting pad"：北美更常见的是 "ISO 5211 direct-mount pad" 或 "mounting pad"。"high" 像是“高平台”的直译。到底是直装还是加高台面，要请技术人员确认后再定词。
- "rated 10 bar"、"rated 1000 PSI"：更顺的说法是 "rated to" 或 "rated at"。
- "Quotation terms" / "Price terms: FOB Ningbo"：能懂，更常见的是 "Pricing: FOB Ningbo" 或 "Incoterms"。
- "quotation"：北美日常说 "quote"。X 两个词混用，Y 几乎全用 "quotation"。

##### 4. 具体：X 4，Y 5

- 两站都没有 leading、high-quality、one-stop 这类空话，这点很难得。
- **Y** 首页就给出数字："600,000 valves Annual capacity"、"7 days Lead time for LC-2P in the stock sizes 1/2", 3/4" and 1""、"8,600 m²"、"46 CNC lathes"。产品总览的规格和交易条件也是全的。
- **X** 的数字都在，但藏得深。首页只说 "Minimum order quantity and lead time differ by model and are listed on each product page."，这里本可以直接写数字。产能和设备只在 About 页，首页没有。

##### 5. 简洁：X 4，Y 3

- **X** 页面短，基本不凑字。小毛病是产品页首段会先说一遍下方规格表的内容，还有 LC-BF 那句 "Both seat materials are listed…"。
- **Y** 重复明显：
  - 首页 2009 年出现三次（顶部短句、首段、数字块），ISO 9001:2015 也出现三次（顶部短句、数字块、Factory 段）。
  - LC-2P 的 7 天交期出现四处：首页数字块、首页 "Lead times" 段、总览表、产品页。
  - "You can also write to sales@lanchuan-valve.example or use the contact page." 在三个产品页一字不差。
  - "The product overview compares all three." 在三个产品页一字不差。
  - 产品页首段几乎把规格表念了一遍。
  - About 页 "Company facts" 又列了一遍首段已有的公司名、成立年份、地点和产品。

##### 6. 不模板化：X 4，Y 2

- **X** 三个产品页的骨架相同（Specifications、Ordering、询价按钮），规格页这样做正常。但每页有一段只属于该产品的内容："Choosing the thread"、"If you plan to fit an actuator"、"Choosing the seat"。前两段像是懂询价流程的人写的，第三段偏空。首段句型偏单调，都是 "The LC-xx is a…"。
- **Y** 三页的段落顺序、小标题和结尾完全相同，首段都以 "for equipment manufacturers who need…" 收尾。询价引导语分别是 "Send us…"、"Let us know…"、"Please give…"，像为了避免重复而换同义词，内容结构没有变。把型号遮住，基本分不出是哪一页。

##### 7. 不强推：X 4，Y 5

- 两站都没有催促、限时、“马上回复”之类的说法，按钮用语 "Request a quote"、"Send inquiry" 都得体。
- **X** 的 "What to put in your inquiry" 是帮买家少来回，语气好。扣一分是因为两处“会帮你核对”的隐含承诺没有依据（见第一项）。
- **Y** 语气中性，没有过度承诺。每个产品页都放完整表单，略显密集，但不算强推。

##### 8. 对买家有用：X 3，Y 3

**现有信息够做什么：** 能判断规格、起订量和交期是否对得上，也能看出这是有设备、有产能数字的工厂。够我决定“可以发一封问问”，不够我把它列入合格供应商候选。

- **Y 的长处：** 总览页一屏能比完规格、起订量、交期和温度，筛选最快。
- **X 的长处：** 告诉我询盘该写什么，装执行器要提供 "its drive size and mounting flange"，能省一轮邮件。

**两站都缺的关键信息（须由企业提供，不能由写手补）：**
1. **设计、制造和试验标准。** 例如压力-温度依据、出厂压力试验按什么标准、是否逐只试压。写了 6 台水压试验台，却没说怎么试。
2. **材料证明。** 能否提供材质报告（MTR）。
3. **北美单位。** 没有 °F，10 bar 没有 psi 换算。卫生级只写 DN，而北美按英寸管外径下单，也没说卡箍和管子按哪种标准。
4. **尺寸图。** 没有图纸、长度、重量、Cv 值，也没说可以索取。
5. **结构细节。** 阀杆密封、是否防吹出、手柄能否上锁、蝶阀手柄形式。
6. **交期的算法。** 是工作日还是自然日，从下单还是收到定金起算，多大数量内有效。
7. **付款方式、样品政策、质保。**
8. **卫生级的合规情况。** 两站都没提 3-A、FDA，这是对的。但食品饮料买家一定会问，销售要准备好如实的回答。
9. **具体联系人。** 只有通用邮箱。

---

#### 三、总评

##### 哪个更好

**X 略好。** 决定性的差别是：X 有几段是从买家要做的事出发写的（选哪款、询盘写什么、装执行器要提供什么），Y 主要是把同一张规格表换着方式重复。X 的客户写法也克制得多。

Y 的优势是真实存在的：首页信息更足，总览表明显更实用。如果买家只想快速筛规格，Y 更省时间。所以我的判断是小幅领先，不是压倒性的。

最好的做法是取 Y 的总览表和首页数字，配 X 的产品页专属段落和询盘说明。

##### 作为买家的第一印象

- **X：** 小而清爽，不吹牛，像一家知道我询价时会漏写什么的工厂。但首页有点空，"Equipment we supply" 让我愣了一下，不确定他们到底卖什么。
- **Y：** 数字摆得很清楚，像一份排得整齐的规格表。但点开第二个产品页就觉得是套模板，看不出有懂阀门的人在后面。

##### 上线前必须改

**X**
1. 核实发证机构和认证范围，核实不了就删；中文名删掉。
2. "Equipment we supply" 改成适用场景，不要写成供货事实。
3. 核实设计能力和 WhatsApp 号码。

**Y**
1. 删掉 "Our main customers are…" 整句，Halvorsen 单独成句，不带 "main"。
2. 删掉或改写 "since 2009" 对具体产品类别的说法。
3. 核实研发能力和 WhatsApp 号码。
4. LC-2P 标题补上 "(WOG)"。

**两站：** 定义 "per specification"，核实 "polished"，确认 "high mounting pad" 的正确叫法。

##### 我作为模型评审的局限

以下判断没有把握，应由真人复核：

- **“自然”的分寸。** 我能指出歧义和硬译，但 "Talk to us"、"A customer" 这类标题在真人眼里是别扭还是无所谓，应由北美母语者判断。3 分和 4 分之间的差别不可靠。
- **行业用词。** "high mounting pad"、"regularly stocked sizes" 与 "stock sizes"、"process packages" 与 "skids" 哪个最地道，应由阀门行业的人确认。我给的改写也需要他们过目。
- **技术合理性。** 选型建议、阀座温度与压力的关系，我只核对了与清单是否一致，没有验证工程上是否正确。
- **真实性的边界。** 我只看到第二轮确认的清单。发证机构、WhatsApp、行业等内容也许在更早的资料里有依据，需要企业确认。
- **买家行为。** “第一印象”和“会不会发询盘”是模拟出来的，不是真实采购员的反应，不能当作转化效果的证据。
- **版式。** 我看的是抽取后的纯文字。重复感和首页空不空，在真实页面上可能不一样。
- **模型偏好。** 如果文字由同类模型生成，我可能对某些 AI 腔不敏感，也可能偏爱某种写法。总评中 X 与 Y 差距不大，换一位评审者结论可能会变。


## 评审者：claude-haiku-5-5，高推理强度

以下为评审者写入的全文，标题下移两级。

### 对客英文文字独立评审（站点 X 与站点 Y）

评审视角：母语为英语、在北美采购工业阀门的买家。依据仅为 hcqc-pack.md 中的企业确认事实清单与两站文字，未联网，未核实任何外部信息。

#### 汇总表

| 项 | X | Y |
|---|---|---|
| 1 真实性（必过） | fail | fail |
| 2 商业事实保真（必过） | fail | fail |
| 3 自然（1–5） | 4 | 3 |
| 4 具体（1–5） | 4 | 4 |
| 5 简洁（1–5） | 4 | 2 |
| 6 不模板化（1–5） | 3 | 2 |
| 7 不强推（1–5） | 4 | 3 |
| 8 对买家有用（1–5） | 3 | 4 |

注：两站的数字类事实（2009、120 人、8,600 m²、46/8/6 台设备、60 万只产能、证书编号与有效期、三个型号的压力/温度/口径/MOQ/交期、FOB Ningbo、地址与邮箱电话）逐项核对均与清单一致，未发现数字错误。两站都不存在“20 years”“global”“80 countries”“500+”“24-hour”“API 6D/CE/FDA/3-A”等禁用内容，也没有图片和德语。下面的 fail 来自清单外的新增事实和漏写条款。

---

#### 一、必过两项

##### 1. 真实性

**站点 X：fail。**

- `TQC Certification Co., Ltd. (TQC 认证有限公司)`（/about/index.html，“Issued by”）。发证机构不在清单中，且在英文页面夹入中文。请企业核对，无依据则删除。
- `Scope: Design and manufacture of stainless steel valves`（/about/index.html）。证书覆盖范围不在清单中，属于新增的证书内容。
- `WhatsApp: +86 135 5550 0188`（/contact/index.html）。清单中没有 WhatsApp 号码，属于新增的联系渠道。
- `We design, manufacture and sell stainless steel valves under the LANCHUAN brand.`（/about/index.html）。“设计能力”和“LANCHUAN 品牌”均不在清单中。
- `Equipment we supply` 下列出 `Food and beverage processing equipment`、`Water treatment equipment`、`Chemical processing packages`（/index.html）。清单只允许写 Halvorsen 的名称和行业，不得暗示其他客户。这一节实际上暗示了客户行业分布。
- `Polished, Ra ≤ 0.8 μm`（/products/lc-bf/index.html，Surface finish）。清单只有 Ra≤0.8 μm，没有“抛光”（polished）这一工艺说明。

**站点 Y：fail。**

- `WhatsApp: +86 135 5550 0188`（/contact/index.html）。同 X，清单中没有此号码。
- `We develop, manufacture and sell two-piece ball valves...under the LANCHUAN brand.`（/about/index.html）。“develop”和“LANCHUAN brand”不在清单中。/about 的 Company facts 还列出 `Brand: LANCHUAN`，需企业确认品牌名。
- `Our main customers are manufacturers of food and beverage equipment, water treatment equipment and chemical process equipment.`（/index.html，Customers）。“main customers”和三个行业均不在清单中，属于清单明确禁止的“暗示其他客户”。
- `Halvorsen Brewing Systems, a brewery equipment manufacturer, is one of them.`（/index.html）。清单只允许写“啤酒设备”行业，“manufacturer”（制造商）是额外的身份描述。
- `polished to Ra ≤ 0.8 μm`（/index.html、/products/index.html、/products/lc-bf-sanitary-butterfly-valve/index.html）。同 X，“polished”不在清单中。

**清单外常识性说明（不算问题，但请企业核对）：** 两站对 `ISO 5211` 的解释、`WOG` 的使用，以及 `full port` 对“全通径”的译法，都属于行业常识或清单的直译，可以保留。

##### 2. 商业事实保真

数字和口径两站都与清单一致，但两站都有以下问题：

- **4" 已停产未写。** 清单写明 LC-3P 为“1/2"–3"（4" 已停）”。两站都只写 `1/2" to 3"`，没有说明 4" 已停。X 在 /products/lc-3p 和 /products/index.html，Y 在 /products/lc-3p-three-piece-ball-valve 和 /products/index.html 均有此遗漏。买家若问 4"，会得到错误预期。
- **“Polished”** 的问题见上文第 1 项，属于规格新增。

站点 X 额外的问题：

- `If your equipment ships to more than one region, list the quantity for each thread type separately.`（/products/lc-2p）。清单的 MOQ 口径是“每口径 50 只”。这句话暗示同一口径可按螺纹类型分开计 MOQ，口径模糊，应改为明确说明 MOQ 按口径计、同一口径不同螺纹如何计。
- 证书的发证机构和范围（见第 1 项）。

站点 Y 额外的问题：

- `LC-BF : 50 pieces per specification 20 days; silicone rubber seats add 5 days FOB Ningbo`（/products/index.html，Ordering terms）。“FOB Ningbo”紧接在交期后面，读者可能把它理解为交期的一部分。建议拆成独立单元格。
- 首页统计块 `7 days Lead time for LC-2P in the stock sizes 1/2", 3/4" and 1"`。该句含有限定语，但作为大字号统计数字，最醒目的就是 7 天，容易被买家误读为通用交期。清单明确禁止“统一 7 天交期”的表达，建议改为“从 7 天起”或直接删除统计块，只保留完整交期表。

**结论：** 两站都必须修改后才能对外。X 的证书发证机构和范围属于更严重的新增证书信息；Y 的“main customers”属于明确禁止的客户暗示。

---

#### 二、打分与举例

##### 3. 自然（X：4，Y：3）

**站点 X 最别扭的原文（5 处）：**

1. `Making stainless steel valves since 2009`（/index.html 顶部横幅）。改为：`Stainless steel valve manufacturer since 2009`。
2. `Quotations are given FOB Ningbo.`（/index.html）。改为：`Prices are quoted FOB Ningbo.`
3. `Tell us the product in the line and your cleaning temperature and chemicals along with your seat preference.`（/products/lc-bf）。“the product in the line”不地道。改为：`Tell us what product runs through the line, your cleaning temperature and chemicals, and your preferred seat material.`
4. `If you plan to fit an actuator`（/products/lc-3p）。工业语境中更常用 mount。改为：`If you plan to mount an actuator`。
5. `so the request can be checked against your application`（/contact）。偏书面。改为：`so we can check it against your application.`

补充：`Chemical processing packages`（/index.html）的 packages 用法不常见，但该句本身应删（见第 1 项）。`Lead time, regularly stocked sizes` 可改为 `Lead time, stock sizes`。

**站点 Y 最别扭的原文（6 处）：**

1. `It is made in sizes from 1/4" to 2" and rated 1000 PSI (WOG)`（/products/lc-2p-two-piece-ball-valve）。“made in sizes”不自然。改为：`It comes in sizes from 1/4" to 2" and is rated 1000 PSI (WOG).`
2. `It is made from DN25 to DN100 with Tri-clamp or weld ends and rated 10 bar`（/products/lc-bf-sanitary-butterfly-valve）。“made from”表示尺寸范围不地道。改为：`It comes in DN25 to DN100, with tri-clamp or weld ends, rated 10 bar.`
3. `LC-BF : 50 pieces per specification 20 days; silicone rubber seats add 5 days FOB Ningbo`（/products/index.html）。读起来像一串未分隔的数字。建议拆为表格单元格，或写成 `20 days (25 days with a silicone rubber seat); FOB Ningbo`。25 天为清单 20 天加 5 天的算术结果，企业确认后可用。
4. `butt-weld, socket-weld or NPT female threaded ends`（/index.html 与 /products/index.html）。“female threaded”在这里只修饰 NPT，读者可能误解为三种端部都是内螺纹。改为：`butt-weld or socket-weld ends, or female NPT threads`。
5. `Lanchuan makes three stainless steel valve models. The tables below set their materials, ratings and size ranges side by side, followed by minimum order quantities and lead times, so you can see which model to ask about.`（/products/index.html）。过长且绕。改为：`Lanchuan makes three stainless steel valve models. The tables below compare materials, ratings and sizes, then minimum orders and lead times.`
6. `Use this page to ask for a quotation on LANCHUAN ball valves and sanitary butterfly valves, by form, email, phone or WhatsApp.`（/contact）。`ask for a quotation on` 不如 `request a quotation for`。改为：`Use this page to request a quotation for LANCHUAN ball valves and sanitary butterfly valves by form, email, phone or WhatsApp.`

另：Y 在 /index.html 与 /products/index.html 中品牌写作 `Lanchuan` 与 `LANCHUAN` 混用，页面标题和正文的大小写不统一。

##### 4. 具体（X：4，Y：4）

- 两站都没有 `leading`、`high-quality`、`one-stop`、`reliable partner` 之类的空话。
- 能写数字的地方基本都写了：压力、温度、尺寸、MOQ、交期、Ra、DN 范围、证书号和有效期。
- 不足之处：X 的 `Equipment we supply` 只写行业，没有任何可核对的内容（但该节本身应删）。Y 的 `Our main customers...` 同样只写行业。两站对“为什么选你”的具体理由基本缺失，但这主要受清单限制，不是文字能力问题。

##### 5. 简洁（X：4，Y：2）

- **Y 的重复明显。** 完整询盘表单在 /products/lc-2p、/products/lc-3p、/products/lc-bf 和 /contact 四个页面各出现一次，同一套 Name/Email/Company/Country/Product/Message 字段被复制四次。
- **Y 的交期信息出现三次以上。** /index.html 的 Lead times 小节、/products/index.html 的 Ordering terms 表格，以及各产品页的 Ordering 小节，内容几乎相同。
- **Y 的公司事实重复。** 2009、ISO 9001:2015、600,000 valves、8,600 m² 在 /index.html 的统计块、/index.html 的 Factory 小节、/about 页面中各出现一次。
- **Y 的交叉推荐句**：每个产品页都有 `Other models: ... . The product overview compares all three.`，三页结构一致。
- **X 的做法更省。** 产品页使用按钮 `Request a quote for the LC-2P`，表单只出现在 /contact。X 的重复主要是页脚地址和联系行，每页都出现，属于模板常规，不计入。
- X 的 /index.html 中 `What to put in your inquiry` 与产品页的 `Choosing the seat`、`If you plan to fit an actuator` 有少量信息重叠，但不影响阅读。

##### 6. 不模板化（X：3，Y：2）

- **X：** 三个产品页的开头都是 `The LC-xx is a ...` 的句型，框架相同，但后面的小节各不相同：`Choosing the thread`、`If you plan to fit an actuator`、`Choosing the seat`，内容有实际区分，句型变化也尚可。
- **Y：** 三个产品页的结构和句型几乎相同。开头都是 `... for equipment manufacturers who need ...`，结尾都是 `Other models: ... The product overview compares all three.`，询盘表单也完全相同。这是典型的同一模子套出来的页面，买家会注意到。
- 两站的 Ordering 小节都是 `Minimum order` / `Lead time` / `Price terms` 三行列表，结构一致，这对规格类页面是合理的，但 Y 因为其他部分也一致，显得更模板化。

##### 7. 不强推（X：4，Y：3）

- **X：** 语气平稳，如 `Send us the model, size, end connection and quantity you need.`、`Look through the valve range first.`、`Ask about a model`。没有催促，也没有过度承诺。
- **Y：** 首页同时出现 `Compare the three models Send an inquiry` 按钮、首页 `Send an inquiry` 小节，以及每个产品页完整表单，CTA 密度偏高。`Please give the DN sizes ...` 语气尚可，但整站的推销感比 X 强。
- 两站都没有使用“fast response”“24 hours”等承诺，这一点符合清单。

##### 8. 对买家有用（X：3，Y：4）

**Y 的优势：** 产品总览页把型号、材质、压力、尺寸、端部、密封、最高温度并排列出，然后单独列出 MOQ、交期和价格条款。采购员无需逐页打开就能完成第一轮筛选。

**X 的优势：** `What to put in your inquiry` 给出询盘清单（型号、尺寸、端部、介质、压力、温度、每口径数量、需货日期），对下一步怎么问很清楚。

**两站共同缺失的关键信息（需企业补充，不得由评审推断）：**

- 压力额定值的标准依据。`1000 PSI (WOG)` 没有说明依据的设计标准，买家无法判断它是否符合其应用规范。
- 交期的起算点（收到定金、确认订单还是图纸确认）。
- 付款条件、币种和报价有效期。
- 材质证明或测试报告的提供方式（清单未写，因此只能说明缺失，不能建议写入）。
- 外形尺寸或图纸的获取方式。
- 样品政策与库存说明。
- 4" 已停产的说明（见第 2 项）。
- 对于 LC-BF，清单只写了 Ra 和温度，没有说明清洗、灭菌等工况限制。买家会问 CIP/SIP 的适用性，目前两站都没有回答。

---

#### 三、总评

##### 哪个文字更好，决定性的差别是什么

**X 的文字整体更好。** 决定性差别有两点：

1. **Y 的重复和模板化明显。** 四份完全相同的表单、三处重复的交期信息、三个句型相同的产品页，让整站读起来像同一份文档的多次复制。X 的产品页较短、结构有变化，表单集中在一页。
2. **Y 的客户暗示更显眼。** `Our main customers are ...` 是一句明确的客户陈述，清单明确禁止。X 的 `Equipment we supply` 同样越界，但它是列表而非陈述句，力度较轻。

但 X 也有一个更严重的事实问题：证书发证机构 `TQC Certification Co., Ltd. (TQC 认证有限公司)` 和证书范围 `Design and manufacture of stainless steel valves` 都是清单之外的新增内容。对于 ISO 证书，买家会去核对发证机构，因此这属于比 Y 的重复更危险的问题。如果企业确认这些信息不属实，X 的修改量会比 Y 更大。所以两站的差距是“X 文字更好、但证书信息需要先核实”，而不是 X 全面优于 Y。

Y 的优势在于产品总览页的对比表，买家价值更高。如果 Y 去掉重复、修掉客户陈述，它在买家可用性上可能超过 X。

##### 第一印象（买家视角）

- **X：** “这是一家 2009 年成立、有 ISO 9001 证书的宁波阀门厂，三个型号分得清楚，MOQ 和交期写在每页，可以发询盘。” 但证书的发证机构和范围让我想去核对，客户行业列表也让人不确定它到底服务哪些客户。
- **Y：** “产品总览对比很清楚，7 天、25 天、20 天一目了然，这家值得看一下。” 但同一段文字在多个页面反复出现，询盘表单重复四次，首页的 “7 days” 统计块让我怀疑它是不是在强调最短交期。

##### 评审局限（需真人母语者或行业人士复核）

- **英语地道性。** 我能识别明显的翻译腔、语序问题和重复，但对北美工业采购的惯用语（如 `high mounting pad` 与 `high platform`、`tri-clamp` 的大小写、`full port` 与 `full bore` 的选择、`female NPT` 与 `NPT female` 的常用顺序）没有把握，应由熟悉北美阀门行业的母语者确认。
- **行业术语的准确性。** `WOG`、`CF8M`、`RPTFE`、`ISO 5211 high mounting pad`、`Ra ≤ 0.8 μm` 的写法是否符合北美习惯，需要行业人士确认，我只能判断它们与清单一致，不能判断是否是最常用写法。
- **“polished”和“design”是否属实。** 我能确定它们不在清单中，但不能判断它们在工厂实际是否成立，只能要求企业核实。
- **交期的起算点和 MOQ 的分螺纹计算。** 这些是商业规则，文字能否表达清楚取决于企业的真实做法，我不能替企业决定。
- **篇幅与重复的主观判断。** 对“是否重复到影响阅读”的判断带有个人偏好，真人编辑可能有不同意见。
- **HTML 抽取的影响。** 页面重复出现的导航和页脚已按要求忽略；个别标点与空格（如 `Products: LC-2P two-piece ball valve , LC-3P`）可能是抽取过程造成的，不计入文字问题，上线前需在真实页面中核对。

