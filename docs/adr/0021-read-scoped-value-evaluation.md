# ADR-0021 · Read-scoped value evaluation

- Status: authorized contract refinement candidate; implementation and independent review tracked in [HANDOVER](../../context/HANDOVER.md). No release or source-rights approval.
- Date: 2026-11-16
- Authority: owner requested short business scenarios, investigation of the programmatic evaluation gate, a direct scoped repair and independent recheck; root approved this minimal design before implementation.
- Prior decisions: narrows the assessment gate in the [manual workflow](../../applications/knowledge-assistant/workflow-spec.md); preserves [ADR-0017](0017-phase4-integration.md) staged capture/draft boundary.

## Context

At `64c4f5b5e9c727441de51f5e3ab70dfddb9e751f`, RKP-005 learn planned successfully but explicit evaluate returned needs-input with read confirmed and derive unapproved. That implementation followed the documented deliberately conservative all-assessment derivative gate; this is a permission-contract revision, not a historical code defect. The existing [Evaluator](../../skills/domain/knowledge-evaluator/SKILL.md) distinguishes value judgment from authorized distillation and requires unmet rights to remain a gate to the latter.

## Decision

Reuse the existing planner and bridge. Move only explicit evaluate before the derivative gate, after Draft, category, read and readable-source checks. It plans a non-derivative value/limitations judgment within the actual permitted reading scope. Derivative unknown and denied both leave that judgment eligible; denied means do not derive, and unknown remains unresolved. A host must still verify actual scope and keep the response within it; the planner neither establishes copyright permission nor enforces response semantics.

Compare/review/distill/register/content-handoff retain their current derivative gate, including distill's preliminary evaluator route. Read unknown still needs input, read denied and product/sensitive still block, unreadable material needs input, and absent explicit Draft consent stays inactive. No schema, frozen Skill, pin, registry, architecture topology or new dependency changes. The bridge continues mapping false derivative declaration to unknown without changing the caller's flags. Evaluation returns a plan only: no model call, knowledge draft, registration, public or commercial use.

## Alternatives and consequences

Keeping the old gate preserves behavior but prevents the requested read-scoped evaluation. Setting derive true just to run would misstate authorization and is rejected. Relaxing all assessment modes exceeds the demonstrated need. Blocking evaluate only for explicitly denied derivation would conflate the separate scopes and differ from learn. The selected small revision changes the planned status for explicit evaluate only, and may require callers to update expectations; it does not silently license an output. Actual host and source review remain necessary.

Rollback restores evaluate after the original derivative checks and the previous tests/documentation in the same reviewed change. No persisted source or asset migration is needed. No-build/manual guidance was considered; adapting the existing internal planner makes the CLI consistent with the bounded task without new infrastructure or upstream code.

## Validation

Planner tests cover provided/partial material across unknown/denied/confirmed derivative scope, read unknown/denied, exclusions, unreadable sources, Draft consent and unchanged later gates. Bridge tests cover read-only evaluation without metadata/editorial claims, source exclusions/failure, unchanged integrity checks, and actual provided-intake → bridge subprocesses using a Chinese path and exact multiline UTF-8 bytes. The only new report is the existing local bridge report; source/request bytes remain unchanged and no model, asset, registration or publication is executed. These deterministic checks do not validate rights, model behavior, independent business effect or release. Actual commands/results and independent review are recorded in HANDOVER rather than inferred from this plan.
