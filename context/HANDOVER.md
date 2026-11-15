# ZHUL 研发上下文交接 | 2026-11-15

状态：部分历史上下文恢复；本文件为迁移快照，不替代正式规范或 ADR。完整原始长会话尚不可检索，未恢复的历史决策为未知。

## 权威入口
- [协作规则](../AGENTS.md)
- [愿景与边界](../docs/project-vision.md)
- [架构](../docs/architecture.md)
- [工程原则](../docs/engineering-principles.md)
- [研发路线及待办](../docs/roadmap.md)
- [ADR](../docs/adr/README.md)
- [技能注册表](../registry/skills.json)

## 当前断点
Phase 2 — Business Validation，迁移时读取分支 `feat/business-validation-v0.2`。依据路线图，11 项销售 Domain 原子技能草稿齐备；销售教练 v0.1.0 Draft，SCO-001 18 案待独立验收。销售助手手工 MVP 冻结，不默认全量加载或改变基线。HCQC、Worldview、销售知识库为现有资产；遵守版本化引用，未经验证不自动绑定运行时。

历史会话检索恢复的探索性训练：虚构客户询价五台工控产品，已报价、未授权降价；客户表示价格过高，业务员询问目标价并表示在不亏损前提下争取；模拟客户称对方报价低约10%、全新原装，询问能否匹配。继续扮演客户，直至操作者要求复盘。该探索不计为独立 SCO-001 通过证据。

## 下一研发任务（依据已有 roadmap）
1. 盘点冻结与候选资产，执行静态检查。
2. 预登记应用级路由与对照验收，保持冻结 MVP。
3. 根据独立行为证据决定最小集成；不新增非必要基础设施。
4. BB-001、BP-001 仍待真实独立测试；客户背调评分政策未批准。正式发布需独立授权。

## 新会话接管
先读本文件及权威入口，再核对当前分支、PR、Commit、CI 和实际验收记录；若发生冲突以可验证的最新工程资产及明确负责人决策为准。继续最近未完成任务，区分设计、开发、静态验证、真实宿主行为和发布。每次交接更新本文件或引用新的正式记录，不复制真实客户资料，不覆盖冻结版本，不把未知写成既定决策。

## 本次迁移限制
原始会话全文未恢复；PR 当前状态、全部历史决定及本地安装状态未完整核实。此次仅文档同步，不执行代码、CI、独立行为测试或发布。此交接目录为迁移所选最小实现，不是历史架构决策。

## 2026-11-15 Phase 3 接管更新
负责人启动 Sales Assistant Integration。以 [集成与验证计划](../applications/sales-assistant/integration-plan.md) 为最新任务入口；P3-01 六项冻结 blob 一致、11项 Draft 已核对；P3-02 路由设计初稿；P3-03 对照矩阵待冻结及实测。此前 RP-001 已沉淀在销售知识库，不需重复。下一步 P3-01 本地静态验收及 P3-03 预登记。冻结资产不变，未发布。

## P3-01 更新
[销售能力审计](../applications/sales-assistant/capability-audit.md) 已提交；远程审查完成，完整静态门禁仍开放。下一步 P3-02 定义轻量 Sales Context 及冲突路由矩阵，随后 P3-03 冻结评测。冻结资产未改。

## P3-02 更新
[编排规范](../applications/sales-assistant/orchestration-spec.md)、[路由冲突矩阵](../applications/sales-assistant/routing-cases.md)、[ADR 0013](../docs/adr/0013-sales-assistant-orchestration.md) 已提交设计稿，22 个候选冲突场景未实测。下一步 P3-03 固定实验矩阵、案例与判据及版本引用；本地静态检查仍待执行。保持原冻结 MVP、Skill 及注册表不变。

## P3-03 更新
[SAI-001 评估工程](../evals/sales-integration-001/README.md) 已预登记，53 案例、134 组合、402 正式会话；尚无行为结果。下一步运行 P3-01 完整静态检查及 SAI-001 探索/独立基线试验，记录宿主/模型/设置与盲评证据；未获证据不得推进 P3-04 正式集成。冻结 MVP 不变。

## P3-03-T1 更新
离线 SAI-001 runner 和 fixture tests 已提交；使用 [执行指南](../evals/sales-integration-001/README.md)。下一步可信 checkout 运行静态检查、单元测试、verify 和探索任务包；未执行实际宿主会话，P3-04 继续阻断。冻结基线不变。

## P3-03-T2 更新
Draft PR #3 已建立；CI #982 / #986 均通过，最新受测代码 f0b57dd4 的 177 项单元测试及静态校验通过；修复报告关键项/无增益门禁。详见 [工程验证记录](../evals/sales-integration-001/engineering-validation.md)。探索 0/134，正式 0/402；下一步确定真实宿主和设置并生成操作者任务包，独立会话、双人盲评。不得把 CI 通过当作行为验收；P3-04 仍阻断，PR 未合并。
