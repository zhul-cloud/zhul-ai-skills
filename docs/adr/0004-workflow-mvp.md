# ADR-0004 | Manual-handoff Workflow MVP
- 状态：Accepted（负责人同意实施，开发分支待 PR）
- 日期：2026-11-14
## Context
输入与输出已独立验证，真实模型/宿主执行未接入。
## Decision
采用单场景本地状态机，以明确人工复核、固定版本交接包、原始报告校验、渲染和复核记录形成最小闭环，不扩大 Core planner。
## Alternatives
全自动 Agent 执行需要权限、模型、工具和独立验收；仅文档串联无法验证状态。选择有限状态机。
## Consequences
保留人工工作和本地信任边界；无多租户、并发或外部执行证明。拟议企业评分不能自动批准。
## Validation
虚构夹具和实际本地文件生成；真实业务效果、语义及 PDF 视觉验收独立完成。
