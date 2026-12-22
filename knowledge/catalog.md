# ZHUL Knowledge Catalog · 企业知识资产目录 v0.1.0
2026-11-15 · K01 初始目录，非完整企业业务资产清单、自动检索或已批准政策。现有状态基于 main 0331eafcb7c8e549636f290bc8f913fc5f2527a5 的可见索引；其他企业环境未盘点。术语见 [企业知识基础规范](../docs/enterprise-knowledge-standard.md)。
## 领域目录
| ID | 知识域 | 建设状态 | 权威入口 / 下一缺口 |
|---|---|---|---|
| KD-WORLDVIEW | Worldview 共享认知 | available-draft | [六模块及原则](worldview/README.md)；WV-001 独立评估 |
| KD-SALES | Sales 销售 | available-draft | [销售知识库](sales/README.md)；SOP、行动指南与经验证培训案例 |
| KD-PRODUCT | Product & Technical 产品技术 | planned (entry only) | [入口](product/README.md)；通用分类、选型和证据方法待建；商品主数据归 ERP |
| KD-PROCUREMENT | Procurement & Supply Chain 采购供应链 | planned (entry only) | [入口](procurement/README.md)；寻源、比价、供应商评价、谈判与履约异常正文待建 |
| KD-MARKETING | Marketing & Growth 营销增长 | planned (entry only) | [入口](marketing/README.md)；已登记独立站 SEO/GEO 就绪检查、静态输出约定两条 Draft 索引，以及一份 Draft 正文《独立站 UI/UX 设计标准》；渠道、内容、商机增量与指标待建 |
| KD-FULFILLMENT | Fulfillment & Service 履约售后 | planned | 质检、交付、物流、售后与服务复盘 |
| KD-FINANCE | Finance & Operations 财务经营 | planned | 指标定义、利润成本、现金风险；真实数据在业务系统 |
| KD-MANAGEMENT | Organization & Management 组织管理 | planned | 职责、培训、协作、管理流程 |
| KD-ENTERPRISE | Enterprise SOP & Profile 企业专属 | partial / proposed | [配置索引](../profiles/README.md)、[Fouwell 配置提案](../profiles/enterprise/fouwell/README.md)；五套详细 Excel SOP 权威源已确认，其他政策审批和来源仍待核实 |
| KD-EXPERIENCE | Practice & Experience 实践经验 | available-draft (partial) | [销售合成案例](sales/cases/README.md)、[主动询盘旅程](sales/methodology/proactive-inquiry-journey.md)；授权复盘和失败案例 |
所有待建域均是目录规划，不宣称存在独立知识资产或已确定负责人。partial 表示部分有入口；按资产状态分别确认。优先依据 K03 真实来源、价值与授权；商品资料排除，后续 ERP 对接。实际顺序由业务价值、权威来源和负责人批准决定。

## 首批固定引用样本（3 项）
以下从既有文件索引，不修改原文；共同基线 commit：0331eafcb7c8e549636f290bc8f913fc5f2527a5。所有样本效果证据 not-run；尚无新消费者绑定，实际加载 not-run，维护负责人 unknown；不构成企业政策授权。
| ID | 类型 / 版本 | 入口与用途 | Git blob |
|---|---|---|---|
| K-WORLDVIEW-001 | worldview / v1.0.0 | [共同决策原则](worldview/decision-principles.md)；复杂决策视角，非强制步骤；设计知识 | 7e868d51f66da8b42e33e8d30948e68ef4482778 |
| K-SALES-001 | philosophy / v1.1 | [销售核心思想](sales/philosophy/sales-philosophy.md)；关系与价值导向，不代表证实转化规律；负责人认可的设计讨论 | 91d4efc1ac5109621cf5df321bb040fafba24a21 |
| K-SALES-002 | methodology / v0.1.0 | [主动询盘成交旅程](sales/methodology/proactive-inquiry-journey.md)；负责人实践蒸馏，实际折扣和节奏未授权，不是政策 | 853753e7c6ca51cf8de256457fa523aed4bea189 |
引用记录需进一步明确候选、实际加载、授权、适用限制与独立证据；见 [模板](../templates/knowledge-asset-template.md)。历史文档本身仍为权威源；逐项内容审查尚待独立评审，不标记 verified。

## K02 新资产（Draft）
| ID | 类型 / 版本 | 入口与状态 |
|---|---|---|
| K-SALES-003 | framework / v0.1.0 | [全旅程知识地图](sales/lifecycle-map.md)，available-draft / unreviewed / not-run；来源固定于条目，无企业授权含义 |
| K-ENTERPRISE-001 | source-inventory / snapshot | [企业知识源盘点](sales/enterprise-source-inventory.md)，available-draft / unreviewed / not-run；批准与负责人 unknown，只记录资产类别 |
各条目的实际引用对象与加载情况尚未建立；候选采用者须固定本次条目实际版本和摘要。非企业现行制度。

## Fouwell 权威源（负责人确认）
K-ENTERPRISE-002 · [Fouwell 销售 SOP 权威记录 v1.0](../profiles/enterprise/fouwell/sales-sop-authority.md)：五份详细 Excel 为唯一销售 SOP 权威源，简图仅供展示，非敏感阶段索引 available-draft，内容差异待核实，独立效果 not-run。此源确认不批准其他企业政策或实际加载；原件保留授权环境。

## K03 话术候选

K-SALES-PHRASE-001 · [销售沟通合成示例 001](sales/playbooks/phrase-examples-001.md) · v0.1.1 · available-draft / reviewed / not-run；reviewed 仅指五例有条件静态审阅（非完全盲评）。PH-02 附件缺失与核实状态分开，定点修订已独立复核；范围见 [K03-R05](phase4-k03-review.md#r05--话术索引与-hcqcpartial)，不等于来源权利（unknown）或模型效果验收。五类原创合成示例来自场景级研究，不复制课程原文、不修改冻结资产。

## K03 治理与候选审阅
本目录为唯一知识域与资产入口；[来源索引](source-registry.md) 补充来源导航，[统一模板](../templates/knowledge-asset-template.md) 用于新资产。建设 / 内容评审 / 独立效果 / 授权四轴遵循基础规范。K03 [补充审计](phase4-k03-review.md) 的原开发者部分为非独立评审；本轮R05五例第二主体有条件静态审阅不扩展到全部K03。个人 Wiki 台账、来源许可、企业候选核准仍待核，未整体验收。

## K04.3 知识工程能力复用索引
[在线工程架构](../docs/online-knowledge-engineering.md) / [K04.3 研发依据](../research/analyses/knowledge-engineering-001.md)：六项通用执行候选引用既有知识规范、企业基础规范、模板和来源契约；不复制规则或新增重复知识域。独立效果 not-run，实际加载 not-run，未批准真实来源或运行绑定。

K05/K06 [内容价值链工作流](../workflows/knowledge_value_chain/content-products-feedback.md)：使用固定候选及单独用途声明，不新增知识域/原文；人工内容创作、产品和反馈候选的知识引用可追溯，不自动修改权威资产。
