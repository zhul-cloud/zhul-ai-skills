# Phase 4-K01 · Enterprise Knowledge Foundation
2026-11-15 · Owner requested execution. Draft foundation, review pending. 基线 main 0331eafcb7c8e549636f290bc8f913fc5f2527a5。此前蓝图未明确 K01/K02 任务细目；本轮以最小文档工程定义 K01，不伪造历史约定。
## 范围与取舍
选择复用现有 knowledge / profiles / docs / references，而非迁移、重复拷贝或新建数据库；新增 [基础规范](../docs/enterprise-knowledge-standard.md)、[十域目录](catalog.md)、[条目模板](../templates/knowledge-asset-template.md) 与三项既有知识固定引用样本。保留已有资产原文；真实 SOP 和产品资料未提供，不创建虚假内容。当前不引入 RAG、向量库、自动加载、ERP 连接器、权限服务、外部资料搜集或新 Skill。Phase 2/3 验证及冻结保持；K01 不以知识文档代替效果证据。
## 验收与边界
| Gate | 判据 | 状态 |
|---|---|---|
| G1 | 10 个域有稳定 ID、状态、入口或缺口 | 交付候选，待审查 |
| G2 | 三项样本路径、固定 commit、Git blob 与基线一致 | 样本基线元数据已核对；新分支回读另记 |
| G3 | 模板覆盖用途、适用限制、来源、版本、维护、授权与引用 | 待内容评审 |
| G4 | 现有文档校验及适用 CI 成功；正式证据限定受测 revision | 待 CI |
| G5 | 无 Skill/冻结/权限/运行时修改；无原始企业业务数据 | 按 PR diff 核对 |
| G6 | 独立知识增益及真实宿主/业务试验 | not-run；不属于 K01 结构合格证明 |
## 后续候选（未启动）
K02 建议先盘点并评审销售及企业 SOP 权威源，明确负责人、用途、版本和授权，以最小缺口优先；K03 建议产品与技术知识源，随后按真实需要扩展采购。编号和优先级为本轮建议，不是已批准计划。需负责人确认合适的资产与授权；不把未提供企业政策自行写入 profiles。未来知识调用、检索与集成仅在业务验收证据支持后另行设计。
