# ZHUL Skill Development Lifecycle v2.0

日常研发和试用的验收要求按[全局验收开关](rd-collaboration-standard.md#acceptance-switch)执行。跳过的项目不产生通过证据。

## 研发策略
九项强制原则以[工程原则](engineering-principles.md)为准；研发要求以[技能规范](skill-specification.md)为准；实施策略及 Adopt/Adapt/Distill/Build 选择以[开放能力复用策略](open-capability-strategy.md)为准。三者分别约束工程质量、研发要求与复用实施，不以蒸馏替代全部合法复用路径。
| 阶段 | 交付物 | Gate |
|---|---|---|
| Discovery | 需求、能力边界、成功指标 | 证明有复用需求 |
| Research | 内部索引与上游候选 | 记录检索和未找到项 |
| Analysis | 源码/文档证据、机制、限制 | 区分观察与推断 |
| Evaluation | 评分、许可、安全、采用决策 | 许可安全阻断项已处理 |
| Distillation | 能力映射、独立设计 | 来源可追溯 |
| Engineering | 基线用例、SKILL.md、注册项 | 结构校验 |
| Validation | 无技能/有技能对照、触发、边界、压力测试 | 实测达标 |
| Release | PR、评审、CI、版本、包 | 负责人批准 |
| Evolution | 反馈、回归、上游变更记录 | 重新验证 |
## 验证
在编写指导之前定义评估指标并采集基线；同模型、同输入、同工具权限、独立上下文对照；重复试验并记录版本、结果与成本。未执行不得写成通过。对简单技能可缩小样本量但要披露。无能力增益则修改或放弃。草稿可以进入 PR，不得标记 verified 或发布为正式技能。

## 最小闭环
Creator → Tester → Reviewer → 负责人审批。失败返回 Creator；重测针对新版本。详见 [评估协议](evaluation-protocol.md)。角色分离不意味着已经配置独立执行器。

## Research Engine
Researcher → Analyzer → Evaluator → Distiller 按 [研究协议](research-protocol.md) 交接候选、证据、决策与能力设计。内部已有技能满足需求时允许直接复用，记录理由；缺证返回前一阶段，不得绕过合规门槛。

## Release & Evolution Engine
Publisher 与 Evolver 遵循 [发布与进化协议](release-protocol.md)。发布须固定版本、验证证据和负责人审批；收集反馈与上游变更后，经 Creator、Tester、Reviewer 回归验证再进入下一次发布。定时跟踪需独立配置调度器。

## 知识沉淀门禁
Distillation 与 Engineering 执行 [知识资产规范](knowledge-standard.md)：新增或引用已有领域知识，记录知识增量/复用理由、来源和限制；更新知识地图。Evolution 将授权反馈提炼为知识及回归，不把案例当作未经验证的成功证据。
