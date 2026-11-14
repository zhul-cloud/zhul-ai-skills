# Customer Due Diligence Report v1.0.0 (draft)
兼容旧版烛龙客户背调的中文可读报告；保留置顶合并摘要及五模块。数据与展示分离，不改动原子技能，不自动执行搜索或调用。
```mermaid
flowchart TD
 A[客户背调事实] --> C[结构化报告]
 B[客户价值判断] --> C
 P[批准的企业配置] --> C
 C --> V[结构和语义校验]
 V --> M[Markdown]
 V -.-> D[PDF 宿主适配：未实现]
 V -.-> J[CRM 映射：未来]
```
[输出规范](output-spec.md) · [字段目录](field-catalog.json) · [JSON Schema](output-schema.json) · [Markdown 模板](templates/report.md) · [完整虚构示例](examples/full.json) · [验证说明](tests/README.md)。现有 PDF 要求保留，未生成/未复核时不宣称完整交付。评分政策仍拟议。真实模型、真实客户和 PDF 尚未验证。
