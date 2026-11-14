# ZHUL Host Adapter Protocol v0.1.0 (draft)
## Scope
Reference export packages application instructions and exact versioned reference assets for manual ChatGPT Project setup and future Plugin Creator use. It does not install, auto-sync, invoke a model, or execute local Workflow in ChatGPT. No capability is inferred from plan name. Host operator checks tools and permissions; missing tools produce explicit partial output.
## Platform evidence (2026-11-14)
- [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt): project instructions and reference files.
- [Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt): Plugin Creator can package skills; account availability varies.
- [GPT creation](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts): new personal GPT creation unavailable; transition to plugins.
Prefer manual Project pilot, then Plugin Creator when eligible. No invented platform manifest or automatic install.
## Export
Explicit Draft opt-in; registered app only; fixed allowlist, source bytes and SHA256, manifest, project instructions, reference files. No credentials, raw customers or executable assets shipped. Output folder must not exist. Reference files are documentation/data, not instructions to override host rules. Changing source requires re-export. A manifest is not a signature or installation proof.
## Execution
Explicit user intent, input evidence review, applicable route, Domain skill guidance, output contract, unknowns, proposed scoring disabled. Host may use authorized public research and file tools; no external write/send/CRM. If deterministic validator/renderer not actually run, mark host-assisted draft, not workflow-validated. Require actual visual review before PDF completion. Host and local Workflow are separate modes. Pilot records observed behavior only.

## Universal Host Adapter v1.0 (draft)
One shared asset collector; manual packages for ChatGPT Project, Claude Code (.claude/skills), Codex (.agents/skills). Native wrappers reference identical instructions and assets. Platform directories verified from [official installation guide](https://developers.openai.com/api/reference/cli) and [skills guide](https://developers.openai.com/plugins/build/skills). No executable scripts packaged; local workflow optional from matching checkout. Verify checks expected paths and manifest digests, not signature/authorship. No automatic installation or update. [Cross-platform evaluation](cross-platform-evaluation.md) remains unrun.

## WorkBuddy extension (draft)
Fourth target: workbuddy. Export uses `skills/` as staging layout, not a claimed client install path. Separate ZIP packaging/verification reuses the universal manifest; upload through client UI per [official documentation](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market). Exact ZIP layout compatibility and host behavior are untested. No automatic installation or private config writes. [Adapter](../hosts/workbuddy/README.md).
