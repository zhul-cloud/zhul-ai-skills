# 异议冰山模型 v1.0
来源：[objection-handling v0.1.0 Draft](../../../skills/domain/objection-handling/SKILL.md) 与 [异议场景库](../../../skills/domain/objection-handling/references/objection-playbook.md)。图为设计示意，不代表客户一定隐藏顾虑。
```mermaid
flowchart TD
 A["水面上：客户说价格贵"]
 subgraph BELOW["水面下：可能原因，均待验证"]
 B["预算/目标价"]
 C["竞品可比条件"]
 D["质量/真伪/信任"]
 E["交付/项目变化"]
 F["内部审批"]
 end
 A -.-> B
 A -.-> C
 A -.-> D
 A -.-> E
 A -.-> F
 B --> G["以事实和关键问题验证"]
 C --> G
 D --> G
 E --> G
 F --> G
 G --> H["证据支持的方案 / 核实 / 暂停"]
```
客户明示价格异议，也可能确实只是价格；不可推断人格或隐性意图。先回应已知问题，再核实最能改变决策的条件；无授权不降价、不授信、不保证兼容。只有真实反馈或解决证据才更新异议状态，不自动宣布成交。
