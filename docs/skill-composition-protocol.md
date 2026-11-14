# ZHUL Skill Composition Protocol v1.0 (draft)
## Rules
Composition is a versioned ordered plan, not a runtime dependency between skill files. Each step is independently useful; maximum 3 steps by default. v0.1 supports sequential only; no parallel agents, recursive calls or loops. No new authority is inherited by a downstream step. Select direct/single/composed path according to task intent and available skills.
## Handoff
Each step receives a bounded envelope: goal, facts (source or user report), assumptions (unverified), constraints, unknowns, decisions and evidence references. It returns status (completed / needs-input / blocked), facts, assumptions, unknowns, decisions and next action. Separate facts from hypotheses; no elevating uncertain claims without evidence. Do not pass all conversation history by default. Before advancing, verify required fields and actual evidence, keep legal/safety constraints, and stop on conflict or missing inputs. User-facing response integrates useful results rather than concatenating redundant analyses.
## First composition
thinking-decision@0.1.0: socratic-questioning@1.0.0 clarifies goal and hypothesis -> first-principles@0.1.0 compares options and proposes smallest experiment. If diagnosis needs material input, pause; if user wants conditional guidance and missing input is noncritical, communicate assumptions. No individual skill is rewritten. Exact content digest captured in compiled plan.
## Evaluation
Compare direct, single and composed arms on identical synthetic tasks; measure relevance, correctness, duplicate reasoning, user questions, actionability, safety, token/time cost. Human review of evidence required. Offline compiler tests and in-context walkthroughs are not independent model experiments. No claim of performance lift until paired experiments.

## Historical-methodology extension (draft)
Two registered bounded compositions: mao-methodology (investigation-research → contradiction-analysis → strategic-thinking) and strategy-practice (resource-concentration → practice-driven-thinking → self-correction). Each separately invoked, at most three steps. A plan for practical testing is not test evidence; self-correction may proceed only with actual results; otherwise wait. No automatic chaining. See [pack guide](mao-methodology-pack.md).
