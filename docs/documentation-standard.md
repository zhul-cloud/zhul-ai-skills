# ZHUL Documentation Standard v1.0
## 适用范围
独立职责模块及每个注册技能必须有 README.md。当前顶层模块清单由 scripts/validate_docs.py 管理，新增模块时同步清单；纯缓存、夹具、短小资源目录按需说明。复杂模块建议完整结构，简单模块可精简，不机械凑章节。
## README 结构
Overview（定位）、Why（背景）、What（能力）、Architecture（设计与图）、Workflow（流程）、Collaboration（协作）、Usage（使用）、Examples（示例）、Boundary（边界与当前状态）、References（规范与来源）。最低要求是非空标题正文，人工确认定位、使用方式、限制和相关入口；不适用内容可省略。示例不得冒充实测。
## 权威来源与图
README 面向人，SKILL.md 面向 AI 执行，registry 是版本/状态源，tests 是验收计划，docs 是正式协议，ADR 是决策记录，research 是研究与证据。不要重复维护规则全文。Mermaid 图区分概念关系、允许依赖、注册计划及已实现的宿主执行；标明规划或未验证状态。检查真实页面渲染，不以围栏成对代替渲染验证。
## ADR
重大架构、权限、接口、持久化或质量门禁变更必须新增 ADR：背景、决策、替代方案、取舍、验证及状态。文件编号唯一；旧决策被替代时保留历史并双向链接。普通文字或小修复无需 ADR。模板见 [ADR 模板](../templates/adr-template.md)。
## 提交与检查
同一 PR 更新实现、能力图、README、适用规范、注册表和 CHANGELOG；按影响范围验证。不得提交密钥、真实客户资料或未授权素材。运行 python3 scripts/validate_docs.py：检查必须的 README、标题、注册技能入口、受支持的 Markdown 相对文件链接及 Mermaid 围栏闭合。外链、锚点、引用式链接、HTML、复杂 Markdown 语法与实际渲染不在自动验证范围内，须人工按需复核。CI 不判定文档真实性或完整语义，不替代人工评审。未通过的门禁不得宣称通过。

## 仓库首页例外
根目录 README.md 是唯一项目首页。GitHub 优先选择 .github 中的 README，因此该目录使用 [ENGINEERING.md](../.github/ENGINEERING.md) 说明 CI 与研发治理；不得新增遮蔽根目录的 README 文件，静态校验检查此约束。

## 架构图工程资产交付（项目负责人明确要求，2026-11-15）
应用架构图（Application Architecture）及集成架构图（Integration Architecture）属于必交付工程资产。凡在研发对话、方案设计、评审或交付中输出并用于项目建设的此类图，无论 Draft、规划、现状或已实现，均必须在同一研发 PR 中保存为独立、可版本化的 SVG；不能只留聊天截图、临时渲染、外部图片链接或仅有 Mermaid。实质相同视图复用现有资产并更新，避免多份权威源；若图只是被否决的探索替代方案，按 ADR/研究证据标注，不将其当成已选架构。
- 统一目录 `docs/assets/architecture/`，稳定英文 kebab-case 名称（例如 `knowledge-assistant-architecture.svg`、`online-knowledge-integration.svg`）；SVG 自包含、文本可读、无脚本与外部资源。保留已有 Mermaid/可编辑源（优先在对应规范折叠展示）；源图与 SVG 同步，历史由 Git 维护。
- 对应应用/集成模块 README 或权威设计文档必须直接嵌入 SVG（相对路径），根 README 对应用与集成总体视图直接展示；详细辅助视图可从根 README 或模块索引导航，避免重复大图。更新相关文档、CHANGELOG，必要时 HANDOVER；图不另造架构权威。
- 沿用 [应用视觉标准](application-standard.md)：中英文标题/职责、统一配色、分层与箭头、图例；标明 Draft/规划/已实现/已验证区别，明确真实数据权威、人工/授权/失败门禁及执行边界。不将逻辑关系误绘为已自动运行的调用链。禁止在图或源中包含敏感资料、凭据、私有路径或未经许可素材。
- 交付验收：确认本轮所有应用及集成架构图均已登记在实际 Git 变更中，图文件、可编辑源、README 相对引用和版本一致；运行现有文档检查，检查 SVG XML 基本结构，人工比对实际设计/代码、图例和 GitHub 页面渲染。无法实际检查渲染或 CI 时如实列待核；不得将静态检查当作渲染、真实性、独立模型或业务验证。交付报告须有图文件与 PR/Commit 链接、未合并和验证状态；没有入库证据不得称图已沉淀。适用于 ChatGPT、Codex 及其他研发宿主；不要求另建服务，不改变冻结、保密、发布和真实验收门禁。

## Internet-native visual migration
统一 README 图像依 [互联网原生视觉规范](internet-visual-design-standard.md)。优先更新现有可编辑 SVG，而非用参考 PNG 覆盖。迁移记录须有清单、旧版与新版语义差异校验、实际渲染和引用检查；未完整枚举、未渲染或未独立评审的范围不得宣称完成。

## Root README architecture synchronization · 首页重大架构同步
负责人明确要求：凡重大应用、集成、系统、知识工程、能力边界及宿主架构更新，必须在同一变更/PR 更新根 README.md 的对应架构章节、独立 SVG、简明职责/状态说明及权威文档链接。将主要视图放入正式架构区或明确的专题区，不能仅在页尾追加链接。保持图源、代码/规范、版本与状态一致，区分 Draft、已实现及已验证；静态链接检查、实际渲染与人工评审分别记录。非架构级小修改不强制重画。适用于所有研发宿主。
