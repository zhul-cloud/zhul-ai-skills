# 38 项技能文本审查 · 2026-11-16

当前真实行为验收：SAI 探索 **0/134**、正式 **0/402**，KE **0/216**，KA **0/144**；CF **0/60**、KP **not-run**、NS **0/8**。本轮没有运行行为验收，数字沿用受审版本的[权威交接](../../context/HANDOVER.md#当前状态)。38 项技能均为 Draft。

审查基线固定为 `9741b20be13c2219d8d1c1177e040e16c7ecacd7`。38 项全部读完：**2 项涉及问题，36 项未发现文本问题；高 0、中 3、低 0**。优先处理旧版基线引用及 Reviewer 判定范围。未发现文本问题不代表技能有效、稳定或通过验收。

## 保留发现

### M01 · 中 · sales-conversation 的 SC-002 旧版基线引用不能解析

**事实。** [skills/domain/sales-conversation/tests/relationship-cases.md:2](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-conversation/tests/relationship-cases.md#L2) 将 SC-002 对照的 v0.1.0 固定为 `941415bca8304530568417925e1477c5e329`；[research/analyses/sales-conversation-002.md:6](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/research/analyses/sales-conversation-002.md#L6) 重复该值。本轮在完整本地 Git 历史执行 `git cat-file -t 941415bca8304530568417925e1477c5e329`，返回 `Not a valid object name`。这不是仅凭长度判断：Git 允许唯一缩写，但该字符串也不能解析为对象。执行 `git rev-parse fbc449f29b83f37ccbf9bb151237474ed57d00f8:skills/domain/sales-conversation/SKILL.md` 得到 `941415bca8304530568417925e1477c5e7b5e329`，对此执行 `git cat-file -t` 返回 `blob`。

**影响推断。** 操作者无法按记录直接回读精确旧版，对照的可复现性受损；不代表当前技能整体无法执行，也没有实测 SC-002 行为失败。当前 v0.2.0 正文已列入 [evals/sales-integration-001/freeze.json:44](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/evals/sales-integration-001/freeze.json#L44) 的冻结清单，本问题位于测试和研究记录。

**建议。** 后续先核对历史提交与旧版内容，修正这两处基线记录，再开展对照。保留冻结正文与现有案例；本 PR 只报告，不修改它们。

### M02 · 中 · skill-reviewer 未区分 Draft PR 审查与发布门禁

**事实。** [skills/meta/skill-reviewer/SKILL.md:3](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-reviewer/SKILL.md#L3) 同时面向“技能 PR 质量门禁及发布候选评估”；[skills/meta/skill-reviewer/SKILL.md:15](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-reviewer/SKILL.md#L15) 统一要求“全部发布门槛有证据才可 PASS”。[docs/release-protocol.md:3](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/release-protocol.md#L3) 的 verified 门槛包含 owner approval，同时允许 PR 包含 drafts；[docs/skill-lifecycle.md:16](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-lifecycle.md#L16) 也允许草稿进入 PR。[docs/evaluation-protocol.md:9](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/evaluation-protocol.md#L9) 规定 Reviewer 审查报告之后才由负责人审批。

**影响推断。** 未按审查类型区分的 PASS 条件，可能将合规 Draft 的工程审查错误地阻断，或让 Reviewer 报告与负责人批准的次序含混。这是文本间的适用范围问题，没有运行 Reviewer 来验证该后果；发布前负责人批准仍是有效门槛。

**建议。** 后续明确审查 scope：工程/Draft PR 结论与发布资格分别报告；发布证据不足保持 Draft，并明确待负责人审批，不以工程通过替代发布许可。

### M03 · 中 · skill-reviewer 的工程原则计数仍是旧版

**事实。** [skills/meta/skill-reviewer/SKILL.md:10](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-reviewer/SKILL.md#L10) 要求对照“五项工程原则”，同句也引用现行 skill-specification。当前 [docs/skill-specification.md:3](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-specification.md#L3) 明列九项，[docs/engineering-principles.md:6](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/engineering-principles.md#L6) 至第 14 行列出完整九项；[docs/skill-lifecycle.md:3](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-lifecycle.md#L3) 仍保留同样的旧计数。

**影响推断。** 两种计数可能使审查范围解释不一致。由于同句已引用现行规范，不能据此断言 Reviewer 实际漏检了四项，也不能将它当作已观察到的行为缺陷。

**建议。** 后续将技能指向唯一现行九原则，并同步纠正生命周期中的旧引用，避免重新复制维护原则全文。本轮不修改规范。

## 逐项覆盖

版本、层及状态以 [registry/skills.json](../../registry/skills.json) 为准；SKILL 正文未重复版本或状态不构成缺陷。下表结论仅表示本次文本审读结果。

| 层 | 技能 | 注册版本 | 文本审读结果 |
|---|---|---|---|
| core | [socratic-questioning](../../skills/core/socratic-questioning/SKILL.md) | 1.0.0 | 未发现文本问题 |
| core | [first-principles](../../skills/core/first-principles/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [critical-thinking](../../skills/core/critical-thinking/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [systems-thinking](../../skills/core/systems-thinking/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [root-cause-analysis](../../skills/core/root-cause-analysis/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [decision-making](../../skills/core/decision-making/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [contradiction-analysis](../../skills/core/contradiction-analysis/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [investigation-research](../../skills/core/investigation-research/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [practice-driven-thinking](../../skills/core/practice-driven-thinking/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [strategic-thinking](../../skills/core/strategic-thinking/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [resource-concentration](../../skills/core/resource-concentration/SKILL.md) | 0.1.0 | 未发现文本问题 |
| core | [self-correction](../../skills/core/self-correction/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [customer-research](../../skills/domain/customer-research/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [customer-qualification](../../skills/domain/customer-qualification/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [customer-message-analysis](../../skills/domain/customer-message-analysis/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [business-english-reply](../../skills/domain/business-english-reply/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [sales-conversation](../../skills/domain/sales-conversation/SKILL.md) | 0.2.0 | 有问题（1条：M01） |
| domain | [sales-discovery](../../skills/domain/sales-discovery/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [sales-follow-up](../../skills/domain/sales-follow-up/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [objection-handling](../../skills/domain/objection-handling/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [deal-closing](../../skills/domain/deal-closing/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [customer-development](../../skills/domain/customer-development/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [sales-coaching](../../skills/domain/sales-coaching/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [knowledge-collector](../../skills/domain/knowledge-collector/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [knowledge-evaluator](../../skills/domain/knowledge-evaluator/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [knowledge-analyzer](../../skills/domain/knowledge-analyzer/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [knowledge-distiller](../../skills/domain/knowledge-distiller/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [knowledge-reviewer](../../skills/domain/knowledge-reviewer/SKILL.md) | 0.1.0 | 未发现文本问题 |
| domain | [knowledge-publisher](../../skills/domain/knowledge-publisher/SKILL.md) | 0.1.0 | 未发现文本问题 |
| meta | [skill-creator](../../skills/meta/skill-creator/SKILL.md) | 0.1.1 | 未发现文本问题 |
| meta | [skill-tester](../../skills/meta/skill-tester/SKILL.md) | 0.1.0 | 未发现文本问题 |
| meta | [skill-reviewer](../../skills/meta/skill-reviewer/SKILL.md) | 0.1.0 | 有问题（2条：M02、M03） |
| meta | [repo-researcher](../../skills/meta/repo-researcher/SKILL.md) | 0.1.0 | 未发现文本问题 |
| meta | [repo-analyzer](../../skills/meta/repo-analyzer/SKILL.md) | 0.1.0 | 未发现文本问题 |
| meta | [repo-evaluator](../../skills/meta/repo-evaluator/SKILL.md) | 0.1.0 | 未发现文本问题 |
| meta | [skill-distiller](../../skills/meta/skill-distiller/SKILL.md) | 0.1.0 | 未发现文本问题 |
| meta | [skill-publisher](../../skills/meta/skill-publisher/SKILL.md) | 0.1.0 | 未发现文本问题 |
| meta | [skill-evolver](../../skills/meta/skill-evolver/SKILL.md) | 0.1.0 | 未发现文本问题 |

## 范围、检查及边界

**AI 文本审读。** 两名同为 `gpt-6.1-sol` 的隔离子代理分别负责 Core/Meta 21 项及 Domain 17 项；主代理全文复核 38 份 SKILL 正文、全部保留发现及相关应用交叉引用，执行代理负责静态核对与集成。逐行语义核对是 AI 文本审读，不是人的复核，也不是异构模型独立复核；另一模型复核待负责人安排。

技能目录完整阅读 **120 个文件**：38 份 SKILL、38 份 README、38 份基本测试案例，另 Domain 5 份 references 与 SC-002 的 relationship-cases.md。另核对三层 README、注册表、适用规范及相关应用入口；不将这些范围外材料计入 120。检查目标、触发与不适用情形、输入输出、决策与停止条件、权限、依赖、事实及证据边界和跨文档一致性。

**自动静态检查。** 在固定基线的隔离 checkout 执行：

- `python scripts/validate.py`：38 项注册技能通过现有静态规则；实际 SKILL 与注册项一一对应，Core 12、Domain 17、Meta 9，均为 draft，无重复名称或路径。name/frontmatter、目录/layer、注册 SemVer、description 长度及测试文件存在检查通过。
- `python scripts/validate_docs.py`：必须 README 和受支持相对文件链接检查通过。`python3` 命中本机不可执行的 WindowsApps 别名，改用已安装的 Python 3.13 `python` 执行同一脚本。
- 内联只读 Python 核对：38 项 dependencies 均为空，声明依赖边为 0，无缺失依赖或环；3 项注册组合的步骤名称及版本匹配。空依赖不代表自动调用，也不妨碍文档说明手工交接。
- 将现有轻量 Markdown 链接规则扩展到报告写入前的全部 **390 个 .md 文件**，受支持相对文件链接错误为 0。该规则不覆盖外链可用性、锚点、引用式链接、HTML、复杂 Markdown 或实际渲染。
- Knowledge Assistant 的 6 个候选 pin、Sales Assistant 的 6 个冻结条目、SAI 的 16 个冻结条目，逐项核对受审 HEAD Git blob 与本地原始字节 Git blob，均匹配各自清单。该结果仅对应这三份清单，不要求其他历史基线一律等于当前 HEAD。
- Sales integration 表中 11 项名称、版本及 blob 匹配，包括冻结入口使用的 2 项、专项候选 7 项及研究/资格 2 项；Knowledge Assistant 6 项 pin 的名称、路径、版本匹配注册表。应用 Markdown/JSON 中显式 SKILL 路径均存在；Content Assistant 为独立应用草案，没有据此新增注册技能，未集成本身不列为缺陷。
- 报告写入后再次执行上述技能/文档静态检查，并单独检查报告受支持链接（错误 0）及覆盖表 38 行，均通过；单文件暂存后的 `git diff --cached --check` 及 `git diff --check` 通过。这些检查只验证工程结构，不构成行为证据。

**本轮边界。** 仅新增这份报告，不修复技能、规范、应用、注册表、pins、冻结资产或运行代码；按用户单文件要求不修改 CHANGELOG/HANDOVER。没有外部资料联网采集；本地只做静态核对，未运行真实模型、宿主安装或真实业务工作流。PR 既有 CI 中的工程单测/离线合成 demo 不计行为验收。Git 获取基线、推送审查分支及建 PR 属于本次报告交付，PR 不合并。

本报告不启动验收，也不证明技能效果、稳定性、真实触发、安装或权限机制。M02/M03 对实际输出的影响需要行为测试才能确定，本轮未做。已保留问题的影响推断仍需后续获授权的修订与验证；正式行为、负责人决策及发布门禁继续开放。没有新架构设计或图，因而没有新增架构图交付物。
