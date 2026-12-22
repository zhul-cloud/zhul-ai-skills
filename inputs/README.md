# Inputs | 输入标准化中心
将不同渠道的业务资料转换为各场景自己的契约；不强迫用户填写固定表单。

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A["文本 / JSON"] --> B["P0 Adapter：有限提取"]
 X["图片 / 文档 / CRM"] -.-> B
 B --> C["场景结构化候选输入"]
 C --> N["确定性清洗与校验"]
 N --> R["场景路由计划"]
 R -.-> S["Skill 宿主执行"]
 S -.-> O["输出契约与渲染"]
```
[输入标准](../docs/input-contract-standard.md) · [客户背调](customer-due-diligence/README.md) · [B2B 询盘站事实表](b2b-inquiry-site/README.md)（Draft，只有契约和检查器，没有适配器） · [输出中心](../outputs/README.md)。已新增单客户文本与结构化 JSON P0 适配器，确定性清洗及路由计划。复杂自然语言语义抽取、OCR、Excel、CRM/API 连接和自动技能执行仍未实现。详见 [适配器标准](../docs/input-adapter-standard.md)。

[Semantic Input Adapter](../docs/semantic-input-adapter.md) adds a host-neutral model handoff and deterministic candidate import. No model integration or automatic execution; review mandatory.
