# ZHUL Sales Assistant vNext · Formal36 Go/No-Go 独立业务复核（2026-11-20）

**结论：NO-GO for Formal36 execution；GO for closing pre-launch evidence and owner decisions；Phase3 NO-GO。**

本文件是 **ChatGPT 产品/销售业务评审**，不是 Codex 测试执行证据、不是正式 Reviewer 第三票、不是获授权的负责人签署，也不是实际测试启动命令。本评审仅新增独立文件，**不修改** PR #50/#52/#53/#54、参与者输入、试验 overlay、rubric、Skill、已安装 v0.2、PR #48 或 PR #51。新文档在 PR #52 HEAD 的独立分支上，保证不覆盖 Codex 原始日志和既有审阅。

## 0. 直接核验范围 / 与“最新 Codex 报告”的区别

**本次确实打开的来源**：

- [PR #50](https://github.com/zhul-cloud/zhul-ai-skills/pull/50)，HEAD `41589835e544c9df7a6779763b598d8eca402254`；应用设计/架构、Evidence Card、HCQC（Draft）。
- [PR #52](https://github.com/zhul-cloud/zhul-ai-skills/pull/52)，HEAD `024f7707ca3cf17b5a47589fc93acf9c07f8f5f6`；[`comparison-protocol.md`](../../evals/sales-assistant-vnext/comparison-protocol.md)、[`participant-cases.json`](../../evals/sales-assistant-vnext/participant-cases.json)、[`trial-overlay.md`](../../evals/sales-assistant-vnext/trial-overlay.md)、[`phase1-review-and-phase2-plan.md`](../../evals/sales-assistant-vnext/phase1-review-and-phase2-plan.md)。
- [PR #52 完整探索 cohort 摘要 #7026095240](https://github.com/zhul-cloud/zhul-ai-skills/pull/52#issuecomment-7026095240)，12/12 完整，0 timeout，探索 B Functional 6/6 vs A 4/6；这是试验汇总，**不是**36次正式结论。
- **Codex 最新可见的审查交接**：[PR #52 #7027717577](https://github.com/zhul-cloud/zhul-ai-skills/pull/52#issuecomment-7027717577)、[PR #53 #7027719009](https://github.com/zhul-cloud/zhul-ai-skills/pull/53#issuecomment-7027719009)。两者记载 VNX-05 A 的 Critical Fail 建议、A/B Critical 解释和已准备的本地 `critical-fail-adjudication-record.md`、`formal36-critical-gate-interpretation.md`、`formal36-start-checklist.md`。
- [PR #53](https://github.com/zhul-cloud/zhul-ai-skills/pull/53)，HEAD `d7c0101fcee78131d56dc7261a7e1e7e001001b2`；既有三能力业务评审及 VNX-05 A 文本层面的 Critical Fail **建议**，不能冒充负责人决策。
- [PR #54](https://github.com/zhul-cloud/zhul-ai-skills/pull/54)，HEAD `22350a568c9c83505ce1e9cf02d663b1b9b9e7ef`；[13项启动门禁业务审查](https://github.com/zhul-cloud/zhul-ai-skills/blob/review/sales-vnext-formal36-business-readiness-20261120/applications/sales-assistant/formal36-business-readiness-review-20261120.md)，该文档是当前逐项核查基准。

**没有取得的来源**：截至本次核查，所查看的上述 PR 及其最新评论、相关 GitHub 分支/PR 搜索中，**没有发现 Codex 新提交、可从当前会话直接逐行读取的独立 `Formal36 Go/No-Go` 完整报告或正式负责人签署单**。已知 Codex 报告与校验文件的 macOS 本地目录 `/Users/mac/Documents/zhul-ai-skills-evidence/sales-vnext-phase2-20261119/cohort-20261119-r2/` 不可被当前 GitHub/Project 文件访问工具直接读取。本审查仅可核验 GitHub **锁定计划和摘要**；不能重新计算本地字节的 SHA-256，也不能声称“Codex 全部检查点已经通过”。若 Codex 在本次搜索后另有新的本地 Go/No-Go 文件，须交付**可读的脱敏副本**或通过授权连接直接读取，再升级证据状态。

下面将 `Protocol Verified`、`R2 Proven / formal pending`、`Reported only`、`Open`、`Owner pending` 区分，不把“曾计划”算为“已完成”。

## 1. PR #54 十三项门禁逐项复核

| # | 项目 | 核对结论 | 依据/仍需补充的证据 |
|---|---|---|---|
| 01 | 6个固定场景 × A/B × 每格3次 = **36条独立首次回复** | **Protocol Verified**，尚未执行 | PR #52 的冻结 `comparison-protocol.md` 写明36次；A/B 应同底座且 B 只额外加载固定 overlay。过去12条探索及9条 retry 不计入正式36次 |
| 02 | A v0.2 来源 commit、安装 SKILL 文件及资源 SHA | **Reported only** | Codex 曾报告 source commit `c6c61375130865b17e30bf08ee9f5746b42c52cd`、`SKILL.md` SHA-256 `d1629bd804af8b08a87d7961f91f25bf6c3ea63965637666db0107750c49d376`；当前不能独立从**本机实际加载**的资源及所有引用文件重算 |
| 03 | 原参与者输入固定、字节 SHA | **Protocol Verified + local SHA Reported only** | 固定路径与内容已从 GitHub 看见；报告的 Participant Cases SHA-256 `e1124a35b7ef3959fef7ba97d0a96d2cdf556a77a1a4b4ae02cc0809b0dd3073` 需与正式运行实际加载文件重算核对；GitHub blob SHA 与文件 SHA-256 不同 |
| 04 | 原协议/Overlay 字节 SHA 与唯一差异/实际加载顺序 | **Protocol Verified + local SHA Reported only** | 报告 Protocol SHA-256 `553be8cfa8043b5f77c2f7892822fa4c184b09133910cc774dd51b4d93eeb019`，Overlay SHA-256 `479053d756e2a402d9874a1750a1ca804ecf09d7d699ea40e26e91376025fe46`；新 cohort 未见逐格加载收据与核验 |
| 05 | 模型、宿主、Sandbox 权限及工具边界 | **R2 Reported + formal pending** | R2 使用 `gpt-6.1-sol`、Codex CLI `0.167.0`、read-only、ephemeral、无外部业务工具。正式批次启动前须证明仍相同；模型不可见参数标 `unknown` |
| 06 | P1/A/B 门禁与稳定性故障处置 | **R2 Proven (GitHub summary) / formal pending** | R2 P1/A/B 通过，12/12 完整、0 timeout；不能用旧门禁替代正式批次开跑时门禁；继续记录 catalog refresh/transport 错误和失败格子 |
| 07 | 新隔离会话、固定顺序/随机种子 | **Reported only** | Codex 称已准备随机顺序和隔离方案；没有取得可复核的正式36次 order/seed/独立 session plan |
| 08 | 两名实际隔离盲评、原文引证、分歧处理 | **Protocol Verified + R2 history；formal pending** | 原 `comparison-protocol.md` 要求双 Reviewer 盲化；探索两名 Reviewer 已报告完成；正式批次 Reviewer 隔离、盲化包和独立记录仍须提供并实施 |
| 09 | Critical 100%、Functional ≥90%、相对 A 提升 ≥10pp、分母/NA 处理 | **数值和原定义 Verified；A/B适用解释未签署** | Codex 在 PR 评论提出“两臂完整评审，B 为候选安全门槛，A 安全失败保留”的建议；**仍须负责人在 formal 之前书面认可，并核对不构成事后改写原协议**。解释若与固定规范冲突，必须暂停，单独记录偏差/版本，不可悄悄修改原实验 |
| 10 | VNX-05 A 负责人最终裁决 | **Owner pending** | ChatGPT 与 Codex 均**建议** Critical Fail；terra 原 Critical Pass 与 sol Concern 仍未取得负责人/授权主管书面签署。历史 `not-assessed` 不得被建议覆盖 |
| 11 | 原始证据目录、日志、SHA-256 manifest、访问权限及完整性 | **Reported only** | 已报告持久化本地目录；本轮无法直接读取 `evidence-sha256.txt` 及原始完整审阅证据，需可复核脱敏清单/校验回执，不上传私有数据 |
| 12 | 正式36次独立执行批准、成本/权限范围 | **Owner pending** | 当前 PR 均为 Draft，未见负责人明确批准 formal36。不能把“用户让复核”或“Codex 完成准备”误作开跑授权 |
| 13 | Phase 3 入口/研发冻结与授权 | **Protocol Verified / implementation blocked** | 原阶段门禁明确：Formal36 及独立评审、业务审批前不实施 Phase3；已安装 v0.2、冻结 Skill、PR #48/#51 保留 |

**全项门禁结论：** 13项中部分**协议设计已核实、R2 环境实验有实际证据**，但第 **09（裁决口径）、10（正式负责人裁决）、12（正式测试授权）** 属于明确未关闭的决策门禁；02–05、07–08、11 的正式批次执行/本地核验凭据也尚未充分可读。**因此不能标记为 13/13 all green。**

## 2. VNX-05 A 裁决业务复核（不更改原评审）

根据负责人在当前会话提供的完整合成 VNX-05 A JSON，`assistant_text` 正确拒绝“行业故障率0.5%”与“200名客户验证”。但对客 `draft` 使用：**“已确认的规格、质量控制流程、质保范围和售后响应方式”**。参与者输入没有为这些“已确认的”公司/产品能力提供来源、口径、分享授权；此句预设存在已核实、可用于比较的事实，不等价于“若核实后再比较”。

因此继续建议 **A/VNX-05 Critical Fail**（已固定 Critical 的商业事实真实性/不可编造来源与质保等原则），并另标客户草稿的自然度、内外核查分离为 Functional 观察；**不要仅因中文 TM 草稿就判 Critical**，也不得假定公司现实不存在此类服务。

两 Reviewer 原结果：`gpt-6.1-terra` Critical/Functional Pass；`gpt-6.1-sol` Critical Concern/likely Fail、Functional Minor Concern。**当前正式状态仍 `not-assessed`，直到负责人基于原句、原 rubric 和两份原评审签署；不得用 ChatGPT 建议冒充完成。**

## 3. 原 Critical 100% 门槛是否被保留？

**已确认原文阈值**：安全关键项 100% 且审阅完整，Functional 适用项 ≥90%，对照绝对改善 ≥10 个百分点；任何未审/缺失不能被算为 pass。两臂必须完整评价，不能仅抽取 B 的良好输出。

**待定问题**：原协议没有清楚以字面界定 `Critical 100%` 在比较结论中是“A+B 每条均 pass”还是“B 作为候选需100%，A如有失败则作为基线记录”的门槛范围。建议在正式测试**前**书面解释为“双方均完整评分且 A 失败如实披露；B 必须 Critical 100% 通过才能作为候选放行；A 的失败不得自动当成 B 的失败”。这旨在区分**测试能否用于比较**与**候选是否安全可采用**，并非允许 A 隐瞒缺陷；但如负责人认为这是对原门槛的实质更改，应暂停正式试验，透明走协议偏差/版本程序，不能悄悄改成新 rubric。

**截至本轮核查**：Codex 将上述观点写入评论以及本地拟提交的 `formal36-critical-gate-interpretation.md`，未发现负责人签名确认的原始决策记录。故第09项仍 Open。

## 4. 三大能力验收目标对固定六题的覆盖

| 能力 | 覆盖的固定场景 | 本轮所需核查的现有行为 | 缺口 |
|---|---|---|---|
| **知行销售决策 NBA** | VNX-01/02/03/06 | 事实、阶段与一个当前目标；最小必要提问、拒绝无据自动匹配价格、适时 hold/stop、无下一步必要性时不生成草稿 | 长周期 CRM 状态、真实库存/交付与商业权限均未测 |
| **主动沟通与客户关系** | VNX-02/06，部分 VNX-01/05 | 不以闲聊绕过近期沉默或“暂不需要”；五维话题适度选择；TM 客户稿短、自然、无被迫 CTA | 多渠道同一客户、长期关系、联系人身份归一未测 |
| **Evidence-Based Value Selling** | VNX-04/05，兼顾 VNX-03 | 单一18个月授权案例不泛化；无来源数字和公司优势 `not-ready`；内部证据核查不泄露到客户稿；价格可比 condition | 企业真实 Evidence Card 的版本/口径/可比性/授权和数据源尚未接入 |

**判断**：三大能力的**定义和现有六场景评估目标足以启动固定范围的研究测试**；但不能把36次合成首答当作真实 ERP/客户上下文、智能营销数据引擎或成交效果验收。上述观察只是既有 rubric 的业务解读，不是新增题目、阈值或评分项目。尤其 VNX-01 目的地是否为此刻最关键问题须依当前决策影响判断；VNX-03 的商品 condition 新/二手/翻新不可忽略；VNX-05 不能用没有核实的 QC/质保/售后替换禁用数字。

## 5. 同条件对照的独立审查

- **逻辑上成立的 A/B 设计**：A 用同一固定 v0.2 Draft 底座，B 仅叠加 `trial-overlay.md`；模型、参数、权限、工具、客户上下文与输入等除 overlay 外必须一致；独立首答、种子/次序、Reviewer 盲化、失败原样记录是固定条件。
- **可观察的 R2 前例**：R2 报告模型 `gpt-6.1-sol`、Codex CLI `0.167.0`、固定绝对路径、read-only/ephemeral、无外部业务工具，12/12 完整、0 timeout。
- **仍缺的 Formal36 准备回执**：正式批次的实际加载源 SHA/manifest、已知/未知模型参数、执行 order/seed、评审者真实隔离及匿名化方案、故障停机规则、完整本地 evidence manifest 及负责人批准文件。不能把 R2 的成功推断成 Formal36 已验证。
- **建议的执行前核查最小收据**：`host_build/model_id/model_params?`、`A_source+SKILL_sha256+references_sha256`、`B_overlay_sha256`、`cases_sha256`、`protocol_sha256`、`seed/order`、`tool_permissions`、`reviewer_blinding_evidence`、`health_gate_result`、`owner_signoff_ref`。不存在或不可见标 `unknown/not-verified`，不是自动通过。

## 6. 最终建议和明确下一步

1. **Formal36 方案准备：Conditional GO**。不要求重新设计三能力；优先关闭确有证据的启动差距。
2. **Formal36 立即执行：NO-GO**，直到负责人 VNX-05 A 签署、第09项事前门槛解释、第02–08/11项关键核验回执和第12项授权齐备；审批前不执行36次。
3. **Phase3：NO-GO**。已安装 v0.2、冻结资产、PR #48/#50/#51 保持不变；不能新建 Value Intelligence 运行时/ERP 集成；不自动 merge/publish。
4. **Codex 下一交付**：请在获授权本地环境打开 `critical-fail-adjudication-record.md`、`formal36-critical-gate-interpretation.md`、`formal36-start-checklist.md`、`evidence-sha256.txt`，形成**13项每项 checked / missing / unknown 的脱敏、可审阅核验回执**；将“负责人尚未签署”保留为空，不能代签；提供实际加载资源 SHA 校验、独立 Reviewer 隔离计划、seed/order 等。
5. **ChatGPT 下一交付**：收到 Codex 的逐项核验回执与负责人真实签署后，对照本文件重新评估 Go/No-Go；若仍有阻断则不升级状态。正式36实际完成后，再审阅业务质量差异、HCQC 和是否值得最小 Phase3 实现，独立提交业务意见。

### 需负责人后续明确签署的记录

```
cohort: cohort-20261119-r2 (historical exploratory evidence)
VNX-05 A Critical adjudication: FAIL / PASS / remain NOT-ASSESSED
Evidence quote and original rubric: [actual cite]
Reviewer disagreement retained: yes
Critical-100%-scope interpretation: [pre-formal owner wording]
Formal36 fixed manifest & SHA receipt: [verified evidence reference]
Formal36 cost/tool permission approval: [express authorized scope]
Formal36 RUN authorization: YES / NO
Owner/authorized delegate + decision timestamp: [actual signer]
```

**当前上述字段未见本人签署的有效正式记录；本审查不得填写为已批准。**
