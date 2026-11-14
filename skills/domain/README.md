# Domain Skills | 通用业务能力
仅销售方向两项已注册 Draft，其余为规划。
```mermaid
flowchart TD
 D["Domain Skills"] --> S["销售：初版"]
 D --> P["采购：规划"]
 D --> M["营销：规划"]
 D --> O["经营管理：规划"]
 S --> R["客户背调"]
 S --> Q["客户价值判断"]
 S -.-> N["沟通 / 谈判 / 跟进 / 复盘：候选"]
```
## 客户背调协作
```mermaid
flowchart TD
 A{"输入"} -->|公司信息或两者都有| R["客户背调：事实与证据"]
 A -->|仅询盘| Q["价值判断：身份待核实"]
 R --> G{"有询盘？"}
 G -->|有| Q
 G -->|无| O["背景报告与待核实项"]
 Q --> H["跟进建议及关键卡点"]
 O --> P["宿主渲染报告"]
 H --> P
```
| Skill | 职责 |
|---|---|
| [customer-research](customer-research/README.md) | 主体、行业、贸易记录、证据 |
| [customer-qualification](customer-qualification/README.md) | 采购背景、支付证据、意向、供应、跟进决策 |
Core 方法参考：调查研究采集事实、批判性思维核验、苏格拉底式提问识别缺口、矛盾分析识别卡点、第一性原理分析需求、科学决策选择行动。非自动调用或程序依赖。
[迁移记录](../../research/analyses/customer-research-001.md) · [工作流](../../docs/customer-research-workflow.md) · [拟议企业配置](../../profiles/enterprise/fouwell/customer-research-v0.1.json)。手工交接，PDF 尚未适配，无自动 CRM 写入及真实客户验证。

## 标准输出
[客户背调报告契约](../../outputs/customer-due-diligence/README.md) 定义完整字段、模板与校验；有参考 Markdown/PDF 渲染器，尚未接入自动技能执行或完成实际报告验收。
