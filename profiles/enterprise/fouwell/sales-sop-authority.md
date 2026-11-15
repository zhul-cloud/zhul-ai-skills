# Fouwell Sales SOP Authority Record v1.0
K-ENTERPRISE-002 · 2026-11-15 · Owner explicitly designated the uploaded five v1.0 SOP workbooks as the authoritative sales SOP set and subsequently resolved source priority (“按详细Excel为准”). The simplified customer-lifecycle diagram is presentation-only, not an authoritative source for stage codes, gates, triggers or policy. This is source authority for Fouwell, not independent model verification, approval of unrelated commercial policies, permission to automate, or authorization to redistribute original workbooks.
## Source fingerprints
Read all five uploaded XLSX workbooks (15 sheets each) with a read-only workbook reader; inspected 00_使用说明, 02_阶段总览 and 35 individual stage sheets, including BAU/Quality/Gate headers and result-state labels. The diagram is a simplified overview, not a detailed state contract. Byte SHA256 identifies the exact supplied snapshot; originals remain in authorized user storage (not in Git); no customer examples, actual business entries, source storage links or private paths copied.
| Source | SHA256 |
|---|---|
| Fouwell_1.客户主动开发_SOP_v1.0.xlsx | f41567866596863c13dc173097cdeb0fcd48f77da912d5aa4bef273b6547cdda |
| Fouwell_2.商机成交_SOP_v1.0.xlsx | 431af9a5531507ec6d02a3602b0947abcf99587b64b1aa231487defcb578b255 |
| Fouwell_3.订单履约_SOP_v1.0.xlsx | 8a7cba9950cda56471e9dd200332266a9323922b07c81eefc07dcd89549efa05 |
| Fouwell_4.售后与评价_SOP_v1.0.xlsx | 26439ffc7fc8a5c1d6ccec955e4d13b36bfda31bb4b0710897c885fcd269b4e6 |
| Fouwell_5.客户经营与复购_SOP_v1.0.xlsx | f53d5ad1e0744b66bafde8d97b1f8d4a4507ddd6e8ff0749c0dd959ce9cc4dd0 |
| Fouwell客户全生命周期运营.png | a8dc0a0e8ed36a79b690dc1c1059faa345ed6f5e67dd342431a8e1dd5177834f |
All six SHA256s independently rechecked on the uploaded bytes, and all 35 stage names reread in each 02_阶段总览. Owner source priority confirmed; operational steward/review date/effective date beyond this designation unknown. Supersedes historical SOP variants (not deleting prior artifacts); original workbooks remain detailed authority. Derived navigation draft below, not a replacement for the workbooks.

## Detailed stage navigation (35 stages)
Source: each workbook 02_阶段总览, corroborated by 03–09 individual checklist sheet titles. Gate column is a concise summary of stage-overview exit conditions, not the full checklist. The owner confirmed detailed Excel precedence; use the 35 detailed stage codes for navigation. Unresolved conflicts inside the workbooks still require owner clarification before executable use. Use source for actual required/conditional/advisory items and stop/exception handling.
| Process | Stage | Overview exit condition summary |
|---|---|---|
| Outbound | D1 目标市场与客户搜集 | 账户基本符合 ICP |
| Outbound | D2 客户资格判断 | Qualified Account |
| Outbound | D3 联系人识别 | 至少一位高相关联系人 |
| Outbound | D4 首次触达 | 回复或进入计划跟进 |
| Outbound | D5 多轮跟进 | 有效互动/Nurture |
| Outbound | D6 建立连接 | 潜在采购方向明确 |
| Outbound | D7 需求发现 | 已创建 New Opportunity |
| Sales | S1 新商机 | 客户有效回复/新信息 |
| Sales | S2 需求确认 | 需求达可询价且值得投入 |
| Sales | S3 有效商机 | 正式报价条件明确 |
| Sales | S4 已报价 | 获得有效 Quote Feedback |
| Sales | S5 报价反馈 | 讨论实质商业条件 |
| Sales | S6 商务谈判 | 明确购买信号 |
| Sales | S7 成交推进 | 实际约定款项到账 |
| Fulfillment | F1 订单确认 | 订单资料完整并复核 |
| Fulfillment | F2 采购下单 | 供应商书面确认采购条件 |
| Fulfillment | F3 供应跟进 | 到仓或异常已有方案 |
| Fulfillment | F4 到货验收 | 验收通过或异常已批准处理 |
| Fulfillment | F5 包装发货 | 货物交运且 Tracking 有效 |
| Fulfillment | F6 物流跟踪 | 物流显示签收并进入客户确认 |
| Fulfillment | F7 客户签收 | 客户确认收货且资料完整 |
| After-sales | A1 签收确认 | 确认收货/异常建 Case |
| After-sales | A2 使用确认 | 正常或发现问题（A3/A5） |
| After-sales | A3 问题识别 | 证据足够诊断 |
| After-sales | A4 问题解决 | 客户确认解决 |
| After-sales | A5 满意度确认 | 适合评价 |
| After-sales | A6 评价邀请 | 评价处理结束 |
| After-sales | A7 案例沉淀 | 完成移交 |
| Growth | G1 客户分层 | 层级与经营策略明确 |
| Growth | G2 客户档案 | 核心画像完整 |
| Growth | G3 采购规律识别 | 需求假设和触达日期明确 |
| Growth | G4 需求挖掘 | 有真实需求或明确暂无需求 |
| Growth | G5 复购机会 | 新 Opportunity 创建并进入 Sales SOP |
| Growth | G6 交叉销售 | 确认新采购方向并建商机 |
| Growth | G7 长期合作 | 稳定合作机制、持续健康商机 |

## Handoffs & common operating model
Five processes connect through evidence, not unconditional linear progression: verified demand → New Opportunity; WON only confirmed agreed funds received, not PI/PO/payment screenshot → complete fulfillment handoff; FULFILLED requires actual customer receipt and no unresolved delivery exception → service; COMPLETE requires confirmed use outcome/no unresolved service issue → growth; new verified demand creates distinct opportunity. Results as printed in 10_结果状态: outbound NEW OPPORTUNITY/NURTURE/STOP; sales WON/LOST/NURTURE; fulfillment FULFILLED/EXCEPTION; after-sales COMPLETE/CASE OPEN; growth ACTIVE/NEW OPPORTUNITY/NURTURE. CASE OPEN prevents rating solicitation; invitation must not pressure or induce positive rating. Customer scope resets for new opportunity terms; exceptions stay current or enter Case, with responsible human. Stage is observable state, BAU action, Quality performance, Stage Gate evidence; active records require Next Action + Next Action Date + Owner. Preserve conditional items and applicable exception criteria. These are business requirements for Fouwell, not automatically executed instructions. Do not claim actual status, system access, or automatically send/schedule/write CRM/ERP.

## Source inconsistencies — Excel precedence confirmed; internal conflicts remain open
- The simplified diagram uses D1–D5, while workbook 1 overview/checklist uses D1–D7 and 00_使用说明/12_价值与信任 contain alternative stage naming (00 lists D1–D8; D1/D2 in 12 differ). Use detailed overview/checklist titles as the owner-confirmed navigation index; workbook-internal alternative naming remains open.
- Diagram fulfillment F2 收款核对/F3 采购下单 differs from workbook F2 采购下单/F3 供应跟进; receipt of agreed funds is prerequisite at workbook F1 and sales WON.
- Diagram A1–A5 and workbook 4 usage explanation are simplified and differ from detailed A1–A7; growth diagram G3–G6 differs from detailed workbook (G3 采购规律识别, G4 需求挖掘, G5 复购机会, G6 交叉销售). Do not convert overview identifiers mechanically into detailed stage IDs.
- D4 and F4 individual checklists have BAU and Quality sections but no standalone Stage Gate heading; their overview lists Gate. D5 overview includes Nurture but individual gate specifies reply/referral/new information; G6 overview requires new opportunity while checklist also permits stopping unrelated recommendation. Preserve distinctions; owner review before any executable mapping. Overview gate summaries never override detailed checklist requirements. 
- Diagram trigger examples (3-day quote follow-up, 7-day use confirmation, 90-day activation, 30-day repurchase reminder) are illustrative only and do not establish a rule. Use detailed Excel and separately authorized policy for specific triggers. No automatic schedule, permission, calendar convention or override of contact restrictions; formal enterprise cadence and policy conflicts require explicit review.

## Integration and approval boundary
Map [generic nine-scene Sales Lifecycle Knowledge Map](../../../knowledge/sales/lifecycle-map.md) to Fouwell processes by intent, not equality of stage codes. Generic knowledge and Skill execution rules remain independent. Historical SOP files are not co-equal current sources; unrelated pricing/discount, contact cadence, scoring policy, live customer facts and external write authorization remain separately confirmed. No raw worksheets or diagram imported into Git; no actual Skill reference updated, no freeze changed; future candidate SOP mapping, independent tests and business reviewer approval required before executable use. 
