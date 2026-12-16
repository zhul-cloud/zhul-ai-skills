# ZHUL Release & Evolution Protocol v1.0

For the v0.1.0 repository distribution, see the [Codex bundle](../hosts/codex/assistants.md). It packages three application entries. It grants no Verified status, new data permissions or automatic updates.

The [acceptance switch](rd-collaboration-standard.md#acceptance-switch) controls routine development and trials only. Verification and release requirements below apply in both modes.

## States
draft → verified → released (distribution record, registry remains verified) → deprecated. A verified skill requires same-content evidence: static checks, behavioral tests, review, source/license/security clearance and owner approval. A PR can contain drafts. Repository release and skill release are distinct; do not imply all skills are verified by a repository tag.
## Historical Codex sales assistant Beta trial
Beta describes the application trial channel only. Explicit selection and installation confirmation suffice for this single Codex entry. Its synthetic-only scope, human review and limits on external actions remain in effect. This does not promote any registered skill, approve model behavior, enroll a scheduler or authorize a new GitHub Release. See [direct installation](../hosts/codex/sales-beta.md).

## Release record
Record release_id, skill name/version, exact commit and skill payload digest, dependency versions, source revisions, test and review references, CI run, approval reference, target host, package SHA-256, release/tag URL and verification status. Verify payload did not change after approval; if changed, invalidate approval and retest. Keep package-only resources minimal; exclude tests, research, secrets and unrelated skills. Check external runtime references and package dependencies before release. Record distribution and actual installation separately.
## Execution
Prepare immutable candidate and evidence, request review and owner approval, then publish only with explicit authorization. No force push, tag overwrite, secret disclosure or unapproved marketplace upload. Verify downloaded artifact and host install in isolated environment if available; otherwise mark not-run. Maintain previous verified release for rollback. Rollback is a new audited action, not rewritten history; do not publish broken artifacts.
## Evolution
Record feedback_id, skill/version, host/model, reproducible input (redacted), observed/expected behavior, severity, evidence and owner. Track upstream revision changes and check license/security before adoption. Triage critical risks immediately; recommend disable/rollback but execute only with authority. Compare current and proposed version using frozen baseline and regression set; use SemVer and record design decisions. Close feedback only after evidence and review. Scheduled checks require a real scheduler and explicit setup.
## Limits
A skill file is guidance, not a scheduler, package installer or autonomous deployment service. No independent execution/host or approval means no formal release. For v0.2 development all skills remain draft until verified.

[Distribution Manager](distribution-protocol.md) implements local draft trial deployment only; install receipts and backups are not formal release or verified host behavior.
