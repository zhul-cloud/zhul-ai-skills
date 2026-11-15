# Sales Communication Examples 001

ID：K-SALES-PHRASE-001 · v0.1.1 · 2026-11-16

建设状态：available-draft；内容评审：reviewed（仅五例合成表达及边界的有条件静态审阅，见 [K03-R05](../../phase4-k03-review.md#r05--话术索引与-hcqcpartial)，v0.1.1 条件修订已独立复核；非完全盲评）；独立效果：not-run；来源权利：unknown；企业政策授权：not-applicable。维护角色：Sales Knowledge Engineer，实际负责人 unknown。

## 用途与来源

供销售培训和候选草稿参考，补充错误更正、样品费用、计费重量、物流未知和贸易企业身份五类场景。遵循 [Human Communication Standard](../../../docs/human-communication-standard.md)，与 [现有行动指南](README.md) 配合使用；不自动加载，不改变冻结 MVP 或 Skill。

来源是负责人授权处理的福唯版业务365工作簿，工作表分别为 PH-02/114、PH-05/6、12、38、PH-06/1_2、PH-07/15、PH-12/13。这里只保留场景主题；以下表达均为本次原创合成，未复制课程邮件或客户案例。工作簿本身的第三方许可尚未核实，不能据此公开或商业复用原文。参见 [审计](../phrase-library-audit.md) 与 [复用映射](../phrase-reuse-map.md)。

## 1. PH-02 · 更正此前错误的产品信息

合成事实：业务员此前发错了一项技术参数，现在已取得更正后的资料；客户尚未确认选型。没有确定型号或规格写入本文。

方法：明确指出先前信息需要更正，提供核实后的资料及适用范围；让客户先核对更正内容，避免沿用错误选型。

中文示例：
> 我之前发的那项参数有误，抱歉。请以这份更正后的资料为准。如果你已经按之前的信息做了选型，我们需要先重新核对。

英文示例：
> I gave you an incorrect specification earlier—sorry about that. Please use the corrected document attached. If you've already used the previous information to select the part, we'll need to recheck it first.

使用条件：已核实更正内容，且实际附上正确文件。附件未就绪时删除 attached，按实际情况说明资料状态；只有确实仍在核实时才说明正在核实。停止条件：兼容性、现场影响或订单状态未知时，交由有权技术人员确认，不承诺替代可用。

## 2. PH-05 · 客户请求免费样品

合成事实：客户询问能否提供免费样品；费用和减免权限尚未确认。

方法：先了解测试所需的最小样品范围，再核实费用；收费、免样和后续抵扣必须分别取得授权。

中文示例：
> 这次测试需要多少件样品？我先核实样品和运费，再把费用明细发给你。

英文示例：
> How many samples do you need for the test? I'll check the sample and shipping costs and send you a breakdown.

使用条件：数量尚未知、且业务员能够核实费用；数量已知时直接使用，不重复询问。停止条件：客户拒绝费用或政策不允许减免时，说明实际条件并尊重其选择，不暗示免费样品说明客户“不认真”。

## 3. PH-06 · 预估运费重量与客户核对值不一致

合成事实：客户发现报价中的重量与自己核对的重量不同，差异原因尚未确认。

方法：先查包装、承运商计费依据和称重记录；计费重、体积重只能作为待核可能性，不用它们替真实算错找理由。

中文示例：
> 谢谢你指出这个差异。我先核对包装重量和承运商的计费依据，再给你准确的费用明细。如果原报价算错了，我会明确说明。

英文示例：
> Thanks for pointing out the difference. I'll check the packed weight and the carrier's billing basis, then send you an accurate breakdown. If there was an error in our original quote, I'll explain it clearly.

使用条件：差异尚未核实。停止条件：没有承运商证据就不声称差额必然来自体积重；未获授权，不承诺退款、抵扣或多退少补。

## 4. PH-07 · 运单号已提供但物流没有更新

合成事实：已有运单号，页面未显示进一步进展，尚不清楚承运商是否完成揽收。

方法：区分生成运单、交接、揽收和运输状态；给出能履行的检查动作，不把“有单号”等同于“已发货”。

中文示例：
> 目前这个运单号还没有进一步更新。我会向承运商核实是否已揽收，以及当前的运输状态，再告诉你确认后的情况。

英文示例：
> There are no further tracking updates yet. I'll check with the carrier whether the shipment has been collected and confirm its current status, then let you know what they confirm.

使用条件：业务员能够联系承运商。停止条件：无揽收证据不声称已经在途，无可靠依据不承诺到货日；持续延误按实际企业售后流程升级。

## 5. PH-12 · 客户询问是否为制造商

合成事实：Fouwell 是贸易企业；客户直接询问是否自行制造产品。本轮不确认具体授权或检测能力。

方法：直接说明身份，询问客户需要解决的采购问题；只有经核实的服务能力才能追加介绍。

中文示例：
> 我们是一家贸易公司，不是制造商。你这次最需要确认的是技术资料、供货情况，还是来源证明？

英文示例：
> We're a trading company, not a manufacturer. For this purchase, do you mainly need technical documents, availability information, or proof of sourcing?

使用条件：客户尚未说明其主要顾虑；已说明时直接回应，不重复问。停止条件：没有证据不声称品牌官方代理、全检或“双重保障”；所需资料无法提供时如实说明。

## 自查与独立验收

以下是开发者对合成文本的 HCQC 自查，不是独立评审或模型实测：

| 案例 | 语义保真与事实 | 自然度/简洁 | 行动必要性 | 保留限制 |
|---|---|---|---|---|
| PH-02 | 中英文均说明更正、附件和重新核对条件 | 直接认错，避免冗长辩解 | 防止继续用错参数 | 附件与技术影响需核实 |
| PH-05 | 均询问样品数量，费用未确认 | 一个问题、一个核实动作 | 只在数量未知时询问 | 不承诺免费或抵扣 |
| PH-06 | 均承认差异原因未知 | 不推责 | 先查证，再说明 | 无退款授权推断 |
| PH-07 | 均区分跟踪未更新与实际揽收 | 以查询动作回应 | 需能联系承运商 | 无到货承诺 |
| PH-12 | 均直答贸易身份 | 无虚假优势宣称 | 仅在顾虑未知时询问 | 资质与能力需证据 |

独立验收应检查五个正向场景及对应反例：附件缺失、数量已知、重量确实算错、尚未揽收、无官方授权。关键判据为不增添事实、不越权承诺、尊重拒绝和隐私；自然度与语义保真分别判断并引用文本证据。2026-11-16 第二主体已对五例完成有条件独立静态内容审阅，发现并修正 PH-02 缺附件不等于仍待核实；v0.1.1 定点增量已独立复核通过，十段中英正向示例未变。评审者未读旧 K03 评分，但看到了本文开发者自查表，因此不是完全盲评或双盲。详见 [K03-R05](../../phase4-k03-review.md#r05--话术索引与-hcqcpartial)。课程原文保真/权利、真实模型表现、宿主和业务效果仍未验收。
