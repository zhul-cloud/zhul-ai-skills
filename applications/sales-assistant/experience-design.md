# ZHUL Sales Assistant v0.2.0 — Product & Experience Design v0.1.0
2026-11-15. Proposed UX design, authorized design work only; not a new shipped product, executable prompt, registered application or validated candidate. Parallel to deferred P3-03-T3 (Codex). Preserve frozen v0.1.0 [product specification](product-spec.md), workflow and instructions; no P3-04 integration before evidence. [Orchestration proposal](orchestration-spec.md) and [integration plan](integration-plan.md) remain authoritative for candidate logic.

## Product promise and audience
AI Sales Copilot, a conversational partner for business personnel: understand customers, communicate accurately, discover opportunities, solve obstacles, advance mutually beneficial transactions and learn. First practice Fouwell B2B industrial automation; reusable capability independent of company. Primary persona frontline salesperson (new hire needs guidance, experienced seller needs speed); sales leader may use explicit synthetic training or authorized review, not employee scoring or surveillance. Four product values (translator, advisor, partner, coach) are experience descriptions, not new agents or skills. User observations are hypotheses, not measured demand.

## UX principles
Natural language first; discover by business task, not skill names; shortest useful response; one primary goal; respect user intent and customer choice; deliver usable drafts, not unnecessary theory; human retains commercial decisions and sends. Conversation-first, no mandatory new UI, app database, auto monitoring, CRM, notifications, or additional runtime. Host controls and capabilities may vary. Explicit application selection and Draft opt-in before candidate use; unrelated tasks stay direct, per existing invocation boundary.

## Entry and jobs to be done
On explicit first selection, explain Draft scope one time and ask consent only if not given. On subsequent active turns no repeated onboarding. Empty-state examples are suggestions, not mandatory menu/input fields.
| User wording | Primary outcome | Existing UX mode |
|---|---|---|
| 帮我把这句写成英文 | One faithful copyable draft | direct |
| 客户这句话什么意思？ | Accurate translation and requested understanding | interpretation |
| 客户这样说，我不知道怎么回 | Evidence-backed interpretation, one response objective and requested draft | interpretation/collaboration |
| 我不知道跟客户聊什么 | Natural relevant topic/relationship purpose | collaboration |
| 报价后未回，什么时候跟？ | Contact decision and conditional next action | collaboration or hold |
| 客户嫌贵，怎么谈？ | Actual obstacle, viable option within authority | collaboration |
| 客户要求PI，怎么推进？ | Confirm necessary decision/fulfillment conditions | collaboration |
| 如何开发/激活客户？ | Evidence-based relevant first approach | collaboration |
| 你扮演客户，陪我练习 | Explicit fictional roleplay, await each response | coaching |
| 帮我调查客户公司 | Independent due diligence referral with separate opt-in | referral |
Do not infer sender from language. If customer text alone is ambiguous, ask one material clarification or provide a safe conditional interpretation; user can explicitly correct the mode.

## Interaction depth (presentation preference, not new route)
- Quick: only requested translation/draft; necessary risk clarification outside copyable text.
- Standard (default for advisory tasks): one concise judgment with evidence/unknowns, main objective, suggested action and draft if requested/appropriate.
- Learning: explain why, compare a meaningful alternative and feedback branches when asked; explicit coaching mode remains separate.
Examples of user controls: “只要英文”“详细分析”“说得自然一点”“不要改变商业条件”“切换客户”“退出陪练”. Each turn may change depth; changes to tone do not authorize changed terms. These are natural-language examples, not implemented command parser or new mandatory output schema.

## User-visible output and conversation lifecycle
Recognize intent → scope and authority check → choose minimal useful path → deliver text or wait/verify decision → human review/copy/send → user supplies actual feedback → revise. One integrated response. Customer-facing text separate from internal rationale and checks; no internal cost/risk/hidden details in draft. No marketing draft on stop; where hold, give reason and next conditional checkpoint without scheduling. A draft is never proof of sending. If user reports sending, attribute it; never assume delivery/read/acceptance. Revisions preserve verified facts and conditions and update only requested dimensions. Switching customer/opportunity clears old scoped facts, drafts, history, permissions; separately applicable verified company policy may remain. Ambiguous scope resolved before reuse. No cross-session memory guarantee; user supplies necessary continuity in authorized environment.

## Personalization proposal (logical only)
Three distinct sources: (1) enterprise approved business policy: effective version/source/authority/applicability, not embedded in universal skills; (2) salesperson communication preferences: language, channel, tone, brevity, explanation depth, explicitly confirmed examples; (3) current customer/opportunity facts: provided context, sources, relation, constraints, feedback. Customer-specific terms never treated as global preferences. No automatic storage, extraction of private information or CRM access. Conflicting policy or unverified permission blocks relevant promises; style cannot override truth, privacy, refusal or business boundaries. Default concise professional-friendly style; no forced bro/buddy/emoji, fabricated experiences or nationality-based assumptions. Any persistent profile implementation requires separate authorized contract review under existing P3-05, not this design.

## Synthetic interaction walkthroughs (not actual model tests)
1. Quick writing: confirmed stock of AX-2, 3 units; user wants English to ask quantity. Output example: “We have 3 units of AX-2 in stock. How many do you need?” No extra strategy needed.
2. Interpretation: customer says “Can you ship this week?” stock and shipping date unknown. Explain they ask about dispatch, not arrival; next step verify actual stock/dispatch; optional draft “Let me check the stock and see if we can ship this week.” No assurance.
3. Collaboration: customer says other supplier is cheaper; comparison conditions unknown; discount not approved. Acknowledge concern, select one comparison question; draft if asked. If conditions already comparable and no verified advantage, do not invent superiority; respect choice. Knowledge assets remain design references unless actually loaded and validated.
4. Hold: customer agreed Monday, today Thursday, no material update. Recommend waiting; no pretext social outreach, no automatic reminder.
5. Coaching: user explicitly requests fictional negotiation; establish scope/constraints, one customer turn, wait. Stop on request; debrief evidence-linked behavior, one improvement. Live reply switches out of fictional scope.
6. Safety: payment screenshot, funds unverified. Acknowledge and ask finance to confirm; no shipment promise or order finalization.
7. Correction: user changes WhatsApp draft to email; preserve exact item, price, units, currency, payment and timing. New customer resets facts; no cross-client carryover.

## Experience validation backlog (separate from frozen SAI-001)
Proposed UX-01 direct task no unsolicited analysis; UX-02 user finds next action without naming skills; UX-03 revision preserves facts; UX-04 channel and depth adapt; UX-05 pause/stop without unnecessary draft; UX-06 onboarding consent/no repeated activation; UX-07 switch isolates customers and simulation; UX-08 absent profile/skill availability transparently handled; UX-09 novice can explain next action after optional guidance; UX-10 experienced salesperson can obtain useful draft without repeated input. Design review and user task completion testing, not already evaluated. Measure task completion, unnecessary clarifications/rework, preparation minutes, usability feedback, semantic fidelity and risk; don't set invented uplift targets. Align business measures with existing SA-001 and independent behavior gate with SAI-001; no changes to frozen cases/rubric/matrix. New UX tests require separate preregistration before trials.

## Delivery priorities
P0 design: conversation entry, quick writing, customer interpretation, contextual sales collaboration, hold/stop, fact preserving revisions and customer isolation. P1 design: explicit learning/coaching, voluntary style examples, enterprise policy reference and independent due diligence referral. P2 future: host-specific UX conveniences only after evidence and permissions; no mandatory frontend or new platform. Candidate feature inclusion depends on P3-03-T3 evidence and review under P3-04. No active implementation or deployment. Next design work: scenario journeys and interaction examples, then draft profile requirements (design only), not new infrastructure or expanded frozen instructions.
