# ADR 0013 — Sales Assistant bounded orchestration
Status: Proposed, P3-02 design, 2026-11-15. Requires review and independent evidence before integration. Does not supersede frozen MVP or bind Worldview.
## Context
Eleven sales Domain drafts overlap at intent boundaries and expose different status shapes. Existing composition protocol defaults to bounded sequential steps; Phase 2 infrastructure scope is frozen.
## Decision proposed
Use application-level logical Sales Context, explicit task and authority gates, one primary capability with optional interpretation and writing (max three sequential steps), separate contact/draft/readiness/step axes, and targeted pinned knowledge. Keep independent customer due diligence; no automatic sends, research, CRM, persistence, or new runtime. See [design](../../applications/sales-assistant/orchestration-spec.md).
## Alternatives
All skills loaded at once (more irrelevant instructions and unclear attribution); merge skills (loses reuse and changes frozen assets); new orchestration infrastructure (premature before evidence); bounded manual-host candidate (selected for testable comparison).
## Consequences and validation
Additional design-layer contract and conflict fixtures; may require human clarification and manual resource loading. Freeze assets, compare A/B/C/D and relevant routing baselines with independent reviewers, assess route decisions and outputs, regress direct translation, approval, privacy and opt-out. Static checks and actual host behavior pending. No release or automatic integration authority.
