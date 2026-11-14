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
