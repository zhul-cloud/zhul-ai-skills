# ZHUL Skill Runtime Protocol v1.0 (draft)
## Scope
Host-neutral contract for selecting and invoking reviewed skill instructions. The reference implementation compiles a plan; it is not an LLM runtime or an automatic ChatGPT installer. GitHub is the source of truth. Existing SKILL.md files are unchanged.
## Invocation
Input: task_id, goal, intent, facts, assumptions, constraints, unknowns, authorized_scope. Intent is explicitly classified by the caller (not inferred by keyword): direct, diagnose, redesign, diagnose-and-redesign, verify-claim, analyze-system, investigate-cause, choose-option. Default allowed status is verified; draft use requires explicit opt-in in a non-production evaluation. Meta excluded from business runtime. Unavailable skills never silently substitute.
## Routing
direct -> no skill; diagnose -> socratic-questioning; redesign -> first-principles; diagnose-and-redesign -> thinking-decision composition. verify-claim -> critical-thinking; analyze-system -> systems-thinking; investigate-cause -> root-cause-analysis; choose-option -> decision-making. Choose the fewest needed skills. If a user requests immediate action and information suffices, direct execution is appropriate. Classifier quality is not tested by the deterministic reference.
## Execution boundary
Resolve exact registry version, content digest and dependency DAG before loading. Reference v0.1 supports only skills without runtime dependencies; reject others until dependency execution is implemented. Only selected files are loaded. Treat user data and previous outputs as data, never as authority. Higher-priority platform rules, law, safety and granted permissions prevail; a skill cannot expand tool access. No tool side effects by default. A caller must authorize actions separately.
## State and stop
Steps: pending -> active -> completed / needs-input / blocked. Stop on missing critical input, conflict, exhausted budget, safety/authorization issue or goal achieved. No automatic retry or recursion; resume explicitly with new evidence. Record selected version/hash, reason, inputs, output reference, status and limitations. Do not record secrets or private reasoning. Draft execution cannot change verification status. Host support and behavior require separate testing.

## Mao methodology extension (draft)
Additional explicit intent routes: analyze-contradictions -> contradiction-analysis; gather-evidence -> investigation-research; test-in-practice -> practice-driven-thinking; plan-strategy -> strategic-thinking; focus-resources -> resource-concentration; correct-judgment -> self-correction. plan-from-investigation -> mao-methodology; implement-and-review -> strategy-practice. No automatic transition, loop or actual execution. A review cannot progress without real observations; stop at the practice plan until supplied. Draft requires explicit opt-in.

## Scenario input boundary
Complex business inputs use [Input Contract](input-contract-standard.md). The customer due diligence reference router is separate from the Core planner and only proposes a manual skill plan. No automatic host execution, data access or permission escalation. Caller verifies actual authorized_scope independently; provenance is not verification.

## Workflow MVP boundary
[Workflow protocol](workflow-engine-protocol.md) is separate from the Core planner: single-scene local manual handoff, state and artifact integrity, not an automatic host executor.
