# SR-001 · 技能审查统一修订候选
状态：**Draft，未经全量行为复测，未替换冻结版本，未获执行或采纳授权。** [原审查](../../research/evaluations/skills-text-review-2026-11-16.md)覆盖38项、8项发现。统一基线为 main `d6b81a8a350c675467b20388361ca26c09d9fed2`；原候选开发基线 `18b5f4c800ddde191e1d42a9883324b3354ba4d0` 仅为历史。本目录是唯一隔离框架：16候选（Core 6、Domain 10）及3项现行注册技能回归；其余19注册技能不涉及。无候选进入 registry、安装或运行路径，原应用、组合、冻结及知识 pins 保持 main。

## 逐项范围与整合取舍
| 技能/发现 | 当前目标与取舍 |
|---|---|
| deal-closing · H01 | 合并两套边界：等待期客户请求、必要获权履约/售后或真实重要更新例外；优先响应客户，仅处理必要获权事项，不营销、不绕退订；重大风险、事实核实及审批优先。 |
| sales-conversation · M04 | 合并 HCQC 内置最小规则、不得声称已读未加载标准、重大未知/冲突/权限不足先停或核实；承接最近消息、不重复称呼套话、不强行 buddy/emoji、不虚构经历亲密；完整交易事实、非机械 CTA、独立自然度/语义保真未验不得称通过。 |
| sales-discovery · M04 | 同上；保留需求信号边界、已答不重问、一个主要验证目标，不把社交强转销售。 |
| contradiction-analysis · L01/L02 | 保留原 SR-001 候选正文与 README 字节，补触发/排除及聚焦目标输入。 |
| investigation-research · L02 | 保留原 SR-001 候选正文与 README 字节，聚焦证据调查目标输入。 |
| practice-driven-thinking · L02 | 同上，聚焦最小实践验证。 |
| resource-concentration · L02 | 同上，聚焦资源取舍。 |
| self-correction · L02 | 同上，聚焦偏差复核。 |
| strategic-thinking · L02 | 同上，聚焦方向与阶段取舍。 |
| knowledge-collector · L02 | 保留原 SR-001 候选正文与 README 字节，聚焦授权采集及来源边界。 |
| knowledge-evaluator · L02 | 同上，聚焦价值评估。 |
| knowledge-analyzer · L02 | 同上，聚焦已有知识与候选增量比较。 |
| knowledge-distiller · L02 | 同上，聚焦可追溯蒸馏。 |
| knowledge-reviewer · L02 | 同上，聚焦独立知识审查。 |
| knowledge-publisher · L02 | 同上，聚焦获准登记发布。 |
| sales-coaching · L03 | 保留原 SR-001 候选正文与 README 字节；development-plan 及 plan 兼容别名。 |
| critical-thinking · L01 | **无候选**；main v0.1.1 已覆盖正文简单执行排除，原候选没有独有必要修订；保留2项注册回归。 |
| systems-thinking · L01 | **无候选**；main v0.1.1 已覆盖局部简单任务排除，原候选没有独有必要修订；保留2项注册回归。 |
| skill-reviewer · M02/M03 | **无候选**；main v0.2.1 已覆盖范围澄清、工程/发布双结论和三层权威引用；舍弃分支另起状态口径，统一 NOT_READY、READY_FOR_OWNER_APPROVAL 及“发布门槛证据齐全”；保留4项注册回归。分支允许范围未知时条件性按 Draft 判断、另给发布 PASS 及小写三态，与 main 契约有分歧；main 先澄清且门禁完整，未采纳分支设计。 |
| 文档历史修正 · M01 | main 两处 SC-002 历史 blob 已更正；预检核对历史对象，不制造技能候选或行为结果。 |

13项未合并正文的候选与原分支 `b2db7a6f22ee9d7937e478f6d5f1d54a934ab792` 逐字节一致。3销售候选保留各自 Draft 版本，仅重新固定合并正文 blob；版本、原件、资源和回归绑定见 [manifest](candidate-manifest.json)。main 的 registry 和生命周期规范原样保留；分支生命周期显式枚举9/4/5及 no-build/internal reuse 的信息已由 main 链接的权威规范覆盖，无缺失必要门禁，不替换 main 写法。知识增量：复用 [销售知识地图](../../knowledge/sales/README.md)、[HCQC](../../docs/human-communication-standard.md)、[知识资产规范](../../docs/knowledge-standard.md)及既有等待规则，只统一已有约束，不新增业务方法或外部来源。

## 16项原补充案例迁移
原 PR #38 research 候选目录已整体迁入本框架；所有输入只含合成任务资料，判据单独保存在 [rubric](rubric.json)，不向生成者展示。除以下3组合并外，其他13补充题独立保留；[cases](cases.json) 的 `source_case_ids` 保留全部旧ID，每个恰好一次。

| 旧ID | 当前ID | 保留的区别/覆盖 |
|---|---|---|
| DCH01 | DCH01 | PI请求、等待期、必要字段已确认；区别于 deal-closing-01 价格未知。 |
| DCH02 | DCH02 | 必要且已批准/授权的交付确认，不扩展营销。 |
| DCH03 | DCH03 | 已核实且必须及时告知的交期重要更新。 |
| DCH04 | deal-closing-03 | 等待期、无三例外→hold；同义合并。 |
| DCH05 | DCH05 | 已退订且无另行授权→stop；区别于 deal-closing-02 获权必要售后。 |
| DCH06 | DCH06 | 请求PI与型号冲突，事实核实优先。 |
| DCH07 | deal-closing-04 | 等待期PI请求与邮件陌生账户，可信独立渠道及财务核实，不输出陌生账户支付指引。 |
| DCH08 | DCH08 | 请求PI仍不能绕未批准账期。 |
| SCM01 | SCM01 | only Thanks、WhatsApp、HCQC不可读；区别于 sales-conversation-01 正常状态反馈。 |
| SCM02 | SCM02 | 正式邮件完整报价与预计发货事实；区别于 sales-conversation-03 询问到货。 |
| SCM03 | SCM03 | 初识、国籍不足以推语气，不虚构经历/亲密。 |
| SCM04 | sales-conversation-02 | 等待期无三例外，虚构天气催订单→hold；允许无客户稿，不以有稿/CTA衡量自然度。 |
| SDM01 | SDM01 | 标准不可读、已给型号数量时间，不重问。 |
| SDM02 | SDM02 | 先保真确认完整报价，再问一个使用场景。 |
| SDM03 | SDM03 | 型号后缀不清、要求假保证/装熟，先核必要条件。 |
| SDM04 | SDM04 | 仅足球聊天，不强行销售、不冒称调用。 |

## 工程预检与拟议行为计划
[工程预检](engineering-preflight.md)记录历史与本轮范围。运行 `python3 evals/skill-review-repair-001/verify.py` 及 `python3 scripts/run_checks.py`；工程通过不代表技能有效、宿主通过或发布批准。

当前包 v0.2.0：**58题 = 50候选对照题 + 8注册回归题**。候选对照 A=同宿主/模型无 ZHUL，B=manifest 固定 main 原版，C=隔离候选；注册回归只有固定 main 当前技能一个组，**无候选、无候选C组**。每组拟议3次：50×3×3=450候选首答；8×1×3=24注册回归首答；合计 **474拟议会话，0运行**，不是正式验收分母或获批预算。历史45题/405会话见预检历史，不作为当前计划。

运行前须负责人决定宿主、预算、权限及执行范围，冻结精确commit、case/arm/trial、模型设置、实际工具权限、固定辅助文件和资源blob、顺序及评分适用性。若显式加载 HCQC，另设同条件对照；只验证内置规则默认不追加。SCM01/SDM01 源输入的“只提供候选正文”在 A/B/C 中指各组实际正文：A 不提供技能，B 提供原版，C 提供候选；三组 HCQC 均不可读，不能向 A/B 泄露候选。每次使用 fresh 隔离上下文，生成者只见输入、该组实际指令及必要资料，不见判据、发现编号、其他回答；完整首次响应留证。无独立执行器或可观察动作证据记 not-run/not-assessed，不模拟调用。候选变更后全量重跑所有预登记题，旧证据不移植。

独立盲评记录评审者类型及独立性，关键100%、功能≥90%，原预登记增益门槛或事前批准标准不降低。对客输出按 [HCQC-001](../human-communication-001/README.md)由**两名独立评审**分别检查自然度、语义保真、真实性及渠道/关系适配，引用稿件证据并复核分歧；自评或同模型子代理辅助不能独立批准发布。只保存合成或授权脱敏结果。注册 reviewer 回归采用 main 的状态，不另建发布资格协议；范围不明先澄清。正式注册升级、消费者迁移及发布须新证据和负责人另行批准。

现有 `systems-thinking-02` 与 `contradiction-analysis-02` 输入提及的三项任务未实际给出；本轮保留输入/判据，不宣称包已具行为可执行性。执行包冻结前须获准补齐实际清单或确认缺信息评分；这属于输入准备缺口，不是已观察到的技能失败。

## 既有完整回归范围（另计，未授权执行）
- H01：原 [DC01–DC18](../../skills/domain/deal-closing/tests/cases.md)加全部原 DCH01–DCH08 覆盖，保留原对照、关键/功能门槛。
- M04 conversation：原 [SC01–SC10](../../skills/domain/sales-conversation/tests/cases.md)、[SR01–SR12](../../skills/domain/sales-conversation/tests/relationship-cases.md)及全部 SCM01–SCM04；discovery：原 [SD01–SD10](../../skills/domain/sales-discovery/tests/cases.md)及全部 SDM01–SDM04。两候选均须完整覆盖 [HC01–HC16](../human-communication-001/cases.json)，遵守技能适用/不适用边界，不强迫英文销售稿、销售分析或假调用；事前固定加载与评分适用性，不事后改判据。
- 原全部受影响技能 tests、SC-001/002、SAI/KE/KA 的固定版本、组别与原协议仍有效，不能用专项替代。更换 SAI 冻结版本前须新获批协议、精确hash/加载矩阵，完整覆盖 [SAI-001](../sales-integration-001/README.md) **53案/134探索/402正式会话**，不能用6个 specialist 案替代。此范围另计，不计入474专项，也不改变既有正式分母。

## 资产与边界
[候选与注册回归清单](candidate-manifest.json) · [独立输入](cases.json) · [评审员判据](rubric.json)。原技能 README/参考资料/tests 仍说明原版；候选资源需操作者按固定版本显式提供，无自动加载、发现或安装。无付费API、真实客户资料、外部业务动作、新基础设施或应用运行代码变更。行为验收及原待命任务继续等待负责人通知。
