# SR-001 engineering preflight · 2026-11-16
Checked fixed candidate revision `8d719d11935303f58f6fd6201b0cee797cc8a605` using GitHub read-only tree/blob and exact-file retrieval (not a local checkout, not a CI run). Maintainer/developer preflight, not independent review. Main at check: `18b5f4c800ddde191e1d42a9883324b3354ba4d0`.

| Check | Observed |
|---|---|
| Registered original skill blobs unchanged | 38/38 |
| Candidate manifest names, original/candidate blob pins, versions, docs | 19/19 |
| Candidate frontmatter and supported Markdown relative links | 19/19; no checked issues |
| Findings mapped | H01, M01–M04, L01–L03 (8) |
| Existing test paths | 20/20 present |
| Existing supporting resource pins | 3/3 |
| SAI/KA/SA frozen or pinned references | 28 entries, 24 unique paths, all match |
| Historical SC-002 reference | actual historical blob 941415bca8304530568417925e1477c5e7b5e329 confirmed; both records corrected |
| New case/rubric mapping | 45/45, every candidate covered |

## Preflight correction
Several positive cases claimed a source/record existed without actually giving it, or relied on vague synthetic evidence. Before any generation, replace 12 such prompts with explicit synthetic excerpts or conditional evidence records, and update their corresponding expected behavior; v0.1.1 packet, still 45 cases. No candidate SKILL, existing test, manifest or original pin changes in this follow-up. These are proposed fixed inputs for controlled comparisons, not real approvals, real review evidence or actual tool actions. Keep reviewer criteria separate. All 405 planned new generation sessions remain not-run; original-suite cohorts remain unchanged. No paid API, no manual dispatch, no PR. Standard Python checks, actual existing-case execution, independent review and formal acceptance remain pending.

## Local next gate
Use authorized full checkout of this branch (no force reset or overwrite user changes); use existing reviewed Python dependencies. Run `python3 evals/skill-review-repair-001/verify.py` then `python3 scripts/run_checks.py`. Save actual stdout/stderr and exit codes outside repository. Do not report local or CI pass from this remote inspection. Freeze final case/arm/resource and reviewer-only criterion packet before generation; decide approved budget and actual host/isolated reviewers. No activation or install of isolated candidates by ordinary install.py. See [plan](README.md).
