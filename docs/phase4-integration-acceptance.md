# Phase 4 · Integration & Acceptance
验收条件与历史集成决策见下；当前版本、行为计数和授权范围统一见[交接](../context/HANDOVER.md#当前状态)，试验首次响应与逐版复核见 [RKP-006 唯一证据](../applications/knowledge-assistant/validation/rkp-006-manual-chain.md)。工程、模型行为、宿主和业务效果分别验收。
## Frozen engineering baseline and consolidation
Main before integration: 55fa3c2d329ec3f82e3615ae338b2d2f4334559a. Historical stacked head d3897a14c98759f187b14cc53c56ac0ce28846b8. Observed exact PR heads and Actions all success:
| PR | head | CI | disposition |
|---|---|---|---|
| #8 | 8d2af4b9 | 1258 | retain K03 developer audit |
| #9 | e8e9e7c9 | 1262 | alternative prototype, preserve history, do not merge |
| #10 | cd8dc887 | 1277 | retain canonical offline pipeline |
| #11 | c4a114c9 | 1297 | retain online architecture/adapter |
| #12 | 615a51bd | 1302 | retain six Draft skills |
| #13 | fb1aabc1 | 1305 | retain Knowledge Assistant |
| #14 | 546e059d | 1313 | retain bridge and diagram standard |
| #15 | d3897a14 | 1320 | retain Content Assistant and product feedback |
#9 vs #10: both use human evidence excerpt and deterministic drafts, not AI. #9 supports inline text, normalized whitespace hash duplicate reporting, CNY-like arbitrary currency codes, optional feedback, stricter classification/license and output location; #10 supports bounded Office text nodes, sidecars, separate read/derive/public/commercial flags, CNY/USD and exact source digests; its later bridge and content/product stages supply pending feedback, per-channel authored sections, distinct purposes and version binding. Keep #10–#15 as one canonical path, adopt #9 boundary improvements, not its parallel files/CLI, dedup semantics or weaker unified draft scope. Numeric limits max 10^12 / six fractional decimal places; caller declarations still not authentication. No raw source upload. [ADR-0017](adr/0017-phase4-integration.md).
## Integration gates
| Gate | Required evidence | Current state / historical evidence |
|---|---|---|
| I01 branch/dependency/diff | exact ancestry, all prior CI, one main-target candidate and duplicate disposition | [当前基线/范围](../context/HANDOVER.md#当前状态)；[#9 重复实现决策](adr/0017-phase4-integration.md) |
| I02 engineering regression | registry/doc tests, old offline pipeline, mocked HTTPS demo, supplied text demo and stage CLI regressions | [固定版本 CI/本机/复核历史](../context/archive/HANDOVER-2026-11-16-before-compaction.md#pr-30--rkp-006-合并前固定候选证据2026-11-16)；[RKP-006 工程证据](../applications/knowledge-assistant/validation/rkp-006-manual-chain.md)，各版本检查范围不互相替代 |
| I03 freeze | historical 18 paths + 6 knowledge candidate pins match exact blobs, unchanged manifests; registry Draft only | main audit: 18 sales frozen paths + 6 knowledge candidate pins match Git objects; CRLF checkout correction preserves original hashes |
| I04 Docs as Code | application/integration SVG in Git, corresponding embeds and editable source; XML/relative link check; actual rendering | local independent actual render15/15 SVG (553 text), one contrast defect fixed and rerendered; [scope](internet-visual-design-standard.md#7-2026-11-16-本地-svg-独立视觉复核). GitHub embeds/24 README Mermaid/mobile remain unverified; static audit is separate |
| I05 owner pilot preparation | self-authored text or selected authorized source, staged guide, no synthetic-as-real | [RKP-005 场景证据](../applications/knowledge-assistant/validation/rkp-005-scenarios.md)；[RKP-006 唯一证据](../applications/knowledge-assistant/validation/rkp-006-manual-chain.md)；[当前缺口](../context/HANDOVER.md#当前状态) |
| A01 K03 | R01–R08 local source coverage, semantics, permissions, enterprise facts, independent review and owner | open, see [K03 handover](../knowledge/phase4-k03-handover.md) |
| A02 K04 real input/security | actual approved URL, source rights, transport and egress/security assessment, actual scope and fallback, no platform access guess | [RKP-001 actual blocked attempts](../applications/knowledge-assistant/native-validation-record.md) recorded, no accepted source/body; owner paused. Independent offline code review completed this round; actual egress, rights and live acceptance remain open. Local supplied text does not close live gate |
| A03 knowledge Skill effectiveness | KE-001 216 formal sessions as designed, 100% critical / >=90% functional / >=10pp incremental or reviewed ceiling exception | [正式 KE 协议](../evals/knowledge-engineering-001/README.md)；[当前计数](../context/HANDOVER.md#当前状态) |
| A04 knowledge application | KA-001 144 formal sessions, actual host loading/trigger and review | [正式 KA 协议](../evals/knowledge-assistant-001/README.md)；[当前计数](../context/HANDOVER.md#当前状态)。探索性文本复核不替代正式 cohort 或安装/发现证据 |
| A05 content | CF-001 60 sessions, human source/rights/originality/accuracy, actual compatible host | [正式 CF 协议](../evals/content-products-001/README.md)；[当前计数](../context/HANDOVER.md#当前状态) |
| A06 knowledge product & feedback | KP-001 actual approved experiment, recorded unique cohort and receipts/refunds/cost/effort, independent reconciliation, owner stop/revise/continue | [KP 试验协议](../evals/content-products-001/README.md)；[当前状态](../context/HANDOVER.md#当前状态) |
| A07 production registration/release | explicit exact version/scope authorization, isolation and prior gates; separate publish/transaction decision | blocked pending evidence, no release |
I-gates allow reviewing an engineering baseline for main; A-gates remain separate. This matrix grants no release, paid model API, scraping, account access, new online-source access, publication/transaction, knowledge registration or freeze changes. Actual CI, approval, merged status and independent review must be reported separately; exploratory owner-practice text is not proof of customer effect or formal independent acceptance. Existing Phase2/3 SAI/BP/NS unchanged.
## Owner pilot
Use [real knowledge pilot](../workflows/knowledge_value_chain/real-knowledge-pilot.md) in a trusted local checkout. Start with one non-sensitive self-authored note, no bulk Wiki transfer. No need for revenue or account connection until ready for a separately approved actual demand experiment. Use isolated independent review and exact scope; do not invent required approval or observation. If missing, stop at last valid private output.

## Subsequent consolidation
See [Phase 4 engineering consolidation](phase4-consolidation.md) for post-#16 branches, exact evidence and open gates. Original thresholds and historical records are unchanged.
