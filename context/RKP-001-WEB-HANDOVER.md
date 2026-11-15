# RKP-001 / K04.7 · ChatGPT Web Handover

2026-11-15 · Owner requested saving current work and handing subsequent implementation to ChatGPT web.

## Checkout and status

Continue from remote branch `feat/rkp001-native-validation`, based on `feat/host-capability-adapter` at `395179cae223ffb41c37257447d959354cceb827`. Pre-handover head `f328d7a` includes all diagnostic and upstream comparison work. Fetch actual latest HEAD; do not assume main includes this branch. PR #18/#19/#20 were open and stacked at last inspection, checks passed for their inspected heads. This validation branch has been pushed but has no PR created by this session. No merge/release authorized by this handover.

Read AGENTS, HANDOVER, native-tool-integration, host-capability-adapter, native/host pilot instructions, [actual validation record](../applications/knowledge-assistant/native-validation-record.md) and [upstream adoption comparison](../research/analyses/wechat-adopt-comparison-001.md).

## Actual results

- Collector actual text read, six application Skill pins matched. Explicitly selected Knowledge Assistant Native Draft; no installed discovery proof.
- Workflow tests: 103 passed at diagnostic code; 38 skills static checks and docs checks passed. Upstream reader offline self-test and synthetic parser smoke check passed. No independent security certification or successful live article capture.
- RKP initial error: generic IntakeError, historical cause cannot be recovered.
- R2: HTTP non-200, status unspecified.
- R3: HTTP 302, destination unobserved.
- R4: HTTP 302, Location categorized `access-check`; target path marker inspection only, not visited. All failures not-read, no source text. Native wrapper invoked actual child and validated blocked records; this is not acquisition success.
- Each subsequent diagnostic attempt was explicitly requested by owner; no automatic retry, redirect following, login or identity/proxy switching. Raw source identifiers/records remain in private local temporary directories, not Git. Web session cannot assume those local files are accessible.

## Owner decisions

Owner confirms provided material is lawful public/non-sensitive for local reading and authorizes local Draft evaluation/analysis/distillation/review; do not repeatedly ask the same scope questions. This is not permission to publish, commercially reuse, register knowledge, bypass verification or change frozen assets. Owner insists normal product use must not require copying text every time and wants existing open source reused instead of more custom parsing. Saving HTML/provided text is only fallback, not the solution accepted as complete.

## Next work — not yet implemented

1. Review scoped **Adapt** of agent-wechat-reader, pinned commit `0d5b167239f135934dced0411b0fb887d35bf9be` (v1.0.1), MIT copyright 2026 Luos. Entire single script and license reviewed locally; no executable vendored or globally installed. Preserve license/NOTICE and modifications if adopting.
2. Reuse upstream extraction/metadata rather than write another parser. Retain native fixed tool/host approach; add only minimal upstream output-to-provenance contract mapping. Current source schema requires unknown metadata; introducing verified observations requires explicit versioning/tests, not fabricated v0.1.0 fields.
3. Upstream request defaults differ: same-host redirects and browser→WebView retry. Do not blindly execute defaults after an access-check signal. Candidate needs scope-bounded network/redirect handling and stop-on-verification; do not weaken DNS/TLS or private-output protections.
4. PDF candidate `sijiyizhan-lab/wechat-article-pdf` at `e0457714c79ccecffec48c82b6a68b0d6a05c612` only partly reviewed, not run. Avoid importing its PDF/images/browser scope unless necessary and separately reviewed.
5. Compare adapted candidate with original on synthetic fixtures, then separately approved normal real source; README support claims and offline tests do not establish RKP-001 compatibility. Actual access-control barriers remain a stop condition. Native browser/user-completed normal verification would be a separate proposed route requiring real tool/permission evidence, not simulated Adapter success.
6. Only after actual content and scope exist, continue local knowledge engineering with explicit loaded Skills; source truth, derivative rights, self-review versus independent review, registration and release remain separate.

Existing diagrams and Mermaid sources are versioned under docs; no architecture changed in these diagnostics. Any subsequent application/integration design must preserve diagram delivery rules. No MCP, new Agent Runtime, paid API, automatic external publishing/transaction or formal knowledge registration. Owner has paused implementation here for web continuation; do not describe adoption, source access or K04.7 acceptance as completed.

## Web continuation update
Intake head `716bbc108d0986e13567b452955af93ab2881bf4`. Implemented offline Adapt candidate described in [comparison](../research/analyses/wechat-adopt-comparison-001.md); code/licensing, integration, and synthetic regression submitted on this branch. No upstream network/CLI defaults, redirect, retry, metadata schema change or permission relaxation. No new RKP-001 live request; latest R4 still blocked. Review exact PR CI, independent security and separately authorized accessible public article before any live claim. No merge or release authorized.
