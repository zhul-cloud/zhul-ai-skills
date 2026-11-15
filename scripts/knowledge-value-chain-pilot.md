# Knowledge Value Chain Offline Pilot
Phase 4 K04–K06 · v0.1.0 Draft · deterministic synthetic prototype, not accepted production features.
The owner asked to run the complete flow before using real knowledge. This candidate isolates a local, dependency-free proof of concept from still-open K03 source and independent acceptance. [Knowledge Value Chain](../docs/knowledge-value-chain.md) remains authoritative. No change to frozen assets, Skill registry, model behavior, ERP, publishing or release. This is not a model adapter, automatic semantic distiller, editor, social account connector or verified monetization engine.

## Flow
Source record (scope/authorization/license, fixed supplied bytes, coverage) → explicit candidate and evidence excerpt match → reuse/increment vs conflict/reject and manual draft-review assertion → common knowledge-linked article, image-card text and video script → checklist product draft → explicit cohort feedback and net-after-labor calculation. Original raw source and excerpt are not emitted; derived claims can still be sensitive, so the caller must review them locally. SHA256 is the supplied payload (sidecars are not original-file hashes). Lexical matching is not semantic support, originality, rights or independent review. All results remain Draft.

K04 direct: TXT, Markdown, HTML visible text, SRT/VTT text, DOCX main document text. PDF/images/audio/video/URLs/PPTX/XLSX require user-supplied approved text extraction, transcript or notes (`representation: user-extracted`); no download, OCR, platform API, video analysis or direct parsing for those formats. DOCX images, headers, comments and embedded objects are not reviewed. Unsupported/unreadable/duplicate/excluded explicitly marked. No network. Explicit classification and authorization must be supplied; not automatic sensitive-data or license detection. Product and sensitive or unknown categories excluded. Only bounded read of in-scope local files or provided text; no arbitrary external URI reads.

K05 creates deterministic editable prose/cards/script/checklist using caller-provided claims, viewpoints and actions. No AI-generated originality claim, no automatic publication. A reviewed candidate assertion gates the draft; the review itself is not verified. Shared evidence and version accompany all formats; editorial review must confirm facts, source rights and actual originality, channel policy, and human authorization. Content remains local even if source scope is public-candidate.

K06 models a unique nested funnel (exposures → qualified interest → paid orders, same cohort/window), currency, receipts/refunds/cash expenses, time and hourly cost. Net = receipts − refunds − cash expenses − hours × hourly cost. Real observed input remains unverified until actual records reconcile and owner approves; no inference from reach to accuracy or demand. Synthetic fixture: 100 exposures, 10 interests, 2 orders, CNY 180 receipts, 20 refunds, 30 expenses, 2h × 40 labor; net CNY 50 (fictional), paid rate 20% of interests. No sales or revenue happened.

## Run
From repo root, Python 3.12 (stdlib only):
```bash
python3 scripts/knowledge_value_chain.py --manifest scripts/fixtures/knowledge-value-chain-demo.json --mode synthetic --out /tmp/zhul-knowledge-demo.json
python3 -m unittest discover -s scripts/tests -v
python3 scripts/validate_docs.py
```
Choose a new output path outside the repo; existing outputs are never overwritten. Fixture and tests contain synthetic data only. For a real local preview, copy the fixture structure outside Git to an authorized local folder, use `mode: local-preview` in manifest and CLI; replace all synthetic values, identify source/permission/coverage and actual review, omit feedback until real evidence exists or mark observed-unverified. Source paths must be relative to manifest folder, not symlinks, and bounded; no raw originals or resulting local preview should be committed. Review every extracted claim and output before use. If blocked, resolve evidence rather than changing a label. Independent review and owner final acceptance remain mandatory.

## Acceptance
Unit tests cover end-to-end synthetic run, duplicate/product/source permission, evidence matching, path escape, main DOCX text, HTML script handling, injection-as-data, conflict/review gates, cohort distinction, negative/NaN/zero/missing metrics. Actual CI is reported separately at exact revision; no live host, model, publication or business evidence. K03 R01–R08 source-level and independent gates remain open; K04–K06 is only a limited offline candidate pending review, not a declaration that phases are fully accepted.
