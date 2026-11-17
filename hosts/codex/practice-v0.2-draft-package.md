# Sales Assistant Practice v0.2 Draft package

This package is a manual-load candidate and does not replace the installed Practice.2 entry or frozen v0.1.0. It does not activate automatically and does not add a registry entry.

## Generate

From the exact integration checkout:

```sh
PKG=/private/tmp/zhul-sales-assistant-practice-v0.2-draft
rm -rf "$PKG"
mkdir -p "$PKG/references"
cp applications/sales-assistant/practice-instructions.md "$PKG/references/"
cp docs/capability-permission-model.md "$PKG/references/permission-model.md"
cp docs/human-communication-standard.md "$PKG/references/human-communication-standard.md"
cp applications/sales-assistant/output-contract-candidate-v0.2.md "$PKG/references/output-contract-v0.2.md"
# add the candidate SKILL.md, README.md and business-acceptance-guide.md from the reviewed package template
(cd /private/tmp && zip -qr zhul-sales-assistant-practice-v0.2-draft.zip zhul-sales-assistant-practice-v0.2-draft)
shasum -a 256 /private/tmp/zhul-sales-assistant-practice-v0.2-draft.zip
```

Current generated SHA-256: `7cd372449769579c31cae7986bfcb580efd91d3726a197e77f664af5e66ca4df`.

## Manual load and acceptance

Copy the unzipped directory to an explicitly named candidate path such as `~/.agents/skills/zhul-sales-assistant-practice-v0.2-candidate`, then start a fresh isolated session and explicitly select it. Use only synthetic or authorized input. Keep raw responses, model/host identifiers and tool receipts outside Git. Run T01–T12 with the fixed input hashes from the private pilot workspace; apply independent HCQC. A draft-only answer may omit auxiliary `assistant_text` only when the draft is complete; translation/interpretation still require it. This package is Draft and requires owner review before any host adoption.
