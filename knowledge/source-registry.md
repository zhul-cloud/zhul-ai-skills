# ZHUL Knowledge Source Registry v0.1

状态：Draft · Phase 4-K01 · 2026-11-15

本登记表记录知识条目的来源、版本和使用边界。未登记来源只能作为待研究线索，不能直接蒸馏为知识或执行规则。

## Source record fields

每条来源至少记录：`source_id`、知识域、标题、来源类型、位置或 URL、固定版本/提交、访问日期、许可或授权范围、负责人、状态、观察、推断、限制和关联条目。

## Registered sources

| Source ID | Domain | Source | Revision | Authorization | Status |
|---|---|---|---|---|---|
| `internal-knowledge-standard-001` | Shared | `docs/knowledge-standard.md` | repository HEAD | ZHUL project governance | reviewed |
| `internal-target-architecture-001` | Shared | `docs/target-architecture.md` | repository HEAD | ZHUL project governance | reviewed |
| `internal-sales-knowledge-001` | Sales | `knowledge/sales/` | repository HEAD | ZHUL project asset | reviewed |
| `internal-fouwell-profile-001` | Enterprise Profile | `profiles/enterprise/fouwell/` | repository HEAD | proposal only; not production approval | draft |
| `internal-product-domain-001` | Product & Technical | `knowledge/product/` | repository HEAD | ZHUL draft domain | draft |
| `internal-procurement-domain-001` | Procurement | `knowledge/procurement/` | repository HEAD | ZHUL draft domain | draft |

## External and enterprise sources

No external or private enterprise source is approved by this change. Real customer records, credentials, commercial bottom prices, live inventory, orders and financial data must remain in their authorized systems.

## Review rule

Before a source becomes `reviewed`, verify identity, revision, license or authorization, scope and known limitations. A source record does not make its content true; it makes the provenance and review state visible.
