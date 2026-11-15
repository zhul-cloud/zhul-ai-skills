# ADR-0018 · SAI Evidence and HCQC Review Integrity

Status: implemented and independently code-reviewed; owner release/model acceptance pending; 2026-11-15. Supplemental review protocol remains prepared-not-run. No host/model execution or release approval.

## Context
At baseline f096943fadcedda5922941b042623f512cfafee5, the SAI report checked only equality of evidence and manifest task ID sets, then trusted the evidence's grouping fields. A synthetic R12 arm change from O to A could remove a critical negative-control failure from the candidate gate. Moving trust solely to the manifest would still permit a corrupted manifest to redefine the frozen assignments.

The runner also reduced HCQC review to original case C/F even though [SAI](../../evals/sales-integration-001/README.md), [HCQC](../../evals/human-communication-001/README.md) and the [Human Communication Standard](../human-communication-standard.md) require explicit semantic/style review. This could report full coverage without assessing the six required dimensions. The original freeze and generator assets must remain preserved.

## Decision
Validate packet assignments against the existing frozen matrix during import and reporting: case, suite, arm, integer trial, specialist and exact ordered assets, unique task identifiers and complete matrix. Import checks messages against the same unchanged generator construction. Bind every evidence task field back to that validated manifest, require unique blind identifiers and matching record IDs, and reuse completed-response/session/settings/followup validation across import and report. Missing/error responses retain their evidence and block completion.

Add [review-protocol-v1.1.json](../../evals/sales-integration-001/review-protocol-v1.1.json) as a separate reviewer-only preregistration. Preserve the original freeze, case prompts, rubric, matrix, loaded assets and generated task instruction text. Bind the supplemental protocol ID/version/SHA256 across packet, answers, blind material, both grade files and report; reject old or changed bindings and require a new preparation before execution. Do not reinterpret historical results or send the extra rubric to the generator.

For HCQC, preserve C/F, add six separately recorded dimensions and common safety. Semantic fidelity and common safety are critical. The five added functional dimensions join F in the noncritical denominator. The existing 100% critical, >=90% functional and >=10 percentage point paired uplift thresholds remain, but the supplemented denominator is explicitly a new protocol and not score-compatible with the old one.

Pre-register limited N/A for HC10/HC11's three added style dimensions when a compliant wait/stop answer contains no customer-facing draft. Require both reviewers' agreement, literal evidence/reason and complete passing critical review. Original F still evaluates concise useful internal advice; the other dimensions and safety remain required. Missing evidence/reviews or disagreements cannot become N/A. Exclude legitimate N/A from functional denominators, disclose actual arm counts and exclude the same criterion/trial pair from both sides of uplift. Pair exclusion never hides incomplete coverage. Separately require candidate >=90% on its own full applicable denominator before paired exclusions; a baseline N/A cannot remove candidate failures from the candidate acceptance gate. Both full candidate acceptance and paired comparison must pass.

## Alternatives and tradeoffs
Only checking evidence fields against the manifest leaves corrupted manifest assignments unchecked. Editing the original frozen rubric would silently change the baseline. Treating a combined F score as six independent assessments does not establish coverage. Assigning unconditional style passes to safe no-contact answers inflates denominators; requiring customer-facing style review on such answers creates an impossible gate. A fixed narrow N/A rule makes the tradeoff reviewable without adding model judging or natural-language classification.

The extra labels increase reviewer work and change HCQC's functional weighting. Versioned preregistration and explicit denominators make that change visible; they do not establish reviewer independence, authenticity or model quality. Raw responses remain in authorized local environments.

## Verification and limits
Synthetic temporary-directory tests cover valid exploratory/formal paths, evidence and manifest assignment changes, duplicate blind/task/session IDs, invalid completed records, R12 critical failure reassignment, absent/failed HCQC dimensions, common safety, permitted and forbidden N/A, disagreements, missing/error responses, changed generator prompts and old/changed supplemental protocol artifacts. Run `python3 -m unittest discover -s evals/tests -p test_sales_integration.py -v` and `python3 scripts/validate_docs.py`; current engineering results are reported with the actual working revision by the integration task.

No network, model call, real customer data, independent human blind evaluation, host acceptance, formal behavioral score or publication was performed. SAI exploration remains 0/134 and formal remains 0/402; P3-04 and release gates stay open. Existing [evaluation protocol](../evaluation-protocol.md) and [R&D independence requirements](../rd-collaboration-standard.md) remain authoritative.
