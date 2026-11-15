# ADR 0012 | 共享认知底座及版本化引用
状态：Accepted（负责人认可设计，开发分支待 PR 评审）；2026-11-15。
## Context
用户提供四模块世界观，希望三个智能体共享维护；随后认可六模块跨领域扩展及版本化更新。现有 Core Skills 已覆盖多种思维方法，MVP 冻结。
## Decision
在 knowledge/worldview 保存六模块、共同判断原则及源文概念映射；使用 [手工版本引用标准](../worldview-reference-standard.md) 关联候选。知识提供视角，Core Skills 提供方法执行，Domain Skills 提供业务执行；不新增 Skill、路由器、自动加载器、数据库或强制依赖。历史战略思想适配为现代经营，避免军事化敌我、人性绝对化及虚假稀缺。
## Alternatives and tradeoffs
把原文复制到所有智能体：难维护且版本冲突；共享 HEAD 自动同步：更新方便但破坏冻结及可复现，拒绝；固定引用：需要显式升级评审，但边界清楚、可回退。
## Validation
[WV-001](../../evals/worldview-001/README.md) 尚未独立执行；三个实际对象待明确，无宿主绑定。保留原冻结资产；不将设计批准等同实测或发布。
