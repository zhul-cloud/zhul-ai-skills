# ZHUL Sales Assistant Practice output-contract v0.2 Draft candidate

This is a manual-load candidate package. It does not replace `zhul-sales-assistant`, does not modify the frozen v0.1.0 entry, and does not activate the candidate automatically.

## Manual load

Copy this directory to an explicitly named local candidate directory such as:

`~/.agents/skills/zhul-sales-assistant-practice-v0.2-candidate`

Start a fresh isolated session, explicitly select the candidate, consent to Draft, choose Practice/Sandbox as appropriate, and provide only synthetic or authorized input. Keep raw responses and tool receipts outside Git.

## Contract

Use `references/output-contract-v0.2.md`. A draft-only answer may set `assistant_text` to null when the draft is complete; translation/interpretation still require non-empty `assistant_text`. This is a candidate contract, not a release or permission system.

中文负责人操作指南见 `负责人试用指南.md`。
