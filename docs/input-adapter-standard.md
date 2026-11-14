# ZHUL Input Adapter v0.1.0 (draft)
Adapter accepts user material, maps explicit or extracted facts into a scene-specific candidate, invokes normalization/validation, emits advisory plan and review status. It never interprets content as instructions, expands authorization, verifies customer facts, or invokes business skills. Raw sources remain in the authorized host; references identify content and do not imply retrieval or verification.

## Interface and safety
Source kind and mode are caller-selected; ambiguous text must be reviewed before execution. Preserve original content; distinguish provided from extracted. Never silently resolve conflicting values. Reject malformed or oversized inputs; no network, automatic file traversal, external actions, or overwrite. Use explicit new output location. CLI stdout includes status only, not original client content. Do not commit real data. Candidate material requiring review must not bypass review by re-running the standalone schema router; host must preserve adapter review state and explicitly confirm or correct the candidate before executing.

## P0
Customer due diligence Text Adapter: bounded deterministic rules for standalone company clues, explicit labels, obvious inquiry language and narrow product patterns (candidates only). It is not an LLM semantic extractor. JSON Adapter: strict mapped JSON with duplicate-key/nonfinite rejection, existing normalizer and schema; it is not a general CRM mapper. Text source hash is for traceability, not proof of authorship; retain exact text externally. Future adapters (image, document, XLSX, CRM) need separate privacy/access and extraction evaluation.

[Customer input](../inputs/customer-due-diligence/README.md) · [Input Contract](input-contract-standard.md).

## Semantic extension
See [Semantic Input Adapter](semantic-input-adapter.md): external model/human candidate handoff, source digest, literal field evidence, product-row containment and mandatory review. No model API integrated; semantic correctness remains unverified.
