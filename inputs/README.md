# Inputs | 输入标准化中心
将不同渠道的业务资料转换为各场景自己的契约；不强迫用户填写固定表单。

```mermaid
flowchart TD
 A["文本 / 图片 / 文档 / CRM"] -.-> B["宿主提取：部分待实现"]
 B --> C["场景结构化候选输入"]
 C --> N["确定性清洗与校验"]
 N --> R["场景路由计划"]
 R -.-> S["Skill 宿主执行"]
 S -.-> O["输出契约与渲染"]
```
[输入标准](../docs/input-contract-standard.md) · [客户背调](customer-due-diligence/README.md) · [输出中心](../outputs/README.md)。当前只实现单客户结构化 JSON 清洗与路由计划；OCR、自由文本提取器、Excel 批量导入、CRM/API 连接、自动技能执行未实现。
