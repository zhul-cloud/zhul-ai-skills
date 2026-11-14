# ADR-0007 | Universal Host Adapter
- 状态：Accepted（负责人授权开发，开发分支待评审）
- 日期：2026-11-14
## 决策
统一资产收集与摘要校验，ChatGPT Project 平铺文件，Claude Code/Codex 使用原生项目级 skill 目录；不新增 MCP、不嵌套完整业务引擎。共享应用指令及引用资料，现有本地 workflow 可选且需匹配 checkout 和依赖。
## 依据
OpenAI CLI installation (https://developers.openai.com/api/reference/cli) 明确列出两种项目技能目录；OpenAI plugin skills (https://developers.openai.com/plugins/build/skills) 支持 SKILL.md 与 references。平台实际能力需宿主验证。
## 边界
导出与校验不等于安装、升级或行为测试。手动复制到新路径；旧版本不自动覆盖。无签名、无自动更新、无插件发布。
## 验证
离线布局/摘要/一致性测试、跨平台独立评估协议。
