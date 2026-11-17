# Sales Assistant Practice v0.2 Draft package

This package is a manual-load candidate and does not replace the installed Practice.2 entry or frozen v0.1.0. It does not activate automatically and does not add a registry entry.

## Generate

From the exact integration checkout, use the versioned builder. It refuses an existing output, verifies the source commit when requested, copies only tracked templates/references, writes a file manifest and creates a deterministic ZIP.

```sh
python3 hosts/codex/build_practice_v0_2_package.py \
  --source-root "$PWD" \
  --expected-commit 3e56d63d2db53f0ba71a2f6a550a1bda6c7f4c6e \
  --output /private/tmp/zhul-sales-assistant-practice-v0.2-draft.zip
```

Current generated SHA-256 from the versioned builder at the owner-acceptance baseline (`0ae5b08f28511d83232ee255ec55f30732603fd1`): `7d6093122acccf10f28b9c71f589d9f75a19394490019eb7ec13c18c5b48bf4c`.

## Manual load and acceptance

Copy the unzipped directory to an explicitly named candidate path such as `~/.agents/skills/zhul-sales-assistant-practice-v0.2-candidate`, then start a fresh isolated session and explicitly select it. Use only synthetic or authorized input. Keep raw responses, model/host identifiers and tool receipts outside Git. Run T01–T12 with the fixed input hashes from the private pilot workspace; apply independent HCQC. A draft-only answer may omit auxiliary `assistant_text` only when the draft is complete; translation/interpretation still require it. To exit, say “停止/退出 Draft” and close the session; to roll back, remove only the candidate directory and re-select the existing `zhul-sales-assistant` entry. This package is Draft and requires owner review before any host adoption.
