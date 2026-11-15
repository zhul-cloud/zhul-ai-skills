# ZHUL Application & Naming Standard v1.0
状态：开发分支，待 PR 评审。Application 面向用户业务目标，Skill 是原子能力，Workflow 是过程。应用是入口与交付契约，不是新的技能依赖层。
## Naming
中文品牌名采用 烛龙 + 简短业务功能（如 烛龙客户背调）；英文品牌名 ZHUL + 业务功能。用户可用简短中文别名。工程 ID 使用稳定英文小写 kebab-case（不含品牌、版本、Pro/X 等后缀），目录同 ID。品牌名、英文名、ID、别名全局唯一（Unicode NFKC、casefold、空白归一后）。避免宽泛别名（如 分析、帮我）和重叠功能名。旧名如需兼容，登记别名而非复用历史 ID；重大语义变更定义新版本/新应用。版本以 registry/applications.json 为准。
## Invocation
显式选择应用或精确名称/别名解析；CLI resolve 只解析注册名称，不将客户资料中的关键词当命令。自然语言示例用于宿主意图识别设计，不代表已经支持自由文本触发；宿主需消歧、识别用户实际意图和授权。未注册名称失败，不模糊匹配、不静默替换。Draft 默认拒绝启动，试验显式 opt-in。应用名称不扩大权限，不自动安装。
## Definition
注册 ID、中文/英文显示名、aliases、version/status、purpose、workflow、input/output contract、profile、entrypoint。应用复用既有组件；敏感实例在授权目录，禁止入 Git。提供 README、调用示例、适用与不适用场景、交付物与失败状态、测试。实际宿主安装、模型效果、业务验证与发布门禁独立。
## Acceptance
名称唯一/规范、路径存在、别名精确解析、未知拒绝、Draft 限制、工作流入口与测试。真实用户易用性、自然语言触发和业务交付需独立验收。

## README 架构图视觉标准
每个业务应用 README 必须包含应用架构与技能协作图，应用中心 README 包含发现、路由、注册与应用目录关系，总 README 保留全局逻辑架构。使用 Mermaid 自上而下分层图，节点以英文名称及中文业务说明为主；蓝色应用、紫色工作流、青色技能、琥珀色治理/人工复核、灰色基础设施与规划节点。规划使用虚线且明确状态；每张图附图例，区分接口、人工交接与自动执行。图与实际代码同 PR 更新；控制节点数量，复杂图按职责拆分。CI 静态检查围栏与链接不等于实际 Mermaid 渲染验证，需人工复核。

## Invocation Protocol
新增 [应用调用协议](application-invocation-protocol.md)，精确名称与显式调用前缀支持发现、计划和确认启动，任意自然语言属于宿主待验证能力。旧 launch CLI 保留本地兼容入口；新协议为推荐入口，并非不可绕过的安全边界。

## Application / Integration Architecture assets
按负责人最新要求，应用架构图与集成架构图必须作为独立 SVG 工程资产随同一 PR 持久化；原 Mermaid/可编辑图源保留，模块文档和根 README 展示或导航，不能仅在研发对话展示。详细命名、视觉状态、同步及验收以 [文档规范 · 架构图工程资产交付](documentation-standard.md) 为准。技能协作图继续依原视觉规范维护；作为应用/集成架构交付时同样适用独立 SVG 要求。

## Internet-native visual design
工程架构图采用 [统一互联网原生视觉规范](internet-visual-design-standard.md)，保留已有节点、状态色、关系、人工/自动边界、独立 SVG 路径及可编辑源。蓝紫品牌头部不替代状态语义；此为视觉升级，不改变应用契约及功能。
