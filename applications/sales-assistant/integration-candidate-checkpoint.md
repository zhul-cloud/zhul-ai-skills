# Sales Assistant · integrated Draft checkpoint

Status: Draft, isolated integration candidate; not an approved merge, release, knowledge activation or production implementation.

## Fixed inputs
| Input | Exact commit | Scope |
|---|---|---|
| main | `550aceac06a19912c94c5d1cac68cb51efc0f5f4` | Canonical starting tree |
| PR #47 | `7e97b616877a3aa4a264e72954e4ab38d53a2e02` | Practice.2 safety / communication |
| PR #46 | `d82a4f8e7ff3b450d520dfd716f65ff6092b8cc8` | 365 scenario source inventory and review metadata |
| PR #44 | `c56c61996033703aa1f2f413852c3d27a31f00f9` | Enterprise resources, selection, context reference, ERP handoff |

Integration procedure: transplant only paths explicitly listed as changed on each PR (38 union, 33 non-overlapping exact original blobs, five common narrative documents reconciled against main). The older Practice.2 source branch lacks 42 pre-existing main paths outside this declared change set; preserve them, including SR-001 records. Do not treat a full-tree overlay as a merge. All five unique Practice.2 files were also compared to the repair commit parent and main; their pre-repair and main blobs match. All non-overlap #44 paths were compared against its earlier base and main. Common README, sales README, knowledge README, CHANGELOG and HANDOVER preserve each intended increment and main history. One new checkpoint document. No source PR rewritten or closed.

## Evidence boundary
Frozen assets and SP-001 preregistration must match main; previous PR-specific regressions do not prove combined behavior. No course originals, local candidate knowledge payloads, real customers or credentials in this tree. No reference marked approved by this operation. Current Practice.2 evidence, PDF environment/P06/HCQC gates and enterprise source gaps are recorded in [acceptance handoff](sales-acceptance-handoff.md); [365 scenario audit](../../research/analyses/sales-scenario-365-audit.md) distinguishes source pin checks from semantic and rights review. The reference planner and context packet checker remain separate offline helpers, not an automatically executing assistant, host auth or memory persistence. Existing user-facing Practice entry cannot read private files or CRM. Do not change that boundary.

## Follow-on
Verify candidate tree and freeze, run combined static/engineering checks in a trusted isolated checkout, review policy conflicts (including S7 payment, restricted material and context isolation), then prepare a separately pre-registered synthetic integrated packet/response pilot. Only approve/load precise knowledge excerpts after source rights and independent semantic review. Actual host refusals, business facts, persistent memory, production ERP interface and real user acceptance require actual authority and evidence. No automatic merge or main changes.
