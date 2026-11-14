# 第一批开源研究：2026-11-14
范围：公开核心文档抽样阅读，非全量源码审计、未执行上游代码；main 是浮动引用，commit 尚待固定。
## Anthropic skills/skill-creator
证据：https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
许可：https://github.com/anthropics/skills/blob/main/skills/skill-creator/LICENSE.txt （此组件 Apache-2.0，非全仓推断）
观察：迭代创建、任务评测、定性与定量反馈、触发优化。ZHUL 决策：独立设计评估记录与反馈流程，不移植评测执行器。
## Superpowers writing-skills
证据：https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md
许可：https://github.com/obra/superpowers/blob/main/LICENSE （MIT）
观察：将测试优先应用于技能文档，比较无技能和有技能行为，针对违规场景优化。ZHUL 决策：基线优先、独立对照、针对风险测试；不强制依赖特定子代理。
## Agent Skills
证据：https://agentskills.io/specification
观察：目录加 SKILL.md、YAML 元数据、可选资源。ZHUL 决策：采用兼容格式和按需读取，保留独立 registry；不复制规范原文。
## 评估
三者需求匹配高（定性判断）；其他维度尚无完整证据，不给虚假总分。安全未完成全量审计；不导入外部代码。许可仅文档级初查，发布前固定 revision 并复核。组合设计属于 ZHUL 提案，不代表上游实测。
