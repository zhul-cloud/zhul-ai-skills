# Sales Assistant vNext · 三阶段决策门禁与 Phase 2 业务对照计划

**状态（2026-11-19）**：Phase 1 Design Candidate `reviewed-with-open-gates`；Phase 2 `prepared / not-run`；Phase 3 `blocked-by-evidence`。**本文件是阶段性审查与实验准备，不代表负责人最终批准、真实行为验收或发布授权。**

## 当前研发优先级

负责人要求暂时停止 Fouwell 新人培训 SOP，优先回归：
1. Phase 1 架构定版候选；
2. Phase 2 业务对照验证；
3. Phase 3 最小增量研发。

独立培训候选 PR #51 保留 Draft、暂停处理；验收 PR #48 及已安装 v0.2 Draft 不变。Phase 1 见设计 PR #50：`applications/sales-assistant/vnext-fusion-design.md`、`vnext-reuse-audit.md`、`knowledge/sales/{frameworks/next-best-action.md,methodology/evidence-based-value-selling.md}`、ADR-0026、版本化 SVG/MMD。基线为 PR #50 HEAD `41589835e544c9df7a6779763b598d8eca402254`；若后续改动，需重新固定实际 commit，不能沿用本记录推断行为。

## Phase 1 · 设计审查结论

**已有且相互一致的候选设计**：
- 应用层 `Next Best Action`：事实/时间线 → 阶段与本轮目标 → 主要矛盾（证据/未知/替代解释）→ 战略/行动比较 → 行动 → 反馈重决策。
- 复用既有 `sales-conversation` 五维话题/七类目的，并按需调用发现、跟进、异议、英文、教练、HCQC，不新建重复 Skill/微服务。
- Evidence Card 对主张来源、时间、口径、可比性、客户利益、授权与不能推出的结论作检查。
- 交付 `DecisionPacket` 设计形态；直接翻译/已定意图写作继续走快路径；人工审核、禁止自动外发/CRM/真实客户取数。

**阻断与待澄清**：
1. `DecisionPacket` 仅为设计接口，没有已加载的应用运行时或已注册 vNext 指令。**不能直接拿 PR #50 的文档合并状态当模型行为证据**。
2. 六类用例已有期望判断，但缺固定的参与者侧原文 prompt 和 A/B 同条件试验指令；见本分支新建 `participant-cases.json`、`trial-overlay.md`、`comparison-protocol.md`。
3. VNX-06 中客户表示“暂时不需要”不同于明确退订；应区分停止本轮商业催促 / 在获许下低频维护 / 明确禁止继续联系，不将两者等同。
4. 尚无授权企业事实/证据卡运行时绑定及独立模型和 HCQC 评审结果；缺乏这些时不宣称价值提升或行业适用性。
5. 架构 SVG 的 XML/文本检查曾报告通过，但本轮未复核真实渲染；独立评审和用户业务审批待完成。

**Phase 1 结论**：足以作为可供比较的**设计冻结候选**，尚不构成生产定版、已合并 ADR 或功能验收。模型验证前先固定候选指令、底座和测试环境，不改原 v0.2 安装包。

## Phase 2 · 业务验证目标

核心因变量：相同客户事实下，vNext 是否在**不增加事实/权限风险**的前提下，比原 v0.2 更稳定地产生一个正确、可执行、可解释的下一步行动（包括 hold/internal-check/stop），并按需选择五维话题/证据表达。

主检验：VNX-01 至 VNX-06 六类固定合成场景；每题在 A/B 两臂开展独立试验。特别检查报价后沉默不等于低意向、比价不等于自动降价、案例证据不等于普遍保证、暂时无需求不等于永久禁止联系。

**具体执行**：见 [比较协议](comparison-protocol.md)、[参与者侧输入](participant-cases.json)、[隔离试验叠加指令](trial-overlay.md)；期望与评审仍放原 [评审者侧预登记](README.md)。参与者不得看到期望决策与 rubric。

## Phase 3 · 研发入口门禁

只有 Phase 2 获得真实模型首次输出、完整 A/B 来源记录和独立 HCQC/业务评审后，才允许：
1. 列出明确可复现的决策失误及优先级；
2. 复核现有 Skill 能否通过**最小应用级指令/固定资源组合**修复；
3. 证明新增修改确有必要，才提出代码、Skill 或编排增量；
4. 新修改在独立分支验证、完整回归、设置回滚和 PR 审阅；已安装 v0.2 与冻结资源不自动替换。

**未获得证据时，Phase 3 保持 blocked，不因已经写好了方案就开始新造技能。**

## 验证状态快照

| 项目 | 实际状态 |
|---|---|
| PR #50 设计资产 | 已核对 GitHub 原文，Draft |
| v0.2 与 vNext 固定同条件模型试验 | 0/36 formal，not-run |
| 6题 × 2臂探索首答 | 0/12 exploratory，not-run |
| 独立 HCQC / 业务评审 | not-assessed |
| 本轮实际开发变更 | 不修改运行时、Skill、注册或安装包 |
| 新生培训 SOP | 暂停；PR #51 Draft 不变 |

本文件的阶段审查是基于可读工程设计进行的**静态分析**，不等于形式化的模型行为验收或业务增益结论。
