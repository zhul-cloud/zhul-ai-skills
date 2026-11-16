# 38 项技能文本审查 · 2026-11-16

当前真实行为验收：SAI 探索 **0/134**、正式 **0/402**，KE **0/216**，KA **0/144**；CF **0/60**、KP **not-run**、NS **0/8**。本轮没有运行行为验收，数字沿用受审版本的[权威交接](../../context/HANDOVER.md#当前状态)；38 项技能均为 Draft。

本轮补审相对[上一版报告 `00ba23421f96933826a9fe4aa72bfa41e9a3d50b`](https://github.com/zhul-cloud/zhul-ai-skills/blob/00ba23421f96933826a9fe4aa72bfa41e9a3d50b/research/evaluations/skills-text-review-2026-11-16.md)，新增等待例外、HCQC 绑定、正文完整性及编辑一致性发现，并扩充 M03 的研发策略冲突。上一轮没有建立规则例外逐项对照和正文九项证据矩阵，将相似质量条款当作显式规范绑定核对，也未记录模板编辑项；这是审查方法的漏查，CI 不能证明语义审查完整。以下修正结论，不把合成逻辑反例或文本影响推断写成实际模型行为。

受审基线仍固定为 `9741b20be13c2219d8d1c1177e040e16c7ecacd7`，不随 main 自动更新。38 项全部覆盖，保留 **8 项发现：高 1、中 4、低 3，涉及 19 项技能；其余 19 项未发现文本问题**；19 项中 4 项涉及高/中问题，15 项仅涉及低级编辑或正文完整性问题。优先处理 H01，再处理 M01–M04。一个共性发现可涉及多个技能，不按技能数重复计缺陷；未发现文本问题不代表有效、稳定或通过验收。

## Claude 六项发现的核定

| 原发现 | 判定与本轮处理 |
|---|---|
| 1. 成交技能缺等待例外 | 成立，H01。按门禁字面存在误拦截合法客户回复/必要履约的风险；实际模型是否补偿未测。 |
| 2. 多技能重复维护门禁、状态、交接、质量规则 | 重复事实成立，但集合不同不一律是缺陷。以下对照区分有意职责差异与实质漂移；实质例外遗漏归 H01，不重复计四个技能缺陷。重复是否导致漂移仅是原因推断。 |
| 3. sales-conversation 未绑定 HCQC | 有限成立，M04 同时覆盖 sales-discovery 当前独立入口；已有真实性等要求，不能说 HCQC 全未落实，也不能倒推早于规范的创建违规。 |
| 4. 必须项普遍缺失 | 去 frontmatter 后确有 13 项无“触发”、24 项无“原则”关键词，但关键词缺失不等于义项缺失；例如 contradiction:16 的“触发条件”也只是重新排序条件。38×9 正文矩阵仅保留三项低级正文位置/明确性缺口 L01，不把缺标题当缺内容。 |
| 5. Reviewer 仍用三策略 | 成立，并入 M03；旧三项研发口径、现行四项研发要求及五项实施策略属不同集合，不能机械将 3 改 5。 |
| 6. Core/Knowledge 目标与输入模板化 | 低级编辑问题成立，L02；方法、工作流和边界已实质分化，不能据重复句式认定空壳或已降低效果。 |

## 按严重性保留的发现

以下证据链接均固定到受审基线；事实、影响推断及建议分别列出。

### H01 · 高 · deal-closing 的 hold 门禁遗漏客户请求与必要履约例外

**事实。** [deal-closing:14](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/deal-closing/SKILL.md#L14) 仅写“约定未到且无真实重要更新→hold”，缺少客户主动请求、必要且获授权履约两项例外；而 [sales-conversation:23](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-conversation/SKILL.md#L23)、[sales-follow-up:13](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-follow-up/SKILL.md#L13)、[customer-development:15](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-development/SKILL.md#L15) 均包含三类例外。成交自身第 15 行又要求收到 PI 请求但缺字段时只问必要缺口，第 20 行要求简单回复直接给稿。

**影响推断。** 按门禁字面会误拦截合法回复或必要履约，影响核心业务动作，故列高。合成逻辑反例：“约定下周联系，客户今天主动要 PI，但我方没有新事实”，同时满足等待门禁与回复要求；这不是模型测试结果，实际模型会否从其他步骤补偿仍需行为测试。

**建议。** 后续隔离候选补齐三类例外及授权边界，明确不得借履约/请求例外继续营销或规避退订；加入反例后全量复测。正文已列入 [SAI freeze:64–66](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/evals/sales-integration-001/freeze.json#L64)，本轮不原位修改。

### M01 · 中 · sales-conversation 的 SC-002 旧版基线引用不能解析

**事实。** [relationship-cases:2](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-conversation/tests/relationship-cases.md#L2) 和 [sales-conversation-002:6](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/research/analyses/sales-conversation-002.md#L6) 将 v0.1.0 固定为 `941415bca8304530568417925e1477c5e329`。上轮在完整本地 Git 历史执行 `git cat-file -t` 返回 `Not a valid object name`；不是仅凭长度判断。对历史提交 `fbc449f29b83f37ccbf9bb151237474ed57d00f8` 的该 SKILL 执行 `git rev-parse <commit>:skills/domain/sales-conversation/SKILL.md` 得到 `941415bca8304530568417925e1477c5e7b5e329`，类型为 `blob`。

**影响推断。** 记录不能直接回读精确旧版，损害对照可复现性；不表示当前技能无法执行，也没有实测 SC-002 失败。**建议。** 后续核历史内容后修正两处记录；保留冻结正文、案例及基线，本 PR 只报告。

### M02 · 中 · skill-reviewer 未区分 Draft PR 审查与发布门禁

**事实。** [skill-reviewer:3、15](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-reviewer/SKILL.md#L3) 同时面向技能 PR 与发布候选，却统一要求“全部发布门槛有证据才可 PASS”。[release-protocol:3](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/release-protocol.md#L3) 的 verified 要求 owner approval，同时允许 Draft PR；[skill-lifecycle:16](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-lifecycle.md#L16) 也允许草稿进入 PR。[evaluation-protocol:9](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/evaluation-protocol.md#L9) 则规定 Reviewer 报告后由负责人审批。

**影响推断。** 可能错误阻断合规 Draft 工程审查，或混淆审查与批准次序；没有运行 Reviewer 验证此后果。**建议。** 分开报告工程/Draft PR 结论与发布资格；发布证据不足保留 Draft、待负责人审批，发布批准门槛继续有效。

### M03 · 中 · Reviewer 与生命周期仍保留旧工程原则及研发策略口径

**事实。** [skill-reviewer:10](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-reviewer/SKILL.md#L10) 仍写“五项工程原则、三项研发策略”；[skill-lifecycle:3](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-lifecycle.md#L3) 列 Research First、Distill, Not Copy、Evidence Driven 及五原则。当前 [engineering-principles:6–14](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/engineering-principles.md#L6) 为九项，[skill-specification:15](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-specification.md#L15) 为 Research First、Reuse First、Contract First、Evidence Driven；[open-capability-strategy:6、11–15](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/open-capability-strategy.md#L6) 另列五项实施策略并允许 Adopt/Adapt/Distill/Build。

**影响推断。** 原则计数和复用取向可能解释不一致；同句已引用现行规范，不能断言实际漏审四项或拒绝合法 Adopt。**建议。** 指向现行权威集合并澄清层级，同步后续规范修订；不是简单把“三项”改成“五项”，也不复制维护原则全文。

### M04 · 中 · sales-conversation / sales-discovery 当前独立入口的 HCQC 标准/验收绑定待补齐

**事实。** 两技能完整目录未见 HCQC / Human Communication Standard 引用或完整验收映射；[conversation:26、29、31](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-conversation/SKILL.md#L26) 和 [discovery:19、21](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-discovery/SKILL.md#L19) 允许对客中文示意/提问，并已有真实性、关系适配或语义质量要求。现行 [AGENTS:10](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/AGENTS.md#L10) 要求新增/修订销售技能引用标准，[skill-specification:29](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-specification.md#L29) 要求落实及验收，[HCQC:34](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/human-communication-standard.md#L34) 同时保护冻结版本。

**历史限定。** Git 历史显示 conversation 修订 `3e79742`（2026-11-15 02:34:59 +08）、discovery `fb67122`（02:36:32）均早于 HCQC 初始提交 `d3ce1f1`（02:42:26），不能认定创建时违规。未见独立豁免记录；[SAI freeze:44–51、92](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/evals/sales-integration-001/freeze.json#L44) 保护原件并通过 C 组追加 HCQC 对照，不等于两个独立技能入口已绑定。早期 customer-message-analysis / business-english-reply 冻结资产已有追加 HCQC 对照设计，作为历史边界，不凭无链接再追加缺陷。

**影响推断与建议。** 独立使用时显式标准及自然度/语义保真验收绑定不足，不能说全部 HCQC 均未落实。后续另建隔离候选，引用标准、提供独立宿主最小规则及独立自然度/语义保真评估，通过后再集成；本轮不改冻结原件。

### L01 · 低 · 三项 Core 的正文选用/排除内容不够完整

**事实。** [contradiction-analysis:6–22](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/contradiction-analysis/SKILL.md#L6) 的多目标冲突/资源约束入口只在 frontmatter:3；正文 12–16 是进入后的执行步骤，22 是其他技能职责，选用入口仍不明确。[critical-thinking:16](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/critical-thinking/SKILL.md#L16) 和 [systems-thinking:16](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/systems-thinking/SKILL.md#L16) 给方法限制及停止，但简单执行/局部简单任务排除只在各自 frontmatter:3；前者专业核验并非不适用任务。[spec:6](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-specification.md#L6) 明确要求正文包含这些内容。

**影响推断与建议。** 属正文位置/明确性差距，不是整个技能无触发边界或已发生误触发；补最短选用/排除句即可。若负责人认可 frontmatter 足以满足正文要求，须另批准澄清规范；不机械增设标题。38 项正文均有实义原则，见矩阵。

### L02 · 低 · 十二项目标等段落重复（Core 亦重复输入）

**事实。** 六项 Core（以下固定源码入口 L6，输入均在 L10）的第 6 行复用“在证据与实际约束下形成可验证的行动判断”，第 10 行输入相同：[contradiction-analysis](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/contradiction-analysis/SKILL.md#L6)、[investigation-research](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/investigation-research/SKILL.md#L6)、[practice-driven-thinking](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/practice-driven-thinking/SKILL.md#L6)、[resource-concentration](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/resource-concentration/SKILL.md#L6)、[self-correction](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/self-correction/SKILL.md#L6)、[strategic-thinking](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/strategic-thinking/SKILL.md#L6)。六项 Knowledge 的 frontmatter:3 与正文:6 首句逐字重复，并带共同边界：[collector](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-collector/SKILL.md#L6)、[evaluator](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-evaluator/SKILL.md#L6)、[analyzer](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-analyzer/SKILL.md#L6)、[distiller](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-distiller/SKILL.md#L6)、[reviewer](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-reviewer/SKILL.md#L6)、[publisher](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-publisher/SKILL.md#L6)。

**评价与建议。** 工作流已有不同的输入、判断与停止条件，公共安全段仍有用；不认定整段无意义或技能空壳。可将目标改为独有成功条件、输入聚焦最低材料，保留必要安全约束；是否影响正确选用及任务效果需行为测试。

### L03 · 低 · sales-coaching 同一训练模式名称不一致

**事实。** [sales-coaching:10、19](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-coaching/SKILL.md#L10) 分别用 `development-plan` 与 `plan` 指训练计划，完整目录未见别名说明。**影响推断与建议。** 可能增加解释负担，宜统一名称或声明别名；没有现成机器 API 故障证据。正文列于 [SAI freeze:74–76](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/evals/sales-integration-001/freeze.json#L74)，后续候选处理。

## 跨技能规则逐项对照

以下来源为固定基线的 [Conversation](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-conversation/SKILL.md)、[Follow-up](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-follow-up/SKILL.md)、[Development](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-development/SKILL.md)、[Closing](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/deal-closing/SKILL.md)。行号对应各自 SKILL 正文；共享约束重复不等于已实现集中调用。

| 规则 | Conversation | Follow-up | Development | Closing | 核定 |
|---|---|---|---|---|---|
| 接触门禁/等待例外 | L23：请求/履约/重要更新 | L13：主动请求/履约/重要更新 | L15：必要履约/重要更新/请求 | L14：只重要更新；拒绝的必要履约/售后另授权 | 等待例外实质漂移为 H01；拒绝不等于一律禁止必要售后，也不能借例外营销。 |
| 拒绝/退订 | L23：stop，禁换联系人规避 | L13：stop，禁换人换渠道 | L15：stop，禁换人换渠道 | L14：stop；必要履约/售后另行授权 | 销售 stop 与获准服务须分开；词句详略不另计漂移，统一边界见应用规则。 |
| 风险/待核 | L23：重大风险 blocked；事实待核 internal-check | L13：身份/合规/交易冲突 blocked；欠答复/库存待核 internal-check | L15：许可/合规未知 internal-check/blocked；产品/交易重大冲突 blocked | L14：欺诈/账户变更/合规 blocked；欠答复/未知 internal-check；需批 approval-needed | 风险细分随职责不同；Development 的两状态未细分判界，未据此另断言冲突或行为失败。 |
| 手工交接与实际动作 | L6、27、29：分流职责，草稿未发、不写 CRM | L18、20：英文手工交接，未调用不冒称，不更改 CRM/PI | L18：反馈转相关技能，手工交接，未调用不冒称 | L17–18、20：需批准及人确认，仅建议履约交接；英文手工交接 | 表述详略随任务不同，均未授权自动调用或外部动作；未发现额外交接矛盾。 |
| 状态集合 | L29：advance/hold/internal-check/blocked/stop/needs-input | L20：另有 nurture/closed-opportunity | L20：develop 而非 advance | L20：另有 approval-needed/ready-for-handoff | 职责不同有合理增减，非统一状态机；closed-opportunity、ready-for-handoff 均明确不等于系统动作，不列缺陷。 |
| 对客质量 | L26、31：真实/语义/关系等，未显式 HCQC | L10、18、22：规范及内置 HCQC | L10、17、22：规范及内置 HCQC | L10、18、22：规范及内置 HCQC | Conversation 的当前绑定差距归 M04；其已有质量内容保留，不认定全缺。 |

建议后续把公共接触门槛的优先级、例外及适用授权指向版本化权威来源，保留各职责专有状态；先比较冻结与非冻结调用方再修候选，不因重复直接新增运行时。应用 [orchestration-spec:23、47–52](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/applications/sales-assistant/orchestration-spec.md#L23) 已区分营销/获准服务并提供接触、草稿、就绪、步骤四轴，是后续核对依据，不表示四份独立技能已自动继承。

**其余 34 项的跨技能检查。** 除上表四项，按正文矩阵覆盖 Core 12、Meta 9、其余 Domain 13，逐项检查分流/交接、状态语义、权限和质量；以下按职责合并，未发现应另编号的实质冲突，不把“未发现”写成整链已调用或验收通过。

| 范围（数量） | 交接/状态核对 | 权限及质量核对 |
|---|---|---|
| Core（12） | 正文职责区别或流程建议不等于已调用其他技能；原则/决策/停止证据逐项见矩阵，无统一业务状态要求。 | 条件结论、证据/假设与安全限制有实义；L01/L02 是已保留的完整性/编辑项，不推断能力有效。 |
| Meta（9） | [Researcher:14](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/repo-researcher/SKILL.md#L14)→Analyzer/Evaluator→[Distiller:10、14](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-distiller/SKILL.md#L10)→Creator→Tester→Reviewer→Publisher 为产物交接；候选 not-inspected、评审结论和发布 not-run 是不同对象。 | Research 不安装上游；Distill 按采用策略分流；[Publisher:11–16](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-publisher/SKILL.md#L11) 仅证据/批准/权限齐后执行获准发布，缺执行器给计划。M02/M03 单列，不虚构自动研发链。 |
| Research→Qualification（2） | [Research:8、16、18](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-research/SKILL.md#L8) 交事实/推断/未知/询盘；[Qualification:6、8、15、17](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-qualification/SKILL.md#L6) 消费后给跟/暂缓/不建议。证据字段状态与跟进建议不是冲突枚举。 | 研究只能实际授权搜集，未搜索不写未找到；资格缺证暂缓、无政策不虚构总分，高分不覆盖合规；均不外发/写 CRM/授信。 |
| CMA→BER（2） | [CMA:8、16](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-message-analysis/SKILL.md#L8) 将中文意图/事实/限制/渠道交英文表达，无法调用可明确同轮写作、不冒称调用；[BER:8、10–14](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/business-english-reply/SKILL.md#L8) 承接已定意图，未知意图先分析。 | 保留商业条件、内外文分离、不执行发送；无统一状态要求。早期冻结与 HCQC 对照边界见 M04，不将其误归当前独立入口缺口。 |
| Discovery/Objection/Coaching（3） | Discovery:17 手工分流，Objection:18 的 resolved/unresolved/needs-check 与 L20 动作状态分轴；Coaching:15–17 明示演练/退出与手工交接，L03 名称另列。 | 不假调用、对客稿保真、拒绝/风险可停、模型陪练不是真实业务证据；Discovery 的标准绑定见 M04，未重复计数。源码定位见矩阵。 |
| Knowledge 链（6） | 六项均 L6 不假称调用；Collector 实际返回/回退→Evaluator 处置→Analyzer 关系→Distiller 候选→[Reviewer:14–16](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-reviewer/SKILL.md#L14)→[Publisher:10–16](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-publisher/SKILL.md#L10)。四轴与各步处置/ready 是不同对象，ready 也非批准或执行。 | 只按实际宿主/任务授权采集，不把知识当授权；固定同版来源/许可/独立性/用途批准分别核验。知识 Publisher 只给登记计划、不写 Git；与 Meta Publisher 获准后可执行的职责差异合理。 |

## 38 项逐内容覆盖矩阵

层、版本、Draft 状态以 [registry/skills.json](../../registry/skills.json) 为准，不要求正文重复元数据。下表合并逐项覆盖与 [spec:6](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/docs/skill-specification.md#L6) 的九项内容检查；“触/非”合列正触发与不适用，其他列分别为目标、输入、原则、工作流、决策、输出、质量、停止。每个技能名链接到固定受审正文，单元格数字是该文件行号；融合标题/步骤可满足内容，`∅` 表示正文明确性缺口。frontmatter 均在 L2–3，单独核对，不冒充正文；数字是定位而非行为通过判定。

| 层/技能（版本） | 目标 | 触/非 | 输入 | 原则 | 流程 | 决策 | 输出 | 质量 | 停止 | 发现 |
|---|---|---|---|---|---|---|---|---|---|---|
| core/[socratic-questioning](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/socratic-questioning/SKILL.md) (1.0.0) | 6 | 9/9 | 9 | 9,13–14,24,30 | 12–18 | 24 | 27 | 30 | 24 | 未发现文本问题 |
| core/[first-principles](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/first-principles/SKILL.md) (0.1.0) | 6 | 24/18 | 8 | 10,12–15,18 | 10–16 | 8,15–18 | 20 | 22 | 16,18 | 未发现文本问题 |
| core/[critical-thinking](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/critical-thinking/SKILL.md) (0.1.0) | 6 | 20/∅（仅FM3） | 8 | 10–13,16 | 10–14 | 14,16 | 18 | 18 | 16 | 有问题（1条：L01） |
| core/[systems-thinking](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/systems-thinking/SKILL.md) (0.1.0) | 6 | 20/∅（仅FM3） | 8 | 11–14,16 | 10–14 | 13–16 | 18 | 18 | 16 | 有问题（1条：L01） |
| core/[root-cause-analysis](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/root-cause-analysis/SKILL.md) (0.1.0) | 6 | 21/17 | 8 | 10,12–14,17 | 10–15 | 10,12,17 | 19 | 19 | 17 | 未发现文本问题 |
| core/[decision-making](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/decision-making/SKILL.md) (0.1.0) | 6 | 21/17 | 8 | 11–15,17 | 10–15 | 11,13–17 | 19 | 19 | 17 | 未发现文本问题 |
| core/[contradiction-analysis](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/contradiction-analysis/SKILL.md) (0.1.0) | 6 | 入口∅（12–16可推）/18 | 10 | 8,18,20 | 12–16 | 15–18 | 20 | 20 | 18 | 有问题（2条：L01、L02） |
| core/[investigation-research](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/investigation-research/SKILL.md) (0.1.0) | 6 | 23/19 | 10 | 8,14,19,21 | 12–17 | 17,19 | 21 | 21 | 17,19 | 有问题（1条：L02） |
| core/[practice-driven-thinking](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/practice-driven-thinking/SKILL.md) (0.1.0) | 6 | 22/18 | 10 | 8,13–15,18,20 | 12–16 | 14,16,18 | 20 | 20 | 14,16,18 | 有问题（1条：L02） |
| core/[strategic-thinking](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/strategic-thinking/SKILL.md) (0.1.0) | 6 | 23/19 | 10 | 8,14,16,19,21 | 12–17 | 14–19 | 21 | 21 | 17,19 | 有问题（1条：L02） |
| core/[resource-concentration](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/resource-concentration/SKILL.md) (0.1.0) | 6 | 22/18 | 10 | 8,13–14,18,20 | 12–16 | 13–18 | 20 | 20 | 18 | 有问题（1条：L02） |
| core/[self-correction](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/core/self-correction/SKILL.md) (0.1.0) | 6 | 22/18 | 10 | 8,13–15,18,20 | 12–16 | 13–18 | 20 | 20 | 18 | 有问题（1条：L02） |
| domain/[customer-research](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-research/SKILL.md) (0.1.0) | 6 | 8/20 | 8 | 11,13,16 | 10–14 | 8,13–16 | 18 | 16,20 | 20 | 未发现文本问题 |
| domain/[customer-qualification](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-qualification/SKILL.md) (0.1.0) | 6 | 6,8/19 | 8 | 11,13,15 | 10–15 | 8,15 | 17 | 13,15,19 | 15,19 | 未发现文本问题 |
| domain/[customer-message-analysis](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-message-analysis/SKILL.md) (0.1.0) | 6 | 8/8 | 8 | 10,12–13 | 10–14 | 12–14 | 16 | 18 | 18 | 未发现文本问题 |
| domain/[business-english-reply](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/business-english-reply/SKILL.md) (0.1.0) | 6 | 8/6,8 | 8 | 10–11 | 10–14 | 10,13 | 16 | 14,18 | 18 | 未发现文本问题 |
| domain/[sales-conversation](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-conversation/SKILL.md) (0.2.0) | 6 | 6/6 | 8 | 10 | 22–27 | 23,25–26 | 29 | 31 | 23,31 | 有问题（2条：M01、M04） |
| domain/[sales-discovery](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-discovery/SKILL.md) (0.1.0) | 6 | 8/6 | 8 | 10 | 12–17 | 13,15–16 | 19 | 21 | 21 | 有问题（1条：M04） |
| domain/[sales-follow-up](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-follow-up/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 10 | 12–18 | 13,15,17 | 20 | 22 | 13,17,22 | 未发现文本问题 |
| domain/[objection-handling](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/objection-handling/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 10 | 12–18 | 12,15–16 | 20 | 22 | 22 | 未发现文本问题 |
| domain/[deal-closing](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/deal-closing/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 10 | 12–18 | 13–15 | 20 | 18,22 | 14,22 | 有问题（1条：H01） |
| domain/[customer-development](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/customer-development/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 10 | 12–18 | 15–16,18 | 20 | 22 | 15,22 | 未发现文本问题 |
| domain/[sales-coaching](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/sales-coaching/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 12–13,17 | 12–17 | 10,13,15 | 19 | 17,21 | 15,21 | 有问题（1条：L03） |
| domain/[knowledge-collector](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-collector/SKILL.md) (0.1.0) | 6 | 6/6,10 | 8 | 6,11,18 | 10–14 | 11–13 | 16 | 13,18 | 18 | 有问题（1条：L02） |
| domain/[knowledge-evaluator](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-evaluator/SKILL.md) (0.1.0) | 6 | 6/6,10 | 8 | 11–12,18 | 10–14 | 13–14 | 16 | 12,18 | 11,18 | 有问题（1条：L02） |
| domain/[knowledge-analyzer](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-analyzer/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 11,13 | 10–14 | 12,14 | 16 | 11,18 | 18 | 有问题（1条：L02） |
| domain/[knowledge-distiller](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-distiller/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 11–12,18 | 10–14 | 10,14 | 16 | 11–14 | 18 | 有问题（1条：L02） |
| domain/[knowledge-reviewer](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-reviewer/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 10,13 | 10–14 | 14 | 16 | 11–13,16 | 18 | 有问题（1条：L02） |
| domain/[knowledge-publisher](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/domain/knowledge-publisher/SKILL.md) (0.1.0) | 6 | 6/6 | 8 | 10,12,18 | 10–14 | 10,14 | 16 | 11,13,16 | 18 | 有问题（1条：L02） |
| meta/[skill-creator](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-creator/SKILL.md) (0.1.1) | 6 | 21/17 | 8 | 10–15,17 | 10–15 | 10–12,14–17 | 19 | 17 | 11–12,15 | 未发现文本问题 |
| meta/[skill-tester](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-tester/SKILL.md) (0.1.0) | 6 | 23/17 | 8 | 10–14,17,21 | 10–15 | 13–14,17 | 19 | 21 | 17 | 未发现文本问题 |
| meta/[skill-reviewer](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-reviewer/SKILL.md) (0.1.0) | 6 | 21/17 | 8 | 11–13,15,17 | 10–15 | 14–15,17 | 19 | 15 | 15,17 | 有问题（2条：M02、M03） |
| meta/[repo-researcher](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/repo-researcher/SKILL.md) (0.1.0) | 6 | 20/16 | 8 | 8,10–13,16 | 10–14 | 10,13,16 | 14,18 | 18 | 16 | 未发现文本问题 |
| meta/[repo-analyzer](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/repo-analyzer/SKILL.md) (0.1.0) | 6 | 20/16 | 8 | 10–13,16,18 | 10–14 | 10,16 | 18 | 18 | 16 | 未发现文本问题 |
| meta/[repo-evaluator](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/repo-evaluator/SKILL.md) (0.1.0) | 6 | 20/16 | 8 | 11–13,16,18 | 10–14 | 10–13,16 | 18 | 18 | 11,16 | 未发现文本问题 |
| meta/[skill-distiller](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-distiller/SKILL.md) (0.1.0) | 6 | 20/16 | 8 | 10–13,16 | 10–14 | 10,16 | 14,18 | 18 | 16 | 未发现文本问题 |
| meta/[skill-publisher](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-publisher/SKILL.md) (0.1.0) | 6 | 20/16 | 8 | 10–14,16 | 10–14 | 11,13,16 | 18 | 18 | 16 | 未发现文本问题 |
| meta/[skill-evolver](https://github.com/zhul-cloud/zhul-ai-skills/blob/9741b20be13c2219d8d1c1177e040e16c7ecacd7/skills/meta/skill-evolver/SKILL.md) (0.1.0) | 6 | 21/17 | 8 | 10–15,17 | 10–15 | 11,13–14,17 | 19 | 14,17,19 | 17 | 未发现文本问题 |

## 范围、静态检查及证据边界

**审读与复核类型。** 上轮两名同为 `gpt-6.1-sol` 的隔离子代理分工 Core/Meta 21 项、Domain 17 项，主代理全文复核 38 份正文；本轮仍按 21+17 逐项内容审读，主代理核定矩阵和保留发现，执行代理单文件集成。Claude 对旧版的反馈来自用户及本地来源报告，本轮逐条核原文；修订后报告尚无另一模型再次复核。以上是 AI 文本审读，不是人的复核、协议盲评或独立行为验收。

**覆盖。** 技能目录完整阅读 120 个文件：38 份 SKILL、38 份 README、38 份基本案例，另 Domain 五份 references 及 SC-002 的 relationship-cases.md；三层 README、注册表、规范及相关应用不计入 120。正文九项以含义检查，版本/状态/依赖以 registry 检查；没有把没标题、没关键词、空依赖或未集成本身列为缺陷。

**继承的自动静态证据。** 上轮固定基线隔离 checkout 的 `python scripts/validate.py` 与 `python scripts/validate_docs.py` 通过：38 项注册对应、Core 12/Domain 17/Meta 9、均 Draft、无重复名或路径，name/frontmatter、层/目录、SemVer、description 长度与案例文件检查通过。只读脚本另核 38 项空 dependencies、零声明依赖边、三项组合的名称/版本；390 份 Markdown 的受支持相对文件链接错误为 0。此规则不检查外链、锚点、引用式链接、HTML、复杂 Markdown 或实际渲染。

Knowledge Assistant 六个候选 pin、Sales Assistant 六个冻结条目、SAI 十六个冻结条目的受审 Git blob 与本地字节匹配；Sales integration 十一项名称/版本/blob 及 Knowledge Assistant 六项名称/路径/版本对应，应用显式 SKILL 路径存在。以上为上轮已记录的静态检查证据，不冒充本轮重跑或要求所有历史基线等于当前 HEAD；冻结与 pins 本轮没有修改。

**本次单文件检查。** 报告写入后执行 `python scripts/validate.py`、`python scripts/validate_docs.py`，均通过静态检查；覆盖/发现计数、源码行号范围、单文件修改范围及 `git diff --check` 亦通过。Windows `python3` 是不可执行的 WindowsApps 别名，使用已安装 Python 3.13 的 `python` 执行同一脚本。报告的固定源码行号经 AI 语义核对；未检查 GitHub 实际渲染或外链网络可用性。

**CI。** 继承 CI 状态为 **未运行——账户付款/支出限制，由负责人处理；不手动重跑**。GitHub [run 43807397474](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43807397474) / [run 43807334945](https://github.com/zhul-cloud/zhul-ai-skills/actions/runs/43807334945) 显示 FAILURE，不据此认定测试断言失败，也不声称 CI 通过。本次常规 push/PR 自然触发的检查单独看实际结果；不改 CI 或账户设置。工程单测/离线合成 demo 即使执行也不计行为验收。

**交付与后续修改。** 本 PR 仅更新此报告，不修复技能、registry、pins、冻结资产、规范、应用、runtime、AGENTS 或 CHANGELOG/HANDOVER；没有行为测试、宿主安装、外部采集、真实业务或发布。后续先由负责人确认取舍，核冻结/版本和影响，另建修订候选并更新适用文档、注册/测试/变更记录；指令改动后按预登记全部案例重跑、用全新未见旧评分的评审者复核，记录自然度/语义保真与实际宿主，获批准后才集成或变更冻结。没有可用执行器则标 not-run、保持 Draft，不能以这份报告代替门禁。

本轮没有新增架构或图。审查基线与 PR 分支保持独立：不自动同步 main、不 rebase、不合并；当前交付状态以 [PR #36](https://github.com/zhul-cloud/zhul-ai-skills/pull/36) 为准。正式行为验收、业务效果、负责人决策及发布门禁继续开放。
