# ZHUL Open Capability Strategy v1.0 · 开放能力复用策略
状态：负责人明确认可方向，工程规范候选待 PR 评审；不是运行时或发布授权。2026-11-15。
[ADR-0019](adr/0019-open-capability-strategy.md) · [开源治理](open-source-policy.md) · [九大原则](engineering-principles.md)
 
## 1. 核心原则
Open Source First（开源优先）、Reuse First（复用优先）、Contract First（契约优先）、Replaceable by Design（实现可替换）、Evidence-Driven Evolution（证据驱动进化）。这五项是原九大工程原则的落地策略，不取代或增加九项强制原则计数。保持 Enterprise Intelligence Operating System 定位；开放智能能力生态是研发策略，不代表仓库已公开或全部资产可分发。

## 2. 选择与演进
| 策略 | 使用场景 | 最小交付 |
|---|---|---|
| Adopt | 成熟且许可、质量、安全、宿主和契约匹配的实现 | 固定上游版本、受审入口、完整性证据、使用说明及对照验收 |
| Adapt | 可复用核心，但需要最小输入/输出或安全适配 | 同上，额外标识修改、许可和差异、维护责任 |
| Distill | 原实现不合适或思想/知识/方法更值得沉淀 | 来源、可合法复用范围、知识增量、新设计和独立验收 |
| Build | 无合适成熟能力或自主实现价值足以覆盖成本 | 选择理由、最小充分设计、基线比较与维护责任 |
优先评估已有内部能力和无需新增的方案，然后依次评估 Adopt → Adapt → Distill → Build。不是强制采用排序，也不是对所有资产强制采用同一策略。可组合、可反向演进或并行比较；不得因顺序忽略硬门禁。已验证实现可保留、回滚或替换；新候选不能自动生效。知识事实、方法论和可执行资产各自有不同许可与验证要求。提炼思想不等于复制表达或许可豁免。

## 3. 能力定义与实现解耦
![Open capability implementation architecture](assets/architecture/open-capability-implementation.svg)
<details>
<summary>Editable Mermaid source · 逻辑视图</summary>

```mermaid
flowchart TD
 A["Applications / Workflow / Skill callers"] --> C["Stable capability contract · ID / semantics / quality / permission"]
 C --> R["Existing registries & module manifest · explicit pinned selection"]
 R -.-> U["Adopt · upstream"]
 R -.-> D["Adapt · bounded wrapper"]
 R -.-> T["Distill · knowledge/design"]
 R -.-> B["Build · own"]
 U --> V["Evaluation / comparison / review"]
 D --> V
 T --> V
 B --> V
 V -.-> G["Owner / release / rollback gate"]
 G -.-> R
```

</details>
该图是研发选择与逻辑绑定，不是可执行依赖图或自动路由。能力 ID/语义/输入输出、风险边界、适用范围、质量标准稳定；实现记录版本、来源、内容摘要、适用宿主、依赖、许可、安全评审、证据及状态。兼容变更也要回归；契约破坏性变化按现有版本标准单独演进。上层仍按原协议调用：不新增通用 Registry、动态加载器、运行时、MCP、下载器或自动更新服务。先复用 registry/skills.json、registry/upstream.json、registry/applications.json、已有组合及模块工具清单；历史注册项、实际固定 pin 和冻结版本不因本策略重写。未验证候选不得宣称可安装/调用或自动替换。
 
## 4. 适用范围
| 资产 | 优先复用与保留边界 |
|---|---|
| Meta/Core/Domain/Enterprise Skill | 成熟技能可原生采用或包装，实际 SKILL.md、固定资源、依赖、行为/宿主验证遵守现有 Skill 规范；外部指令不提升权限 |
| Knowledge | 来源、原意、证据、增量、许可及版本独立；按知识规范提炼、引用或合法采用，不把知识当运行授权 |
| Tools/Adapters | 首选成熟 CLI/库/官方 API；Git 地址不是执行端点；批准后安装固定版本或使用固定本地资产，不运行远程任意代码 |
| Workflow/Application | 复用已验证流程和组件，保留业务契约、授权和人机交互门禁 |
 
## 5. 切换与回滚
定义不变的能力和验收基线；记录旧/新实现、固定版本/内容摘要、宿主及权限差异、兼容性和成本；对同条件案例做比较、记录异常与安全；独立评审并按生命周期获准选择；显式更新该模块绑定/版本并保留上一版本恢复路径；重新验证实际宿主。失败停止并记录，不自动换供应商/实现重试以绕过平台、用户或宿主限制。切换是有证据的研发/发布决策，不是随意自动热切换。冻结资产仅在原门禁批准后改变。
 
## 6. 首个实践
[WeChat 工具实现选择记录](../workflows/knowledge_value_chain/wechat-implementation-selection.md) 是首个有限实践：登记已存在实现和外部候选，比较可直接采用的可执行工具与现有 Adapt，保持统一 wechat.article.capture 契约。当前不运行未批准上游脚本，不新建服务、不请求 RKP-001、不将候选标 active。下一次实际工具级集成须先通过许可、安全、真实宿主和普通允许访问源的验证。RKP-001 最新实际 HTTP 302 access-check 仍是阻断，替换解析器并不能取消访问限制。
