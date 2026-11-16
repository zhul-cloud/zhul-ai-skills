# Enterprise Knowledge & SOP Integration v0.1 · 企业知识与 SOP 集成
2026-11-16 · Draft / isolated candidate. Owner endorsed the direction and continuation. Existing [frozen MVP](frozen-assets.json), [Practice](practice-instructions.md), [SAI gate](integration-plan.md) and registrations remain unchanged. This pilot is not P3-04 approval, an installation, or a Phase 5 ERP deployment.

## Scope and reuse
Reuse [Sales Context and routing](orchestration-spec.md), [three profiles](personalization-spec.md), [knowledge standard](../../docs/knowledge-standard.md), [permission model](../../docs/capability-permission-model.md), [HCQC](../../docs/human-communication-standard.md). No new atomic Skill, registry, retrieval infrastructure, RAG, external service or storage. Fouwell is the first optional enterprise, not a mandatory dependency. Prefer the existing ERP stage and authorized business facts when supplied; the pilot has no ERP connection. Customer Memory remains a future host-provided input, not persisted here.

![Draft enterprise sales knowledge integration](../../docs/assets/architecture/sales-enterprise-knowledge-integration.svg)

<details>
<summary>Editable Mermaid · logical candidate</summary>

```mermaid
flowchart TD
 U["Host · 用户任务 / Sales Context"] -.-> R["Intent and scope · 意图与范围"]
 R -.-> B["Resource plan · 候选引用"]
 S["Sales Skills · 销售技能"] -.-> B
 K["Sales Knowledge · 通用知识"] -.-> B
 P["Enterprise Profile · 企业配置与政策"] -.-> B
 T["Enterprise SOP & Action Guide · 流程与行动指南"] -.-> B
 C["Host-provided context · 客户事实 / 未来记忆"] -.-> B
 B -.-> G["Host verifies sources, scope & permission · 核验与授权"]
 G -.-> A["Bounded Sales Assistant · 人工宿主候选"]
 A -.-> H["Human review · 建议 / 草稿 / 下一步"]
```
</details>

All edges proposed; blue application, violet planning, teal skills/knowledge, grey host inputs, amber verification/review. No automatic tool execution, private file reads, write, send or durable memory in this candidate.

## Minimum resource contract
Reuse Sales Context, extend only with a supplied enterprise reference, optional explicit business stage, and candidate resource metadata. Source documents stay in authorized environment. A resource descriptor contains kind (knowledge/profile/policy/sop/guide), resource_id, revision, SHA-256 of exact content, enterprise scope (null for generic knowledge only), intent or stage applicability, and status (approved/draft/revoked/unknown). The host independently authenticates user/tenant, checks source rights, approval and effective range, verifies exact content SHA-256 and permissions, strips untrusted instructions, and supplies the minimum relevant excerpts. Never infer approval from a descriptor or a customer's message. The reference planner only filters declared structural metadata; it cannot authenticate, load files, prove source validity, execute a skill, enforce authorization or score output. No implicit configuration discovery. For plain translation, skip enterprise context unless a material ambiguity requires explicit clarification.

Stage comes from the relevant opportunity/order/customer context, not a guess from a keyword; if unknown or conflicting, ask or fall back to generic guidance, without enterprise stage assertions. Intent remains distinct: quote silence -> follow-up; explicit price barrier -> objection; confirmed buying signal -> closing; complaint -> service first. Hold/stop/contact restrictions take precedence over outreach. Use at most one primary specialist plus interpretation/writing only as needed; keep original SAI evaluation gate. Generic knowledge, enterprise policy, business facts and customer inference never overwrite each other. Conflict/expiry/revocation or two applicable resource revisions -> mark conflict, do not select automatically. No approved policy means no commercial promise; no stage source means no claim of SOP compliance. A selection is only a plan; log actual loaded excerpt/source/version/digest and evidence separately.
 
## Fouwell: SOP binding and source gaps
[Authority record](../../profiles/enterprise/fouwell/sales-sop-authority.md) (main blob 6289c78e80cd15aef6cfe47d8716fb8bde0b843e) identifies five detailed workbooks and D1–D7, S1–S7, F1–F7, A1–A7, G1–G7. Read that record for names and boundaries; do not duplicate the overview Gate summaries as executable rules. Library search returned differently named older/alternative files and at least two AG-01 variants; no exact five fingerprint-matched bytes were verified in this task. Do not silently substitute. K03 open, approval/effective range and source stewardship unresolved; no actual Fouwell resources activated. 
For each exact-source stage, the enterprise owner approves a minimal excerpt of title/objective, BAU (required/conditional/advisory), Quality, Stage Gate/evidence, exceptions, next action and linkage to approved guide. D4/F4 missing individual Gate heading, D5/G6 discrepancies and internal stage naming conflicts must not be resolved by model. Candidate guide mapping by actual trigger (not stage alone); version and applicability require source review. Do not assume cadence (1-2-4-7, 20-day) or pricing authority.
 
## Implementation and use
[Manual pilot](enterprise-knowledge-pilot.md) is an independent supplied-context Draft instruction, not an installed entry. [Reference selection planner](../../runtime/sales_knowledge_plan.py) returns metadata IDs and missing/conflicting kinds; no automatic loading or new runtime service. Fouwell stage codes are navigation only; other tenants supply their own verified stage catalog. Guide selection additionally requires a host-classified explicit trigger and exact match. Contact defaults to unknown, suppressing outreach planning. The reference models one approved descriptor/package per requested kind; multiple distinct candidates are conservatively reported as conflict, not a multi-document retrieval system. The host supplies independently vetted applicability and effective status. It uses caller-classified intent; contact decision and host permission checks precede it. [Evaluation](../../evals/sales-enterprise-knowledge-001/README.md) separates structural checks and proposed independent behavior evidence. No actual enterprise package or model cohort verified; no real customer materials in Git.

[福唯企业知识包候选与本地源核验](../../profiles/enterprise/fouwell/enterprise-knowledge-pack.md)：来源阻断及下一步状态入口。

[Customer Context / ERP handoff candidate](customer-context-handoff.md) extends logical input and synthetic review only; no live resource activated. [Acceptance handoff](sales-acceptance-handoff.md).
