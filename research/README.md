# Research Hub
存放证据、评估和蒸馏记录，不作为运行时技能直接加载。来源索引见 registry/upstream.json。初步研究与正式验证分离；引用固定版本后才进入正式发布。第一批针对技能生产能力而非批量收集技能。

## 研究证据流
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A[需求与候选] --> B[来源研究与分析]
 B --> C[采用决策]
 C --> D[方法蒸馏]
 D --> E[技能实现]
 E --> F[验证与评审]
 F -.-> B
```
[Analyses](analyses/README.md) · [Distillations](distillations/README.md) · [Evaluations](evaluations/README.md) · [来源注册表](../registry/upstream.json)。研究记录应明确证据范围、未核实项与许可；走查不等于独立验证。
