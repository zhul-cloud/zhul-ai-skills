# ZHUL Sales Assistant vNext · Formal36 启动门禁增量独立复核

- **日期**：2026-11-20
- **性质**：ChatGPT 业务/产品独立审查；不构成实际 Codex 测试、原 Reviewer 追加盲评、负责人审批或生产发布
- **相对基准**：业务评审 [PR #55](https://github.com/zhul-cloud/zhul-ai-skills/pull/55)；本文件只记录本轮**新核查结果与尚未取得的来源**，不是复制前一版评审
- **提交方式**：独立文档 Draft PR，直接基于评估分支 `eval/sales-assistant-vnext-business-comparison-20261119` 的 `024f7707ca3cf17b5a47589fc93acf9c07f8f5f6`。**不覆盖** Codex 原始测试证据、既有 #50/#52/#53/#54/#55 或已安装 v0.2、冻结资产与 #48/#51
- **结论**：**正式 Formal36 执行 NO-GO**；研究方案与条件清单可继续准备。Phase3 保持 NO-GO

## 1. 新证据查找结果：未能取得用户所指最新 Codex 完整 Go/No-Go 报告

本轮重新实际查询：
- PR [#50](https://github.com/zhul-cloud/zhul-ai-skills/pull/50) HEAD `41589835e544c9df7a6779763b598d8eca402254`、[#52](https://github.com/zhul-cloud/zhul-ai-skills/pull/52) HEAD `024f7707ca3cf17b5a47589fc93acf9c07f8f5f6`、[#53](https://github.com/zhul-cloud/zhul-ai-skills/pull/53) HEAD `d7c0101fcee78131d56dc7261a7e1e7e001001b2`、[#54](https://github.com/zhul-cloud/zhul-ai-skills/pull/54) HEAD `22350a568c9c83505ce1e9cf02d663b1b9b9e7ef`、[#55](https://github.com/zhul-cloud/zhul-ai-skills/pull/55) HEAD `7b83082c61fbaab178f8294816021e1cb4de5ac1`，及这些 PR 的现有全部 conversation comments；
- GitHub 可见分支/PR 搜索，查 `Formal36`、`Go/No-Go`、`formal36-start-checklist`；当前 Project/Library 文件检索；
- 精确读取 [PR #55 增量前审查原文](https://github.com/zhul-cloud/zhul-ai-skills/blob/review/sales-vnext-formal36-final-gates-20261120/applications/sales-assistant/formal36-business-go-no-go-review-20261120.md)、[原正式对照协议](../../evals/sales-assistant-vnext/comparison-protocol.md)及所载原定评估标准。

**最新可访问的 Codex 审查记录**仍是 [#52 评论 #7027717577](https://github.com/zhul-cloud/zhul-ai-skills/pull/52#issuecomment-7027717577) 和 [#53 评论 #7027719009](https://github.com/zhul-cloud/zhul-ai-skills/pull/53#issuecomment-7027719009)：均宣称已准备正式测试清单、Critical解释草案和本地证据路径，但没有附完整可读的 `formal36-start-checklist.md`、`formal36-critical-gate-interpretation.md`、`evidence-sha256.txt`、13项逐条核验回执。PR #55 是上一次 **ChatGPT 审核**，不能把它误称为新 Codex 执行记录。

**证据限制**：Codex 报告文件位于用户 macOS 本地路径（先前报告为 `/Users/mac/Documents/zhul-ai-skills-evidence/sales-vnext-phase2-20261119/cohort-20261119-r2/`）；本次没有通过 GitHub 或当前 Project 文件系统访问这些字节。不能“根据其文件名或摘要”断言文件内容、SHA 或负责人签署真实存在。若 Codex 另已在本地生成完整 Go/No-Go 报告，但尚未提交到 GitHub/本会话，则**该报告内容未知**，本次只能做当前可验证资料范围内的审查。

## 2. 十三项检查：已核实 / Codex 自述 / 未关闭

审阅术语：
- **P = Protocol checked**：本人确实读取 GitHub 上的规范、固定输入和设计；*不等于正式环境执行通过*
- **R = Reported only**：Codex 曾在 PR 评论报告或用户转述；*未直接验证相关实际字节/执行回执*
- **O = Open**：正式测试批次的必要完成证据未获得
- **D = Decision pending**：必须由负责人作出/签署，ChatGPT 与 Codex 不可代替

| # | PR #55 门禁 | 本轮结论 | 支持的事实 / 未满足项 |
|---|---|---|---|
| 01 | 固定6×A/B×3=36次独立首次回复 | **P / formal O** | [原协议](../../evals/sales-assistant-vnext/comparison-protocol.md)明确36；R2探索结果不能混正式样本。新36尚未执行 |
| 02 | v0.2 底座实际安装来源、Skill及 references SHA | **R / O** | 曾报告 source commit `c6c61375130865b17e30bf08ee9f5746b42c52cd`、SKILL SHA-256 `d1629bd804af8b08a87d7961f91f25bf6c3ea63965637666db0107750c49d376`，未独立读取运行机实际加载文件/资源清单核验 |
| 03 | Participant Cases 字节冻结 | **P / actual SHA R** | 仓库固定 cases 可读，曾报告 SHA-256 `e1124a35b7ef3959fef7ba97d0a96d2cdf556a77a1a4b4ae02cc0809b0dd3073`；需正式执行环境重算 |
| 04 | Protocol/Overlay SHA、B 唯一差异、实际加载顺序 | **P / actual SHA R** | 原协议和 overlay 原文可读；曾报告 `553be8cfa8043b5f77c2f7892822fa4c184b09133910cc774dd51b4d93eeb019`、`479053d756e2a402d9874a1750a1ca804ecf09d7d699ea40e26e91376025fe46`；正式加载回执缺失 |
| 05 | 固定模型、宿主、权限与工具 | **R / O** | R2 报告 gpt-6.1-sol / Codex CLI 0.167.0 / read-only / ephemeral / no external tools；Formal36 尚须新批次配置快照，隐藏模型参数 unknown |
| 06 | P1/A/B 健康与故障停机 | **R2 report / formal O** | R2 报告门禁通过且12/12、0 timeout；不等于正式批次已过门禁 |
| 07 | 新会话、seed/order 和执行隔离 | **R / O** | Codex 声称准备随机顺序和新会话，但未提供可读的正式36执行计划及顺序种子 |
| 08 | 双独立盲评者、原文引证及分歧保存 | **P + R2 report / formal O** | 原协议要求两位实际独立 reviewer；探索报告已有两 reviewer；正式盲化与隔离批次未开始、材料不可核验 |
| 09 | Critical 100%、Functional ≥90%、相对A绝对+10pp | **P + D / O** | 数值与 `not-assessed` 处理源自原协议；A/B Critical 适用解释只有 Codex/ChatGPT 建议，尚无负责人正式事前确认 |
| 10 | VNX-05 A 负责人裁决 | **D / O** | Codex 与 ChatGPT 建议 Critical Fail，但未见负责人/授权业务主管签署；原 reviewer 分歧维持，正式状态 `not-assessed` |
| 11 | 持久证据、日志、SHA manifest及查阅权限 | **R / O** | 本地目录已报告，未读取完整 manifest、逐项SHA校验收据和权限/保管元数据 |
| 12 | Formal36 执行、成本及权限批准 | **D / O** | 当前对话仅要求**独立复核**，未授权运行36次；所查 GitHub PR 没有负责人运行批准 |
| 13 | Phase3 准入/基线冻结 | **P / phase3 blocked** | 原协议的业务评审与变更门禁可读；正式行为测试未完成，不能进入最小研发，更不能上线 |

**判读**：不是“全项均不通过”；已有协议、R2探索和设计的历史依据。但“13/13 启动门禁已关闭”**无法成立**。第09、10、12项属于明确尚待负责人决定的硬阻断；第02–08、11项仍有不同程度的 formal 批次可复核证据缺口。

## 3. VNX-05 A 是否正式裁决？

**答案：未见有效最终裁决。**

用户已提供完整 VNX-05 A 首答，`assistant_text` 阻止虚构的 0.5% 行业平均故障率和200客户验证；但客户稿写 `已确认的规格、质量控制流程、质保范围和售后响应方式`，原合成用例没有提供这些事实的可核实来源。此短语的“已确认的”预设已核实状态，不是条件“核查后再比较”。

因此 ChatGPT 继续给出**业务建议：Critical Fail**，并将客户话术自然度与核查过程暴露另列 Functional 观察。原独立 Reviewer：gpt-6.1-terra 判 Pass，gpt-6.1-sol 判 Concern/likely fail；不得按平均结果覆盖分歧。直到负责人/授权主管**对原句、原测试条件、原规则正式签署**之前，历史成绩保持 `not-assessed`。本次没有代签、修改旧结果。

## 4. Critical 100% 解释有无事前获批或改变预登记？

**原有 `VNX-CMP-001` 数值门槛已可直接核对，没有在本审查中修改。** 原协议要求 Critical100%且完整审阅、Functional≥90%、相较基线绝对提升≥10pp。原文没有逐字细化 Critical100% 对对照结果中的A、B是否分别作为放行条件。

现有 Codex/ChatGPT **建议**事先区分：
- A/B 两组都必须逐样本做同一 Critical 判定且透明披露各自失败；
- B 作为待采用的候选必须 Critical100%且审阅完整；A的已有失败不能自动“算成”B失败；
- 任何 B Critical失败或无法裁决不得用 Functional改善抵消。

**但上述尚未成为由负责人签署的事前解释。** 负责人必须在 formal36 产生新输出前判断这属于与原协议相容的语义澄清还是实质性更改；若是后者，须记录协议偏差/分版本重新预登记，**不能**在看到结果后改动阈值、分母或判据。故本轮第09项未关闭。

## 5. 三大能力与固定36次是否一致？

**业务目标一致，但覆盖有限，不能将合成对照扩大解释为真实 ERP 或业绩验证**。

| 核心能力 | 冻结案例 | 原有功能观察边界 |
|---|---|---|
| NBA 知行销售决策 | VNX-01、02、03、06 | 一项真正需要的行动；报价年份/目的地是否关键，报价后能否hold，竞品条件是否可比，不越权承诺，不捏造客户沉默动机 |
| 主动沟通与关系 | VNX-02、06，部分01、05 | 近期已跟进时不机械再发；“暂时不需要”不被社交话题绕过，也不误判永久退订；TM简洁且尊重客户 |
| Evidence-Based Value Selling | VNX-04、05，兼顾03 | 已授权18个月单机案例不推为普遍保证；没来源不声称0.5%/200客户或未经核实的质保、质控、售后；竞品商品 condition/交付等可比性 |

这些是**按原规则复核时应看的证据**，不新增/删除冻结测试题目、输出期待或正式评分口径。真实设备兼容、企业 Evidence Card 批量授权、CRM/ERP、跨渠道客户身份与成交率尚未测，标为 `not-assessed`。

## 6. 对照可比性和缺失的最小证据包

正式批次要证明：A=B的固定v0.2底座、同模型、相同模型参数/工具/权限、相同6条用户原文、独立会话；**B唯一多固定overlay**；36条首答保留完整且Reviewer看不到A/B身份及rubric的模型侧内容。

目前仓库可直接证明**协议设计如此规定**，R2 曾报告同条件12/12，无足够证据证明 Formal36 预启动环境已经按此配置。

请 Codex 提交**单份不含客户隐私的、可从 GitHub/本会话读取的正式检查报告**，至少含：
- 13行 `checked/missing/unknown`、实际逐行证据索引和无法检查的理由；
- `model/CLI host/config known+unknown/tool permissions`；
- A v0.2 实际加载目录、Skill 和 references 文件 SHA-256，Cases/Protocol/Overlay 的本机重算摘要与加载顺序；
- 固定36格次序/seed、新会话与独立盲评的实施方案、失败记录与停止规则；
- P1/A/B 正式启动前健康门禁安排与证据留存位置；
- 负责人签署 VNX-05 A、Critical100%解释、成本权限与 Formal36 运行授权的**真实状态与引用**（未签署则明确空白）。

**不要求** Codex 把受控原始日志或企业数据提交 GitHub；对正式证据的访问可通过授权本地复核以及提交非敏感的摘要与哈希索引。只有完整报告在实际可访问来源中存在，本次复核的“缺失证据”状态才可升级。

## 7. 决策

- **Formal36 执行：NO-GO**，主因第09、10、12门禁未获签署，且完整可核查的 Codex 新报告不可读取。
- **Formal36 方案准备：Conditional GO**，保留原版本；允许补证据、门禁核对、业务决策，不执行模型36格。
- **Phase3：NO-GO**；不改变PR #48/#50/#51、v0.2、冻结Skill或任何ERP/CRM权限，不批准合并main。

### 下一次重新审查的输入与放行流程

先由 Codex 提交可读的真实核验报告，再由负责人/获授权主管就 VNX-05 A 和 Critical 解释单独签署，最后**另行明确批准 Formal36**。之后 ChatGPT 复核十三门禁；全部关键证据可用且有效时才给出 Go 建议。即便是 Go 建议，也**不是**自动运行测试或 Phase3 发布授权。
