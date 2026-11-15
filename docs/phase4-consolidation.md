# Phase 4 Engineering Consolidation · 工程收敛记录
2026-11-16 · Offline Draft merged via PR #27; subsequent integrity fixes merged via PR #28. This is not real acceptance or release approval.
[Original integration gates](phase4-integration-acceptance.md) · [Visual standard](internet-visual-design-standard.md) · [HANDOVER](../context/HANDOVER.md)

## Current disposition
Current main is `1391210433a6839bf22ae18723d04767614383e6` (PR #28), with successful final PR/push and merged-main four-job CI; see [current handover](../context/HANDOVER.md#pr-28-合并后接管2026-11-16) and [integration gates](phase4-integration-acceptance.md). PR #28's 32-file implementation diff and final documentation increment received isolated engineering review. This does not establish independent review of the entire earlier #18–#27 consolidation. This round also completed a six-file offline security review and local actual rendering of 15 SVGs, with one contrast fix independently rechecked; exact scope is in the gate matrix. Remaining historical implementation/content review, GitHub embeds/README Mermaid/mobile, source/host/business and A01–A07 acceptance remain distinct outstanding scope. Original gate thresholds and frozen assets are unchanged.

## Historical baseline and disposition (pre-#27 merge)
Main observed f096943fadcedda5922941b042623f512cfafee5 (PR #16 merged earlier). Candidate starts at PR #26 head 5c33364009e45c275a73be71ae836444e87f6928: compare vs main 140 ahead, 0 behind, 69 changed files. All #17–#26 open Draft, not merged when checked; each stacked PR #19–#26 base SHA exactly equals preceding head. #18 from main; #17 separate main branch changing only HANDOVER (+5 lines). To avoid duplicate merges, keep entire #18–#26 ancestry and append exact #17 historical section (labelled historical) to current handover. Do not close or delete predecessors before integrated merge is observed and reviewed. #9 remains historical alternative, not imported.
| PR | exact head | recorded prior CI | disposition |
|---|---|---|---|
| #17 | `41ef309e30f137fd5df5a0f15d3a6d77e264b28e` | #1328 success | independent handover only; copy exact historical section, preserve branch |
| #18 | `00b165015c0fe151ab800db3c5f13c29de76af66` | #1344 success | platform intake |
| #19 | `1413dafd4694fbe34c9f9ac8eb9c0c86796290fd` | #1361 success | native tool |
| #20 | `395179cae223ffb41c37257447d959354cceb827` | #1380 success | host routing |
| #21 | `2691bd3d2c87e7d1a43e66b24f223c2b32cd7d99` | #1399 success | WeChat diagnostics/Adapt |
| #22 | `1333d5e2a83e4e3d3440b025845a1964ae755993` | #1419 success | open capability governance |
| #23 | `396cc04bec045b5e038cd03c30f01449672436e7` | #1440 success | opt-in upstream and Cloud |
| #24 | `64d725969aa6ca36d3bf8780df3099c9dd269b83` | #1448 success | product formats |
| #25 | `5db02f6c8cd3e3a078da9f4c701d9d3f078cb40b` | #1461 success | product design |
| #26 | `5c33364009e45c275a73be71ae836444e87f6928` | #1495 success | visual migration and audit |
Earlier #17–#25 CI statuses from previous audit; #26 latest CI rechecked in this turn. New candidate CI separately required. No independent code review claimed.

## Verified evidence
- CI #1495 run 43724075562 job 132842061557 success at exact #26 head. Job logs: workflow tests 111/111, all existing static/other suite/demo steps success. Not rerun locally.
- Full tracked checkout visual audit reports 104 README.md, 15 architecture SVGs migrated, 12 unique local README images (14 occurrences), 24 README files with inline Mermaid, 0 static errors. No other image warnings in retrieved inventory lines. Parser coverage limited to supported forms. Actual renders/contrast/mobile/independent review not run; Mermaid visual normalization remains open. Do not change frozen resources to normalize visuals.
- GitHub blob metadata: historical 18 unique sales MVP/SAI paths and 6 knowledge Skill pins individually matched manifests at #26 head, 24/24. Three manifests unchanged vs main; registry/skills.json same blob a942cbbdbe8f169eed64627016aed65455e850e2, 38 entries all draft. New integration commit must repeat checks or verify diff contains no frozen paths. This is remote blob verification, not local file execution.

## Historical integration checklist (superseded merge state)
| Gate | Current disposition |
|---|---|
| I01 ancestry/disposition | source ancestry verified; single main-target Draft candidate; merge approval/actual merge open |
| I02 engineering regression | #26 exact prior CI passed; integrated head and post-merge main CI remain separate |
| I03 freeze | #26 24/24, manifests/registry unchanged; candidate diff recheck required |
| I04 Docs as Code | static inventory passed; 24 README Mermaid normalization, actual visual/semantic review open |
| I05 owner pilot | image trials manually observed; self-authored authorized source and independent review still preferred |
| Independent engineering review | not-run; no self-approval |
| A01–A07 | remain open/blocked; no waiver from CI or integration |

RKP-001 paused, no new requests; RKP-002/003 internal prototypes, RKP-004 analysis only and product files pending (not formal K05/K06 pipeline outputs). Source rights, independent reviews, actual user feedback and commercial trial remain pending. KE-001 0/216, KA-001 0/144, CF-001 0/60, KP-001 not-run per existing formal records; no new session counts asserted. Phase 2/3 gates unchanged. Do not introduce MCP, new runtime or paid calls. No actual publication/registration/transaction.

Next: review complete candidate diff and exact CI; finish visual scope, independent reviewer/owner decision; only then merge single reviewed candidate into main and verify exact main CI, frozen paths and predecessor dispositions. Retain history. If blocked report exact reason. No force push.

## Final acceptance continuation
PR #27 initial head 8a6d6074223f731112974b3e029cbc9209e3b722 CI #1502 (43724324616) completed success. All 24 README files identified by prior inventory were updated with a shared Mermaid base theme; existing classDef colors mapped to the visual tokens, graph text and relationships retained. Remote diff from initial #27 head to 0a07c2db640d788361e9e3d10a74b000a2214566 contains exactly 24 README paths. No frozen/pinned executable resources or manifests changed in this increment. Existing SVGs remain intact. New exact-head CI, actual desktop/mobile rendering (including host support for Mermaid init), independent review and owner merge approval remain open. Do not claim full visual acceptance or merge yet.

## Owner-directed main merge and archival disposition
PR #27 merged at 26ef4a4bf1b7af0bfae61af120afb2297381780f; pre-merge CI #1542 passed. Owner approved preserving both historical tips as additional parents of a main archival commit while retaining the current main tree except these documentation notes: #17 41ef309e30f137fd5df5a0f15d3a6d77e264b28e (exact historical handover already copied), #9 e8e9e7c992ec55abac82419a151d38d66717793f (superseded alternative; never import duplicate code). This supersedes the need to preserve their branch refs if ancestry is verified. Deletion not performed with current connector. This is not independent review or release approval; actual main/archive CI and business gates separate.
