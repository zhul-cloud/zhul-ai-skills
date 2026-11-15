# ZHUL Knowledge Domain Map v0.1

状态：Draft · Phase 4-K01 文档基础工程 · 2026-11-15

## Purpose

记录知识域、权威边界和建设顺序。此地图是导航和缺口登记，不是自动加载配置、权限授予或运行时路由。

## Domain map

| Domain | Path | Current state | First useful outcome | Authority boundary |
|---|---|---|---|---|
| Shared Worldview | `knowledge/worldview/` | v1.0.0 文档，WV-001 未验证 | 跨域判断参考 | 不替代政策、事实或 Skill |
| Sales | `knowledge/sales/` | v0.1.0 文档与合成案例 | 销售方法、行动和培训索引 | 不替代客户事实、价格授权或冻结指令 |
| Product & Technical | `knowledge/product/` | K01 建域 | 产品分类、规格、选型和证据索引 | 型号事实必须回到授权产品资料 |
| Procurement & Supply Chain | `knowledge/procurement/` | K01 建域 | 寻源、供应商评价、质量、交付和异常处理方法 | 采购价格、库存和订单事实归业务系统 |
| Marketing & Growth | 规划 | 未开始 | 渠道、内容和增长方法 | 不自动发布或承诺效果 |
| Fulfillment & Service | 规划 | 未开始 | 履约、质检、物流和售后方法 | 订单与服务事实归业务系统 |
| Finance & Operations | 规划 | 未开始 | 指标口径、成本和经营复盘方法 | 财务数据不进入仓库 |
| Organization & Management | 规划 | 未开始 | 职责、培训和决策机制 | 不替代人事政策或授权 |
| Enterprise Profile & SOP | `profiles/enterprise/` | Fouwell 提案，未批准生产配置 | 企业身份、政策、SOP 和有效期索引 | 必须有负责人、审批和适用范围 |
| Enterprise Practice & Experience | 规划 | 合成/授权案例分散维护 | 复盘与可重用教学案例 | 原始业务记录留在授权环境 |

## Build order

先补齐 Product & Technical 与 Procurement & Supply Chain 的目录、来源登记和最小条目，再按具体业务痛点扩展。新增域必须先有缺口、负责人和来源，再决定是否需要 Skill 或评估。

## Status vocabulary

`draft` 表示可供研发阅读；`reviewed` 表示完成文档和来源审查；`validated` 需要独立知识增益证据；`approved` 需要负责人批准；`retired` 保留历史记录但不再推荐引用。状态不得由文件存在自动推断。

## References

- [Knowledge Asset Standard](../docs/knowledge-standard.md)
- [Target Architecture](../docs/target-architecture.md)
- [Sales Knowledge Base](sales/README.md)
- [Enterprise Profiles](../profiles/enterprise/README.md)
