# 烛龙知识助手 | ZHUL Knowledge Assistant
ID knowledge-assistant · v0.1.0 Draft · manual-pilot candidate, not registered, host execution not-run. Unified entry for learning, knowledge value judgment, evidence-based distillation, review and registration proposals. [Product](product-spec.md) · [Workflow](workflow-spec.md) · [Manual instructions](mvp-instructions.md) · [Pilot](manual-pilot.md) · [KA-001](../../evals/knowledge-assistant-001/README.md).

## 应用架构

![ZHUL Knowledge Assistant Architecture · 烛龙知识助手应用架构](../../docs/assets/architecture/knowledge-assistant-architecture.svg)

<details>
<summary>Mermaid source · 应用架构逻辑图</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 U["User · 链接 / 资料 / 笔记"]:::app
 A["ZHUL Knowledge Assistant · Draft"]:::app
 G["Explicit opt-in / scope · 人工确认"]:::gate
 R["Intent & next-step plan · 参考路由"]:::workflow
 S["Provided source · 实际提供的材料"]:::planned
 O["Learning / candidate / next step · 草稿"]:::app
 E["Independent review + owner approval"]:::gate
 K["Knowledge System · 授权登记另行执行"]:::planned
 C["Content Assistant · K05 planned"]:::planned
 U -.-> A -.-> G -.-> R
 S -.-> R
 R -.-> O
 O -.-> E -.-> K
 K -.-> C
 classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
 classDef workflow fill:#F1ECFF,stroke:#6941C6,color:#17233E
 classDef gate fill:#FFF3D9,stroke:#975711,color:#17233E
 classDef planned fill:#F6F8FF,stroke:#64748B,color:#475569,stroke-dasharray:5 4
```

</details>

## 技能协作
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 I{"Goal · 当前目标"}:::workflow
 L["Direct learning · 快速学习"]:::app
 C["Collector · 采集方案"]:::skill
 E["Evaluator · 价值"]:::skill
 A["Analyzer · 比较"]:::skill
 D["Distiller · 蒸馏"]:::skill
 R["Reviewer · 内容审查"]:::skill
 G["Independent evidence / owner · 人工门禁"]:::gate
 P["Publisher · 登记方案"]:::skill
 I -.-> L & C & E & A & D & R
 D -.-> R -.-> G -.-> P
 classDef workflow fill:#F1ECFF,stroke:#6941C6,color:#17233E
 classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
 classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
 classDef gate fill:#FFF3D9,stroke:#975711,color:#17233E
```
蓝色应用/交付，紫色计划，青色六项注册 Draft，琥珀色人为门禁，灰色候选边界。虚线均为概念或手工交接，不是自动执行。参考 [preview.py](preview.py) 仅选择下一步及可选固定文本 scaffold；不读取来源、不调用任何网络/模型、不写文件、不登记知识，未接入 launch/invoke 或新 registry 项。真实线上验证 K04.5、K05 内容助手、许可及独立验收另行处理。
## K04.5 integration candidate
[Capture-to-knowledge bridge](../../workflows/knowledge_value_chain/online-integration.md) checks actual extracted text against a source record and proposes one step, optionally maps private human editorial draft. It does not change manual activation, automatically fetch or invoke the app/model, or grant registration permission. Real online trial remains open.

Explicit `evaluate` now plans only value and limitations within confirmed read scope, with derivative scope unknown or denied. All later derivative/review/registration routes retain their existing gates; no skill pin or actual execution changes. This authorized contract refinement replaces the earlier conservative assessment gate; see [ADR-0021](../../docs/adr/0021-read-scoped-value-evaluation.md) and [manual commands](manual-pilot.md).

## K04.6 Native host pilot (separate Draft)
[Native tool integration](../../docs/native-tool-integration.md) · [Codex pilot instructions](native-pilot-instructions.md). The original manual MVP and pins are unchanged. Host must explicitly select this separate opt-in candidate, validate scope and permissions, then invoke the fixed WeChat adapter via native Python. No MCP, no automatic model or registry dispatch. Actual host trial remains not-run.

## Four-platform native capability extension (Draft)
[Host capability contract and architecture](../../docs/host-capability-adapter.md) · [cross-host pilot instructions](host-pilot-instructions.md). ChatGPT Chat/Work, Codex, Claude Code, WorkBuddy use a shared route policy and existing knowledge skills. Browser observation is manual learning, not an adapter record. No automatic install, any live host trial or new Skill pin.

[RKP-001 Codex 原生预检记录](native-validation-record.md)：真实指令加载与离线回归已核对；来源权限和独立安全/网络审查仍待确认，实际在线执行未尝试。

RKP-001 更新：已执行一次 Codex 原生 Adapter 调用，返回阻断记录、未获得正文；详见上述记录。真实正文解析与学习验收仍开放。
