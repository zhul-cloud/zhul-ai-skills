# Phase 4 · Integration & Acceptance
2026-11-15 · Draft integration review. Owner authorized entering integration phase. Do not expand feature scope or treat engineering as real effect.
## Frozen engineering baseline and consolidation
Main before integration: 55fa3c2d329ec3f82e3615ae338b2d2f4334559a. Latest stacked head d3897a14c98759f187b14cc53c56ac0ce28846b8. Observed exact PR heads and Actions all success:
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
| Gate | Required evidence | State before final CI/merge |
|---|---|---|
| I01 branch/dependency/diff | exact ancestry, all prior CI, one main-target candidate and duplicate disposition | developer comparison done; actual integration PR/merge separately verify |
| I02 engineering regression | registry/doc tests, old offline pipeline, mocked HTTPS demo, supplied text demo and stage CLI regressions | prior 72 workflows tests and mock demo success; repeat at candidate and main exact revision |
| I03 freeze | historical 18 paths + 6 knowledge candidate pins match exact blobs, unchanged manifests; registry Draft only | verify candidate/main tree |
| I04 Docs as Code | application/integration SVG in Git, corresponding embeds and editable source; XML/relative link check; actual rendering | structural review/CI and manual visual check separate |
| I05 owner pilot preparation | self-authored text or selected authorized source, staged guide, no synthetic-as-real | local supplied-text path and pilot guide; no real trial yet |
| A01 K03 | R01–R08 local source coverage, semantics, permissions, enterprise facts, independent review and owner | open, see [K03 handover](../knowledge/phase4-k03-handover.md) |
| A02 K04 real input/security | actual approved URL, source rights, transport and egress/security assessment, actual scope and fallback, no platform access guess | not-run; local text path does not close live gate |
| A03 knowledge Skill effectiveness | KE-001 216 formal sessions as designed, 100% critical / >=90% functional / >=10pp incremental or reviewed ceiling exception | 0/216 |
| A04 knowledge application | KA-001 144 formal sessions, actual host loading/trigger and review | 0/144 |
| A05 content | CF-001 60 sessions, human source/rights/originality/accuracy, actual compatible host | 0/60 |
| A06 knowledge product & feedback | KP-001 actual approved experiment, recorded unique cohort and receipts/refunds/cost/effort, independent reconciliation, owner stop/revise/continue | not-run |
| A07 production registration/release | explicit exact version/scope authorization, isolation and prior gates; separate publish/transaction decision | blocked pending evidence, no release |
I-gates allow reviewing an engineering baseline for main; A-gates remain separate. No release, paid model API, scraping, account access, real source/publication/transaction, knowledge registration or changing freezes. Actual CI, approval, merged status and independent review must be reported separately; this record is not a claim of independent self-review. Existing Phase2/3 SAI/BP/NS unchanged.
## Owner pilot
Use [real knowledge pilot](../workflows/knowledge_value_chain/real-knowledge-pilot.md) in a trusted local checkout. Start with one non-sensitive self-authored note, no bulk Wiki transfer. No need for revenue or account connection until ready for a separately approved actual demand experiment. Use isolated independent review and exact scope; do not invent required approval or observation. If missing, stop at last valid private output.

## Subsequent consolidation
See [Phase 4 engineering consolidation](phase4-consolidation.md) for post-#16 branches, exact evidence and open gates. Original thresholds and historical records are unchanged.
