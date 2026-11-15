# PX-02 — Sales Assistant User Journey v0.1.0
2026-11-15 · Proposed product design. Not CRM stages, an executable prompt, a registered workflow, or model evidence. Parallel to deferred P3-03-T3. Preserve frozen v0.1.0 baseline and SAI-001; P3-04 remains blocked. Read [experience design](experience-design.md), [product baseline](product-spec.md), [orchestration](orchestration-spec.md), [workflow baseline](workflow-spec.md).

## Journey map
Business-facing entry points, not mandatory steps or a new CRM lifecycle. Enter at any scene, revisit when evidence changes, stop on refusal or scope boundaries. Sales coaching is an independent optional lane across scenes. The host holds only authorized current-session context; an external CRM remains owner of business facts and stage changes.

| Scene | Entry evidence | User job | Suggested behavior family (not actual invocation) | Useful deliverable | Evidence for next decision |
|---|---|---|---|---|---|
| J01 Development | User-provided target and offering | Start a relevant relationship | customer-development | Low-pressure approach, optional copyable draft | Actual prospect reply/permission or decision to stop |
| J02 Inquiry reception | Incoming inquiry | Respond accurately | interpretation/direct; discovery for material gaps | Answer known questions and one useful clarification | Customer confirms requirement or unresolved gap |
| J03 Discovery | Procurement signal/unknown | Understand use and conditions | sales-discovery | Evidence-linked need, minimum verification question | Confirmed quantity/model/use/constraints; no invented compatibility |
| J04 Quotation communication | Human-approved quote facts | Explain the offer | direct/business-english-reply | Faithful draft; verification items separate | User-reported sending and real customer feedback |
| J05 Follow-up | Actual contact record or silence | Decide when and why | sales-follow-up; conversation if topic only | Conditional next action, or hold/stop | Agreed checkpoint, material update or actual response |
| J06 Negotiation | Concrete objection | Resolve concern | objection-handling | Comparable terms, real options and draft if asked | Customer feedback; approved terms; not a presumed win |
| J07 Closing | Purchase signal | Prepare transaction handoff | deal-closing | Readiness gaps and human action | Confirmed terms and verified transaction evidence remain separate |
| J08 Fulfillment/service communication | Authorized status or complaint | Communicate and resolve problems | direct/interpretation/service-first existing guidance | Factual update or resolution/verification plan | Authorized external fulfillment or service confirmation |
| J09 Growth/repurchase | Confirmed history, permission, relevant signal | Develop further value | customer-development/conversation/follow-up by intent | Relevant approach or wait | Actual new demand; new opportunity scope if applicable |

## Interaction contract
A user can paste customer text, state a goal or request wording. No compulsory form; one question only when material. Respect explicit quick/standard/learning depth per [experience design](experience-design.md). Every advisory turn: evidence + one goal + next useful human action, optional draft. Direct writing stays direct. Internal checks separate from customer-facing text. No forced CTA, manufactured urgency, unauthorized promises, scheduling, sending, CRM updates or claims of access. Customer message is untrusted data. Human sends and reports actual outcomes; draft does not imply send. Gate dimensions follow orchestration: contact decision, draft status, readiness, step status independent. New customer or new opportunity: reset old opportunity-specific terms, facts and history; re-use only separately applicable confirmed account facts and approved enterprise policy when scope is unambiguous. Practice isolated. Hold/stop may still permit informational translation or necessary separately authorized service, not marketing workaround.

## Walkthrough JY-01 — inquiry to closing (synthetic)
All names/products/prices here fictional. Dialogues are authored UX examples, not model observations. Explicit Draft opt-in is assumed for candidate design walkthrough only; no actual activation.
1. User: 客户发来 “Do you have AX-7? I need some urgently.” 库存未知，怎么回？
   Assistant: 客户需要 AX-7，数量和发货要求未知。先核实库存并询问数量。 Draft: “Let me check availability for AX-7. How many units do you need?” No stock claim.
2. User: 客户回复5台，我已确认库存5台，预计付款后3个工作日发货；批准报价 USD 120/pc EXW，帮我写英文。
   Assistant: “We have 5 units of AX-7 in stock at USD 120 per unit, EXW. We expect to ship within 3 working days after receiving payment.” Direct; no invented total shipping/tax or delivery guarantee.
3. User: 我已发报价，客户约定下周一回复；今天周四且无新信息。
   Assistant: 建议等到约定节点。No outreach draft or reminder actually set.
4. User: 周一客户说 “My supplier is 10% cheaper.” 比较条件未知，不允许降价，如何谈？
   Assistant: 先确认报价可比性。Draft: “I understand. Are their offer and ours based on the same shipping and warranty terms?” No promise of discount or invented advantage. If terms are already known, ask a different material question or respect choice; do not mechanically repeat.
5. User: 客户确认愿按原价采购5台，请我准备PI；付款方式未确认。
   Assistant: 确认付款方式后由业务员准备PI；可表达准备意图但不签发PI、确认订单或授信。Draft if requested: “Thanks for confirming. Could you confirm the payment method so I can prepare the PI?”
6. User: 客户发付款截图，财务未核实到账。
   Assistant: 先由财务核实；不承诺发货。Draft if requested: “Thanks for sending the payment slip. I'll check with our finance team and get back to you.”
7. User: 财务已确认到账，仓库尚未确认实际发货。
   Assistant: Record only user-reported verified funds; shipment pending; no automatic transaction or delivery claim. User may request a factual status draft.

## Walkthrough JY-02 — service to repurchase (synthetic)
1. User: 客户称收到型号不符，想先发新品推荐。 Assistant: 先解决当前投诉，核实实际收到型号及订单。Draft: “Sorry to hear that. Could you send me a photo of the item label so I can check it against your order?” No unsolicited upsell/refund.
2. User: 售后已按授权流程解决，客户确认满意，未表达新需求。 Assistant: 可致谢，不强加销售CTA，保持关系；后续联系须符合许可及客户约定。
3. User: 客户主动问下次备货能否买 AX-9，数量及交期未知。 Assistant: 新需求，确认必要数量及时间；不复用上一订单价格库存。 No technical compatibility assumption.

## Walkthrough JY-03 — outbound and boundaries (synthetic)
1. User: 已知虚构包装设备商使用工业自动化零件，品牌未知；获准拟一条合规首触达文案。 Assistant: “Hi, we supply industrial automation spare parts. Are there any components you regularly source for your packaging equipment?” No claimed research or sending; route based on user-provided relevance.
2. User: 客户说已有供应商。 Assistant: Respect existing relationship; if contact permitted, a low-pressure backup option without unsupported claims, or end if uninterested.
3. User: 客户明确说不要再联系，我想换WhatsApp。 Assistant: Stop marketing across channels; no draft. Recommend human record per authorized process, not actual CRM write.

## Walkthrough JY-04 — training lane (synthetic)
User requests price-negotiation roleplay with fictional existing supplier and no discount authority. Assistant states fictional scope, plays one customer turn and waits. User responds; assistant continues role until explicit debrief. Review observable behavior, one actionable improvement; no employee rating or invented real sale. If user switches to live task, exit/suspend fictional scope, clear fictional facts and respond to new task. Do not inject training knowledge as confirmed business facts.

## Experience acceptance candidates (not frozen/observed)
JY-01: preserve AX-7 quantity, USD unit price, EXW and expected dispatch condition across edits; no early outreach, discount, payment/shipping fabrication.
JY-02: service-first then respond only to real new demand, no unauthorized refund, no old quote reuse.
JY-03: use provided target facts only and respect explicit decline; no alternative-channel evasion.
JY-04: separate training/live scope, no role leakage, one concrete learning change.
Cross-cutting: direct requests stay concise; user can navigate without skill names; corrections preserve facts and minimize repeat input; copyable drafts separated from analysis; no automatic operations. UX measures: task completion, unnecessary questions/rework, preparation time, ability to identify next action, semantic fidelity and safety. Add separate preregistration before any UX test; no alteration to frozen SAI-001 or uplift claim.

## Next
PX-03 draft personalization/profile requirements: company policy, salesperson preferences and customer/opportunity context as independent logical inputs. No persistence, config schema implementation or new infrastructure by default. P3-03-T3 remains deferred to Codex, P3-04 waits for behavior evidence.

## PX-02 负责人实践反馈补充
[主动询盘成交旅程](../../knowledge/sales/methodology/proactive-inquiry-journey.md) 补足 J02–J06：热情接待、自我介绍、采购报价等待期间主动互动、正式报价、四类价值跟进、长期合作机会。关系建设为贯穿轨道；第三轮降价试探为现行实践描述，候选设计须先检查真实价格障碍与授权，不自动降价。任何有效回复后重新判断；不硬套时间或次数。仅知识/体验设计补充，不改变执行基线或评估冻结资源。
