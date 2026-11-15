# ZHUL Knowledge Collaboration Architecture v1.0
烛龙知识协作架构 · 2026-11-15
状态：负责人认可协作方向；逻辑架构与文档规范，随 PR 评审。未实现自动同步、检索、生产连接器或知识运行绑定。
依据 [知识资产规范](knowledge-standard.md)、[企业知识基础规范](enterprise-knowledge-standard.md)、[目标蓝图](target-architecture.md) 与 [ADR-0014](adr/0014-knowledge-collaboration.md)。

## 1. Architecture · 架构关系

![Knowledge Collaboration Architecture · 知识协作架构](assets/architecture/knowledge-collaboration-architecture.svg)

<details>
<summary>Mermaid source · 逻辑图源码</summary>

```mermaid
flowchart TD
    subgraph Sources["Knowledge Sources · 知识来源"]
        P["Personal Wiki · 个人知识库"]
        E["Enterprise Library · 企业资料库"]
        X["External Sources · 外部权威资料"]
    end
    K["Knowledge Engineering · 知识工程<br/>发现 / 筛选 / 去重 / 蒸馏 / 评审"]
    subgraph Assets["ZHUL Knowledge System · 版本化知识资产"]
        W["Worldview · 共享认知"]
        M["Methodology · 通用方法论"]
        D["Domain Knowledge · 领域知识"]
        B["Enterprise Knowledge · 企业专属知识"]
    end
    S["ZHUL AI Skills · 智能能力"]
    A["Applications · 业务应用 / 人工协作"]
    F["ZHUL ERP / CRM / OA<br/>商品档案 / 业务事实 / 交易"]
    G["Approved Enterprise Policy<br/>已批准企业政策与授权"]
    P -.-> K
    E -.-> K
    X -.-> K
    K --> W & M & D & B
    W & M & D & B -.->|显式固定版本引用| S
    S --> A
    F -.->|未来授权数据契约| A
    G -.->|适用政策约束| A
    A -.->|授权且复核的经验反馈| K
```

</details>

逻辑图，非自动调用链；来源接入、知识引用、外部数据及反馈均需独立授权和证据。Methodology 是跨领域或领域内资产类型，不另建和现有 knowledge/<domain>、Core Skills 重复的运行层。Enterprise Knowledge 原件仍留授权企业环境，工程仓库仅收录明确获准且复核的非敏感衍生资产；企业配置/政策独立维护。业务运行不依赖 Meta 或个人 Wiki；通用能力在无 ERP、无个人 Wiki 时仍可工作。

## 2. Responsibility · 分工与权威
| 主体 | 拥有/负责 | 边界 |
|---|---|---|
| Personal Knowledge Base | 个人阅读、思考、经验和资料积累（首个候选为负责人本地 Wiki） | 本地源只读；个人知识默认不属于企业，保留个人隐私与原始所有权 |
| Enterprise / External Knowledge Sources | 企业 SOP、培训资料、经授权经验、外部专业资料 | 验证版本、权威性、许可与范围；不得把所有文件视为已批准政策 |
| Knowledge Engineering | 发现、筛选、去重、证据核验、蒸馏、评审、版本管理 | 先复用现有资产，再补缺口；保留来源与适用限制，拒绝未经核验或未授权内容 |
| ZHUL Knowledge System | Worldview、通用方法、领域知识、获准企业衍生知识 | 提供参考，非执行规则、实时业务数据库或权限系统；按 [目录](../knowledge/catalog.md) 维护 |
| ZHUL AI Skills | 将知识转化为可执行、可组合、可验证的专业能力 | SKILL.md 与注册、测试独立；引用真实加载、固定版本，禁止自动变更冻结资产 |
| ZHUL ERP / CRM / OA | 商品档案、客户及其他业务主数据、交易与权限事实（按实际系统权威划分） | 本阶段不导入商品档案、型号明细、规格参数；未来通过获批接口按需读取，具体接口与数据所有权待核实 |
个人 Wiki 与工程 Git 是独立资产源；GitHub 是烛龙工程资产的可信源，不是个人 Wiki 主库。禁止双向自动同步或将个人文件地址、原始资料、隐私、凭据和真实客户记录批量写入 Git。企业批准政策、法律/安全与业务权威事实优先；冲突时核实，不以知识替代权限。

## 3. Knowledge flow · 知识工程闭环
Discovery（盘点与缺口） → Selection（价值、可信度、复用性和适用范围） → Deduplication（现有知识比对，冲突标记） → Distillation（结构化提炼、可追溯来源、限制与例子） → Review（负责人及独立内容评审） → Registration（知识 ID、版本、状态、来源、维护角色、授权） → Adoption（候选 Skill/应用固定引用、独立对照验证、批准） → Evolution（获准实践反馈与回归）。
同一知识只保留权威源之一，其他位置链接复用；不同观点可作为有依据的候选保留，禁止默默调和冲突。没有新价值不新增条目。目标是知识密度、准确性、复用效果和维护成本，而非数量。知识入库和 Skill 研发分别决策：非可执行性知识不强制转 Skill；新增 Skill 遵循适用生命周期、注册及独立评估。人工审核与运行时权限不可互相替代。

## 4. Source-to-asset decision · 归类
| 内容 | 处理 |
|---|---|
| 跨领域认知 | 与 Worldview 比对，必要时形成候选增量 |
| 思维/方法论/分析模型 | 归入现有 Core/Domain 参考或知识分类，必要时提出 Skill 候选 |
| 销售、采购、营销、运营、经营管理方法及教学经验 | 按领域索引与五类知识资产分类 |
| 企业 SOP、业务说明、培训与经验 | 仅在来源、权威性、授权明确后进行企业专属登记或非敏感蒸馏；Fouwell 五份详细 Excel 是已确认销售 SOP 权威源，简图仅展示 |
| 商品档案、型号、具体规格、库存、价格 | 跳过此次 Wiki 迁移；未来独立 ERP 权威数据对接。非商品级通用技术方法可后续另行评估，不引入未经验证的参数或选型结论 |
| 私密、过时、重复、冲突或不可核实 | 排除或进入待核/冲突列表，不启用、不自动归档原文 |

## 5. Phase 4-K03 · local discovery plan
负责人指定个人本地 Wiki 为候选知识源，并明确本轮跳过商品资料。K03 从原“产品与技术知识源盘点”候选调整为 Knowledge Discovery & Distillation；不重排 Phase 2/3 未完成验证、K01/K02 或 Phase 5 ERP 门禁。执行计划见 [K03](../knowledge/phase4-k03-plan.md)。初版设计时未读取本地目录；后续 Codex 已提交初步统计与候选，覆盖台账和来源/语义审查仍未完整验证。见 [K03 审计补充](../knowledge/phase4-k03-review.md)。自动化同步、RAG、知识检索服务、ERP 接口设计、批量导入均非本次决策。

## 6. 知识价值链扩展（Proposed）
[Knowledge Value Chain](knowledge-value-chain.md) 将多格式知识输入与可选原创内容创作、知识产品及分享/变现方向纳入目标蓝图，保留个人、企业内部与获准公开的独立权限边界。沿用现有知识工程、Skill Factory 与输入输出契约；不新增已实现运行层。商品档案仍归 ERP。K03 初步本地审计已提交，整体验收未通过，K04–K06 为候选，详见 [ADR-0015](adr/0015-knowledge-value-chain.md)。

## 在线来源扩展
[Online Knowledge Engineering](online-knowledge-engineering.md) · Skill 按能力、Adapter 按来源、Application 按业务目标编排。先用受控 URL 契约与通用网页读取候选验证，其他格式与平台能力按证据扩展，不自动同步个人 Wiki 或接通 ERP。
