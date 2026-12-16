# 烛龙内容助手 · ZHUL Content Assistant

Codex v0.1.0 可从[三助手安装指南](../../hosts/codex/assistants.md)单独安装。以下手工候选与历史验证记录保留原状态。

v0.1.0 Draft · K05 · manual host candidate, not registered or installed. Content Factory is the capability and workflow direction; Content Assistant is its user entry. Reuse [Knowledge Assistant](../knowledge-assistant/README.md), [Knowledge Value Chain](../../docs/knowledge-value-chain.md) and [K05/K06 staged workflow](../../workflows/knowledge_value_chain/content-products-feedback.md).
![Content Assistant Architecture · 烛龙内容助手应用架构](../../docs/assets/architecture/content-assistant-architecture.svg)

<details>
<summary>Mermaid source · 应用架构与能力协作</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 U["User · 创作目标 / 受众 / 原创经验"]
 K["Fixed Knowledge · 来源证据 / 知识版本"]
 A["Content Assistant · Draft"]
 G["Scope gate · 同版独立评审与用途批准声明"]
 T["Topic & viewpoint · 选题 / 原创观点"]
 W["Authoring · 人工或宿主辅助"]
 P["Channel adaptation · 公众号 / 小红书 / 抖音"]
 R["Editorial review · 保真 / 原创 / 权利 / 平台规则"]
 O["Content pack · 可编辑草稿"]
 U -.-> A
 K -.-> G -.-> A
 A -.-> T -.-> W -.-> P
 P --> O
 O -.-> R
 R -.->|另行负责人批准| H["Future publication · 未接通"]
 O -.-> B["K06 · 商业草稿另行授权"]
```

</details>

## Product · 产品规格
| Mode | Delivery |
|---|---|
| Topic | audience problem, candidate angles, thesis, what evidence or personal practice is missing |
| Outline | independent structure, knowledge claim map, boundaries and review needs |
| Author | original article, card text, spoken script; do not claim AI-generated actual outputs unless performed |
| Adapt | separate language/structure for each requested channel, same supported core assertions |
| Review | evidence/meaning/originality/privacy/rights/platform checklist with findings and retest |
| Product handoff | scoped content pack/version, audience/problem; separate commercial approval |
| Stop / unrelated | no workflow or background operation |
Simple requests need not call all roles; first MVP engineering command requires all three channels in its pack to exercise cross-channel evidence linkage. Manual mode may choose one. No forced branding, fabricated life experience, metrics or persuasive exaggeration.
## Capability collaboration (candidate roles, not registered Skills)
Topic/value analysis reuses knowledge-evaluator and existing decision/critical-thinking principles; claim mapping reuses knowledge-analyzer/distiller; evidence/rights review reuses knowledge-reviewer approach; existing knowledge-publisher is internal registration only. Actual reference loads must be explicit and pinned. Topic selection, editorial viewpoint, long-form authoring, visual card writing, spoken script and channel adaptation are product-level candidate responsibilities, not six new registered Skills or automated calls. First measure incremental value at application level; no duplicate registry entries or claims of reuse at runtime. The supplied manual instructions implement the initial behavior contract; any later standalone content skill must undergo lifecycle research, evaluation and review.
## Workflow
Explicit app selection + Draft consent → goal/audience and supplied fixed knowledge → scoped topic and evidence ledger → separate authored outputs with claim references → local pack contract check → independent editorial review + owner decision → separately authorized human publication or K06. Only the local pack formatting/checking code is deterministic. Scope assertions are not authenticated permission; no automatic publish, actual accounts, model call, graphic rendering, video generation, payment, customer data or new persistence. 
[Manual AI host instructions](mvp-instructions.md) · [Workflow and CLI](../../workflows/knowledge_value_chain/content-products-feedback.md) · [CF-001 / KP-001 evaluation](../../evals/content-products-001/README.md).

For handoff to K06 product design, use [product design standard](../../docs/knowledge-product-design-standard.md) after corresponding scope review. No product creation/publishing capability is implied by this link.
