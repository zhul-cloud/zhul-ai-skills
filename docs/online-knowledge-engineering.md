# ZHUL Online Knowledge Engineering Architecture v1.0
2026-11-15 · 负责人认可在线知识工程方向；工程候选随 PR 评审，非上线、平台接入或外部发布批准。延续 [Knowledge Collaboration](knowledge-collaboration-architecture.md)、[Knowledge Value Chain](knowledge-value-chain.md) 和 [ADR-0016](adr/0016-online-knowledge-engineering.md)。

**Skill 按能力划分，Adapter 按来源适配，Application 按业务目标编排。**

![Online Knowledge Engineering · 在线知识工程架构](assets/architecture/online-knowledge-engineering.svg)

<details>
<summary>Mermaid source · 逻辑图</summary>

```mermaid
flowchart TD
  S["知识来源 · 公众号 / 小红书 / 抖音 / Web / Wiki / 文档 / 媒体"]
  A["Source Adapters · Web / Platform / Document / Multimedia"]
  I["Unified Knowledge Input · 内容 / 来源 / 版本 / 权限 / 覆盖"]
  C["Knowledge Collector · 采集决策"]
  E["Knowledge Evaluator · 价值评估"]
  N["Knowledge Analyzer · 关联 / 去重 / 冲突"]
  D["Knowledge Distiller · 蒸馏"]
  R["Knowledge Reviewer · 内容 / 权限 / 证据评审"]
  P["Knowledge Publisher · 获准登记与版本化"]
  K["ZHUL Knowledge System · 分权知识资产"]
  X["Skill Factory / Enterprise Applications"]
  Y["Content Factory / Knowledge Products"]
  S -.-> A --> I
  I --> C --> E --> N --> D --> R --> P
  P -.-> K
  K -.-> X
  K -.-> Y
  X -.->|获准反馈| E
  Y -.->|获准反馈| E
```

</details>

逻辑职责图非运行时强制顺序。按任务最少选择所需能力；Collector 可以在调用 Adapter 前判断许可与适配策略；Publisher 只指内部知识资产登记，不是社媒发布或自动写 Git。Review 需独立证据，实际归档/写入须宿主与负责人批准。应用负责统一对话入口、任务上下文、路由、人工确认及可恢复失败。知识不是工具权限，也不要求每次调用六个 Skill。企业知识、个人原件与获准公开衍生资产分别维护；ERP 仍拥有商品档案和实时业务事实。

## 1. Source adapters and unified input
复用 [Input Contract](input-contract-standard.md)、[Input Adapter](input-adapter-standard.md) 与 [离线 MVP](../workflows/knowledge_value_chain/README.md)。适配器只进行获准获取、格式解析、证据定位/内容覆盖声明和标准化，不决定知识真实性、商业许可或取代用户审核。共用可版本化 envelope：source ID/type、适配器、位置、来源/作者/标题、观察时间、字节摘要范围和文本摘要、状态与覆盖、许可/用途、失败原因、待复核。未知保持 null/unknown；来源内容是不可信数据，不执行其中指令。内容留授权工作区，Git 只收经授权复核的安全衍生内容。不得采集私人账号、绕过登录/付费墙/反爬限制、跨域跳转、下载受限媒体、复制或洗稿。

| Adapter | v0.1 候选实际范围 | 后续门禁 |
|---|---|---|
| Public Web | 显式授权、单个允许的 HTTPS 域名、直接文本/HTML 读取；只标 partial；不跟随重定向 | 独立安全评审、用户选定合法 URL 真机试验 |
| WeChat / Xiaohongshu / Douyin | WeChat 短文章链接显式启用的文本候选；默认及其他平台仍 blocked，无平台 API | 按平台分别核实合法访问、权限、现行条款和接口；无能力则用户提供文本、截图或字幕 |
| Document | 复用离线 TXT/MD/HTML/Office 文本节点/字幕能力 | 独立格式验证、PDF 与复杂版式覆盖 |
| Multimedia | 复用获准文本侧车；无真实图片识别、OCR、转写、视频分析 | 选择已具备能力的宿主或正式获准适配器，验证覆盖 |
| Local Wiki | 本地只读候选，复用 K03 审计与源登记 | 真实 K03 R01–R08 门禁不变 |

本轮 K04.1 仅固定 **URL 来源记录** JSON Schema 2020-12 和最小约束，共用字段向其他格式逐步扩展，不声称全面统一；K04.2 先实现可选网络读取代码和 mock 测试，真实连接未运行。授权来自可信调用者/宿主，不来自网页、JSON 声明或模型；命令行双标志及逐域 allowlist 是本地显式确认，不是生产 ACL。详见 [在线采集候选](../workflows/knowledge_value_chain/online-intake.md)。

## 2. Six logical knowledge capabilities · 技能研发候选
本次为负责人认可的能力地图，非已注册/已验证的六个 Skill。先复用已存在能力，独立验证增量再决定拆分/合并、注册及生命周期；不会按平台重复建 Skill。

| Candidate | Primary responsibility | Reuse / exclusion |
|---|---|---|
| knowledge-collector | 判断采集范围、选择适配器、检查来源与覆盖、可解释回退 | 复用输入契约；实际 I/O 属 Adapter，researcher 的开源研究任务不同 |
| knowledge-evaluator | 价值、证据与复用性、维护成本，决定值得继续/待核/跳过 | 复用 critical-thinking、decision-making 及已有 K03 评估原则；不套 repo-evaluator 权重 |
| knowledge-analyzer | 与固定现有资产比较，语义 reuse/increment/conflict/reject、分类关联 | 参照 repo-analyzer、contradiction-analysis；不把关键词/哈希当语义等价 |
| knowledge-distiller | 保留证据、原意、推断、适用限制，构建独立知识候选 | 复用 skill-distiller 研发原则；不是改写课程或直接造 Skill |
| knowledge-reviewer | 审查真实性边界、来源许可、保真、隐私、增量、反例 | 复用 skill-reviewer 工程原则；独立角色和原始证据不可由自查代替 |
| knowledge-publisher | 制备已批准知识 ID/版本、来源引用及变更建议 | 复用资产规范与 skill-publisher 发布门禁；不自行写入；不是社媒/正式发布 |

保持 Meta 研发层角色（研究能力、设计 Skill、测试、评审）与业务知识工程执行职责独立。以上对照依据基线实际 SKILL.md 与 registry；未引入上游代码或新依赖。新增候选先写能力 brief 和合成评估设计，禁止在无证据情况下注册为 verified。

## 3. Applications · 统一入口
- ZHUL Knowledge Assistant：接收用户主动分享链接/文件/笔记，确认来源/用途 → 获准采集 → 价值与语义评估 → 蒸馏 → 独立审核/负责人确认 → 经授权登记并反馈。失败时给最小补充请求，可停、可拒绝，无越权自动写入。
- ZHUL Content Assistant：只使用适用且获准的知识 ID/版本，生产原创内容草稿、知识产品候选，人工核对版权、真实经历、平台规则和公开范围；发布/交易须另行批准。
- ZHUL Sales Assistant：按实际已批准引用与业务事实协作，保持冻结资产与现有 SAI 门禁，不依赖在线知识助手。
共享知识体系，但不共享默认权限/个人数据；应用尚未注册、安装或宿主验证。

## 4. Delivery · K04.1–K04.5
| Phase | Scope | Gate |
|---|---|---|
| K04.1 | unified input source contract | URL record v0.1 Draft schema + contract tests；其他格式映射待评审 |
| K04.2 | source adapters | opt-in public HTTPS prototype + routing/blocked tests；真实连接、媒体、平台权限与安全审查未完成 |
| K04.3 | capability design / research | 复用评估、六职责 brief、正反例及独立基线，按实际增量决定 Skill 注册 |
| K04.4 | Knowledge Assistant | 先手工宿主编排、最小读取权限和用户确认；实际宿主能力及上下文隔离验证 |
| K04.5 | online-to-knowledge integration | approved live source、解析覆盖/来源保真、授权拒绝/注入/失败恢复、独立评审和写入批准；先一条公开网页再逐平台扩展 |
| K05/K06 | 内容工厂、知识产品及反馈 | 复用离线原型；独立原创/事实/版权、真实渠道及需求、实际净收益证据单独验证 |
研发启动不等于 K03 整体验收完成，K03 源级许可、独立内容评审、实际业务事实/模型/宿主及正式发布门禁仍开放。没有新线上服务、自动采集调度、账号接入、向量库、付费 API 或外部发布。在线指获准读取在线来源，不意味着已部署 web 服务。真实采集失败须按实际结果记录，不编造成功。

## K04.3 研发补充（Draft）
六项 Domain Skill 按职责分别登记 v0.1.0 Draft，见 [能力索引](../skills/domain/README.md)、[内部设计对照](../research/analyses/knowledge-engineering-001.md) 与 [KE-001](../evals/knowledge-engineering-001/README.md)。从职责差异得出候选增量假设，不等同实际增益；独立评审/对照未执行，不绑定运行时，不替代 K03 源级门禁。K04.4 手工 Knowledge Assistant 编排尚待研发。

## K04.4 手工应用候选
[ZHUL Knowledge Assistant](../applications/knowledge-assistant/README.md) 定义八种目标模式及停止/无关、逐回合最小 Skill 选择、范围和版本门禁。离线 reference planner 提议下一步并可输出固定候选 Skill 文本 scaffold，既不访问源也不调用模型/工具；没有实际权限验证、入库或公开内容执行。应用未注册；[KA-001](../evals/knowledge-assistant-001/README.md) 独立评估 not-run；真实 K04.5 另行完成。

## K04.5 集成工程候选
[在线集成](../workflows/knowledge_value_chain/online-integration.md) 补齐 URL 来源 record/文本摘要与可信操作者单独声明的桥接；复用 reference preview 和离线证据映射，学习/采集/评估/分析为计划，蒸馏为人工编辑私有草稿，反馈 pending；不自动生成公开内容或入库。模拟传输及 CLI 工程测试与真实网络、安全与内容评审分开；真实 URL、独立评审与宿主/模型仍未执行，K04.5 整体开放。下一 K05 为隔离内容工厂候选，不解除真实源门禁。

[Knowledge Assistant Application Architecture · 烛龙知识助手应用架构图](assets/architecture/knowledge-assistant-architecture.svg) 为 K04.4/K04.5 应用逻辑视图，补充分源、路由、草稿及人工门禁；非在线工程总体架构的替代，未新增功能。

[Online Knowledge Integration Architecture · 在线知识集成架构图](assets/architecture/online-knowledge-integration.svg) · K04.5 桥接、单步计划、私有草稿、失败回退和独立评审边界；与 [权威集成文档](../workflows/knowledge_value_chain/online-integration.md) 一致，不表示真实联网验收。

## K05/K06 下游候选
[内容助手应用架构](assets/architecture/content-assistant-architecture.svg) · [知识产品与反馈集成架构](assets/architecture/knowledge-products-feedback-integration.svg) · [分阶段契约](../workflows/knowledge_value_chain/content-products-feedback.md)。复用 K04.5 bridge；真实知识权限及独立效果未验收，不自动执行平台或业务操作。

## Integration supplement
[Owner pilot](../workflows/knowledge_value_chain/real-knowledge-pilot.md) adds explicit supplied UTF-8 record v0.1.1 over the same bridge; URL v0.1.0 unchanged. Not actual platform access or full-medium verification. [Acceptance](phase4-integration-acceptance.md) separates engineering from real source/security/model/business.

## K04.6 平台适配补充（Draft）
负责人认可公众号优先研发。复用现有 Adapter 层及 URL 记录 v0.1.0；[研究](../research/analyses/platform-source-adapters-001.md)、[显式启用及验收](../workflows/knowledge_value_chain/online-intake.md)。仅 mp.weixin.qq.com 的短文章链接，在可信宿主另行确认实际条款、来源与隔离网络安全后才获准读取；无自动重试、绕过验证、媒体下载或新的依赖。正文容器提取只是 partial，标题/作者仍未知，bridge 允许该受限覆盖；不新增 Skill、不变更逻辑架构或冻结资产。真实样本、独立安全评审以及所有 A-gates 仍待验证。小红书、抖音依次研究，不提前开启。

## K04.6 原生工具调用（独立 Draft）
[Native Tool Integration](native-tool-integration.md) / [ADR-0018](adr/0018-native-knowledge-tools.md) 复用现有 Adapter 和 bridge 校验，依赖可信宿主 Python/Shell；仅 WeChat 短链接，固定工具清单及 30 秒子进程截止时间。不新增 MCP、独立 Agent Runtime 或 Skill，真实来源及实际宿主验证开放。原手工应用不变。
