# ZHUL Target Architecture & Delivery Blueprint v0.1
2026-11-15 · Proposed / 未来蓝图，待负责人评审与逐期授权。依据 [愿景](project-vision.md)、[当前架构](architecture.md)、[ADR-0010](adr/0010-project-positioning.md)、[ADR-0011](adr/0011-knowledge-assets.md)、[ADR-0012](adr/0012-worldview-reference.md)。本文件扩展长期规划视图，不是当前实现清单、发布承诺或建设授权；业务验证期间原冻结范围不变。

## Target Architecture
![目标架构](assets/architecture/target-architecture.svg)

保留 Intelligence Runtime、Skill Engineering 与共享基础设施；在逻辑视图中明确 Enterprise Knowledge、Enterprise Integration 与企业应用扩展。研发供给、业务反馈须经证据、版本、授权和人工评审门禁。现有能力不代表 verified；规划组件默认不可调用。外部系统独立、可选，无外部系统时通用 Skill 与人工应用路径仍可使用。

## Enterprise Knowledge System · 知识体系
不把知识文档、企业政策、实时业务数据混为一谈。公共方法由 knowledge 与相应 docs/references 维护；企业政策由 profiles 提案及授权企业环境维护；真实业务事实由 ERP、CRM、OA 等权威系统维护。当前状态按 [十域目录](../knowledge/catalog.md) 核对；域索引、入口正文与独立验收分别记录，不推断企业其他系统没有这些资产。

| 知识域 | 当前仓库状态 | 规划内容 |
|---|---|---|
| Shared Worldview | 六模块文档已沉淀，版本化引用，WV-001 未实测 | 跨领域验证，按需固定版本引用 |
| Sales | 初始五类知识资产、11 项销售 Domain Draft，均非正式验收 | 完善销售 SOP、行动指南和经核验的培训案例索引 |
| Procurement & Supply Chain | [域入口](../knowledge/procurement/README.md) 已建，entry only，正文待建 | 采购寻源、供应商评价、价格谈判、质量、交付、异常处置 |
| Marketing & Growth | 十域目录已有规划索引，正文待建 | 渠道运营、SEO、内容、投放、商机增长方法 |
| Product & Technical | [域入口](../knowledge/product/README.md) 已建，entry only，商品资料仍归 ERP | 产品分类、型号与规格、选型、兼容性、技术文档、质量鉴别；技术结论须可溯源 |
| Fulfillment & Service | 十域目录已有规划索引，正文待建 | 订单履约、质检、物流、售后与服务复盘 |
| Finance & Operations | 十域目录已有规划索引，正文待建 | 指标口径、经营分析、成本/利润、现金与风险、复盘方法；实际财务数据由业务系统保管 |
| Organization & Management | 十域目录已有规划索引，正文待建 | 职责、培训、组织协作、管理流程、决策机制 |
| Enterprise Profile & SOP | Fouwell 拟议配置；无批准生产配置或自动加载器 | 企业身份、产品服务、制度、权限、SOP、商务条款与有效期；文档权威源与审批独立 |
| Enterprise Practice & Experience | 合成案例、授权实践蒸馏；非企业业务数据库 | 经授权复盘、成功/失败经验、可重用教学案例；真实原始记录留授权环境 |

每域采用 Philosophy / Methodology / Framework / Playbook / Case Library 分类（按需要，不机械凑数量）。最小目标是能找到、知道适用范围、引用来源与版本、知道限制；按业务痛点逐域建设。每条记录包含权威源、负责人、版本/状态、适用范围、审批（政策）、时间与更新回溯。第一步仅文档索引、显式读取与人工核实；自动知识检索/向量索引、权限感知检索和增量同步均为按证据评估的后续选项，禁止默认将私有企业材料上传到公共或通用知识库。不能以知识文档替代企业授权或实时库存/价格证据。

## Enterprise Integration · 企业系统集成
已核对独立 [zhul-erp](https://github.com/zhul-cloud/zhul-erp) main README（blob 3db7d641945141e457e3b438f22282ea5a30377d）：描述 adaptor/application/domain/infrastructure/client/starter/generator 等模块与 Java/Maven 接入。未审计 ERP 完整代码、数据模型、可用 API、部署、权限或业务能力；本项目不改 ERP 仓库，也不声称已接通。另有同组织仓库不在本次指定范围。

| 边界 | ZHUL AI Skills | ZHUL ERP / CRM / OA |
|---|---|---|
| 所有权 | 通用能力、编排、知识、输入输出契约、评估 | 业务主数据、业务规则、交易记录、用户和业务权限 |
| 读取 | 通过授权适配、最小字段快照，保留来源/时间/状态 | 提供已授权事实、权限与数据版本 |
| 写入 | 生成结构化建议/预览，不能仅凭模型输出执行 | 宿主和业务系统再次校验、人工确认后由有权接口执行 |
| 审计 | 记录版本、任务引用、证据与建议，不把原始客户记录入 Git | 审批、执行回执、业务审计、撤销规则 |

计划先从契约层隔离（选定业务场景后定义字段、身份范围、授权、错误处理、版本兼容），再以合成 fixture 验证只读路径，之后只有 ERP 确认实际接口及企业批准后才接入真实只读数据；有证据需要写入时再单独设计审批、幂等、并发/冲突、审计及补偿，并另行 ADR、安全与接口评审。不指定 REST/MCP/事件等最终技术；按需求和现有接口能力择优。禁止直接共享数据库、默认授权、自动报价承诺/下单/付款/外发。凭据不入 Git，企业隔离与权限由真实宿主/业务系统实施，不靠提示词强制。业务失败、超时或证据不足则退回人工输入路径。

首批候选场景（尚非可用 API）：客户背景与商机信息只读辅助、SKU/供货核实、报价草稿（价格来源/有效期明确）、经营复盘（指标口径一致）；随后按需求评估采购建议、履约、售后。CRM 客户资料、ERP 商品订单财务、OA 审批归各自权威源，具体实际所有权待企业确认，禁止在 AI Skills 仓库复制主数据。

## Phased Delivery · 分期实现
沿用 Phase 1–3，不重置既有任务。Phase 4 文档及离线工程草稿已获授权并合并；Phase 5–6 仍为建议阶段，不是已排期或批准的实现任务。
| Phase | 范围与结果 | 进入下一阶段的门禁 |
|---|---|---|
| 1 Foundation（已有参考实现） | Skills/Registry/Factory、评估工具、契约与平台适配 | 工程检查与适用离线测试，仍非行为验证 |
| 2 Business Validation（未完成） | BB-001、BP-001、客户背调及 NS-001 宿主试点 | 独立行为/宿主证据，政策审批、安全与负责人评审 |
| 3 Sales Assistant Integration（当前） | SAI-001、HCQC、最小集成、PX 体验与受控试点 | Codex 可行性确认；探索/正式评价及盲评、冻结/版本/授权、实际宿主与商业试点分开 |
| 4 Enterprise Knowledge（离线 Draft 已合并） | 十域目录、六项知识工程技能、K04–K06 手工/离线价值链已建；真实来源及效果验收开放 | 指定知识负责人、来源授权、版本更新机制、独立验证知识增益；无必要不建 RAG |
| 5 Enterprise Integration（规划） | 选一个高价值场景；只读契约、合成测试、获批 sandbox 接入 zhul-erp；再评估 CRM/OA | ERP 实际接口/权限确认、数据所有权、隐私、安全、失败降级、审计证据；写入另行批准 |
| 6 Enterprise Intelligence（规划） | 采购、营销、运营、经营分析等应用；按业务价值推进跨部门协作 | 可复用性、独立对照、业务收益、风险、维护成本与版本发布门禁 |

Phase 4 的文档盘点与已合并离线 Draft 不替代 Phase 2/3 证据；自动加载、数据库、连接器和生产接口暂冻结，确有验收阻断再提出可验证最小实现。优先排序依据业务价值、可获得权威数据、风险及实施/维护代价。既有 NS-001 0/8、SAI-001 合规探索 0/134、正式 0/402 均未更新为通过。无工期承诺，无实际连接、付费调用或发布授权。

## Governance
共享的六类支撑：Knowledge System、Input/Output、Registry（skill/application/composition/upstream）、Distribution（host adapter、pack/verify、受控本地部署）、Engineering Governance（标准/模板/ADR/CI）、Security & Permission（隐私/最小权限/审批）。安全为贯穿约束，不声称独立权限平台已建成。九大原则贯穿设计与交付。未来技术选择、持久化、接口、权限及运行模式实质变更须另行 ADR。详见 [工程原则](engineering-principles.md)。

## K01 启动记录
负责人已授权 [Phase 4-K01](../knowledge/phase4-k01.md) 的文档型基础工作；现有 [十域目录](../knowledge/catalog.md) 与 [基础规范](enterprise-knowledge-standard.md) 为长期知识蓝图的初始可维护入口。Phase 4–6 其余范围仍按证据与授权推进，非全部批准建设。

## 知识协作架构与 K03 调整（负责人认可）
[Knowledge Collaboration Architecture](knowledge-collaboration-architecture.md) 补充个人/企业/外部知识源 → 知识工程 → 版本化资产 → Skill → 应用及授权反馈的逻辑闭环；ERP 独立承担商品档案与业务数据。K03 改为 [知识发现与蒸馏](../knowledge/phase4-k03-plan.md)，本轮跳过商品资料；不预建产品档案库，不声称实际 ERP 接通。通用技术方法按需要另行评估。原 Phase 2/3 与 Phase 5 门禁不变。

## 知识价值链扩展（Proposed）
[Knowledge Value Chain](knowledge-value-chain.md) 在既有知识协作上明确多格式来源适配，以及独立复用知识的两条价值路径：企业智能能力与可选原创知识产品（公众号、小红书、抖音等候选渠道）。后者是规划应用，不是企业智能 OS 的强制依赖；个人资料、企业政策、公开内容和 ERP 商品档案权威边界不变。K04–K06 候选分期以人工审查和独立验证为门禁，不默认采集、发布或变现。

K03 接管状态：[R01–R08 补充审计](../knowledge/phase4-k03-review.md)；初步统计和 Draft 候选已提交，完整覆盖与独立验收未完成。K04 多格式知识采集、K05 内容工厂、K06 知识产品及反馈的离线 Draft 已随 [PR #16](https://github.com/zhul-cloud/zhul-ai-skills/pull/16) 合并 `f096943`，见 [集成矩阵](phase4-integration-acceptance.md)。真实来源、安全、模型、宿主、发布与商业验收仍开放，不将工程实现视为真实效果。

## 在线知识工程扩展（负责人认可）
[Online Knowledge Engineering](online-knowledge-engineering.md) 明确来源适配、统一输入、六项知识工程候选职责与应用编排；保持 ERP 商品档案与事实权威、个人/企业/公开知识权限及现有冻结。只读通用网页候选不是生产服务或平台接入，真实 R01–R08 与发布门禁不变。
