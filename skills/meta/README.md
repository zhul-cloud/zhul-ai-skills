# Meta Skills | 技能研发工厂
9 个 Draft，横向研发层，不是业务运行依赖。
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 D["Discovery"] --> R["Research"] --> A["Analysis"] --> E["Evaluation"] --> S["Distillation"] --> N["Engineering"] --> V["Validation"] --> P["Release"] --> L["Evolution"]
 L -.-> D
```
| Skill | 职责 |
|---|---|
| [repo-researcher](repo-researcher/README.md) | 候选研究 |
| [repo-analyzer](repo-analyzer/README.md) | 仓库分析 |
| [repo-evaluator](repo-evaluator/README.md) | 候选评估 |
| [skill-distiller](skill-distiller/README.md) | 方法蒸馏 |
| [skill-creator](skill-creator/README.md) | 工程化 |
| [skill-tester](skill-tester/README.md) | 测试 |
| [skill-reviewer](skill-reviewer/README.md) | 依据现行规范分范围审查工程与发布资格 |
| [skill-publisher](skill-publisher/README.md) | 发布准备 |
| [skill-evolver](skill-evolver/README.md) | 反馈与进化 |
[生命周期](../../docs/skill-lifecycle.md) · [研究协议](../../docs/research-protocol.md) · [评估协议](../../docs/evaluation-protocol.md) · [发布协议](../../docs/release-protocol.md)。非自动多 Agent 执行流程；CI 不代表正式验收。

[SR-001 审查修订候选](../../evals/skill-review-repair-001/README.md)：隔离 Draft 对照；既有注册版本、知识资产、冻结和运行规则不变，行为验收未执行。
