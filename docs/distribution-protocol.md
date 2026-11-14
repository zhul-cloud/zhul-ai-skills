# ZHUL Distribution Protocol v0.1.0 (draft)
Distribution is distinct from release, package integrity and observed host behavior. Only a trusted, reviewed Universal Host Adapter bundle from the operator's authorized checkout may be used. Digests are not signatures or publisher authentication; never install unknown bundles. No network, marketplace, global/home-directory deployment, host execution or automatic update.
## Native deployment
Claude Code and Codex: explicit existing project path; only one managed skill directory; Draft and mutation confirmation separately required. Refuse existing unmanaged skill, tampered files, symlinks, unexpected payload and wrong host. Status checks files, not discovery. Managed update requires verified existing bytes and a different bundle digest; same semantic version is allowed for draft iterations, lower version requires rollback. Archive prior payload outside host discovery under .zhul-distribution; rollback selects exact bundle ID. Archive snapshots are not formal releases. Explicit rollback opt-in for draft. Retain backups; no uninstall or garbage collection in v0.1.
## Safety
Single local operator, trusted filesystem, no simultaneous operations or running host during changes. Stage and verify before replacement; handled rename failure attempts restoration. No crash-atomic guarantee or malicious local-state protection. If interrupted, inspect archive and target before retry; do not delete backups. Verify after install. No automatic startup or claims of host availability. Protect project and keep local archives out of Git.
## ChatGPT
Universal Project bundle export and integrity check only; human manually sets instructions/attaches files. No account mutation, upgrade, rollback or plugin publication claim. Keep old trusted package to manually restore.
## Acceptance
Offline temporary-directory install/update/rollback, integrity and negative tests; actual Claude/Codex discovery and ChatGPT Project behavior separate. Draft can be used in authorized trial, not released. [Manager](../distribution/README.md).

## WorkBuddy
Manual client upload of reviewed candidate ZIP only; shared universal export plus [pack/verify](../hosts/workbuddy/README.md). No managed client install/update/rollback. Keep trusted prior ZIP for operator-directed recovery; actual import format and recovery behavior require host validation.
