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
