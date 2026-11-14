# FP-001 research (2026-11-14)
需求：独立于企业场景的第一性原理决策技能。内部 socratic-questioning 已覆盖提问诊断，但缺少约束驱动的方案重建；两者可选协作，不设强依赖。
查询：github first principles thinking skill SKILL.md first principles reasoning open source；github first principles thinking mental models first principles skill license。
候选与证据（公开网页抽样，未执行代码）：
- FP-A: https://github.com/awesome-skills/first-principles-skill/blob/main/SKILL.md ，E1: Phase 1–5，明确目标、挑战前提、重建与检验；仓库标 MIT。
- FP-B: https://github.com/danyuchn/first-principles-skill ，E2: README What Changed from Upstream，需求删除优先；README 声明 MIT inherited。与 A 有上游关系，不作独立实证。
- FP-C: https://github.com/RavenlionX/first-principles-thinking ，E3: README 五阶段工作流，约束区分、试验和转向；仓库标 MIT。
未核实实际测试、维护质量、完整许可文本及固定提交；请求公开 GitHub commits API 未能访问。revision=null，preliminary。未作全量审计。筛选其他候选时优先直接匹配技能而非大型集合；未逐项深入检查。
评估：七维按需求匹配25/设计20/成熟15/复用15/测试10/维护10/兼容5。A: 5/4/null/4/null/null/null；B: 4/3/null/4/null/null/null；C: 4/4/null/4/null/null/null。定性文档评估，匹配依据为 E1–E3；设计依据为目标、约束与验证结构；复用依据为概念可脱离工具。已评权重60，得分 A53、B44、C48（非完整百分制，不作成熟度排序）。许可/安全未完成，阻断正式导入；只做独立概念设计，不复制代码或文档。策略 Distill。
