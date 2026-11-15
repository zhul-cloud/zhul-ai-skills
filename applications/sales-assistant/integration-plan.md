# ZHUL Phase 3 — Sales Assistant Integration
2026-11-15. 负责人发起阶段任务。计划稿；候选 v0.2.0 为研发目标而非已发布版本。保留 Phase 2 未完成验收，不变更冻结 MVP。

## P3-01 资产盘点
已通过 GitHub contents API 核对 frozen-assets.json 六个 Git blob，全部一致；11 个销售 Domain SKILL.md 可读取，注册状态均 draft，无硬依赖。仅内容与摘要核对，不等于仓库静态脚本运行或行为验证。
| 能力 | 版本 | Git blob |
|---|---|---|
| customer-research | 0.1.0 | 64dde8c7ec6dfed5455b393bcb380ac3de5e8d5c |
| customer-qualification | 0.1.0 | 85fd3e795ca27c4099d57dc30f222f34b215c98f |
| customer-message-analysis | 0.1.0 | 23cfff940a1346be63fe70df00f25f90150d7b3e |
| business-english-reply | 0.1.0 | e18e77fd5020637123b8d51562c9307eb7692c7b |
| sales-conversation | 0.2.0 | ccfcebe736a5c089a92c055add40419e333bbe64 |
| sales-discovery | 0.1.0 | 31b356a7cd3a2dadf8e1540428c034e2a5a87e6d |
| sales-follow-up | 0.1.0 | 148b3b8df5270f8e4ea0e3e63fe39d14ea72b234 |
| objection-handling | 0.1.0 | 33187e862917d85ec741bcdd4b0a78acdb067caa |
| deal-closing | 0.1.0 | 320a2b7aa42b01f944fba21f608f3c76f9a15def |
| customer-development | 0.1.0 | 2e947872a20c966a48d572ddaff7373b3a84532b |
| sales-coaching | 0.1.0 | 6331cab30021fed76fd77cb139e3a29d88cf069d |

## P3-02 路由候选设计（非运行实现）
先做权限、客户隔离、明确拒绝、事实冲突检查；停止联系优先于销售推进。明确仅翻译/润色走直接模式；解读来信走 customer-message-analysis；确定表达意图才按需交接 business-english-reply。专项场景只选一个主要能力：
- 不知聊什么、关系维护：sales-conversation；非商业关怀不强加 CTA。
- 采购需求缺口：sales-discovery。
- 沉默、联系时机与跨轮节奏：sales-follow-up。
- 明确异议：objection-handling；投诉先解决问题，禁未经授权让步。
- PI/付款/订单准备：deal-closing；明确异议未解决先处理；不将意向视为已成交。
- 新客/沉睡/老客增长：customer-development；未兑现服务义务先处理。
- 明确复盘、陪练：sales-coaching；保持训练与真实业务隔离。
- 客户调查及价值判断只作为可选独立应用输入；不默认运行背调，不改冻结 BP-001。
有冲突先澄清；只写草稿、不外发。交接包含当前目标、客户/机会作用域、事实及来源、未知、授权限制、建议下一步、输出模式；不传评估判据给生成器。无实际工具调用不得声称调用成功。销售知识库 RP-001 与世界观按需版本化引用；HCQC 共同质量门禁。无自动知识检索或新基础设施。

## P3-03 预登记对照方案草案
复用 SA-001 14案、HCQC-001 16案及相关技能案例；冻结原始资产。A 同模型无助手；B 原冻结三份指令；C B+HCQC；D C+单个专项候选（按事前登记场景选择）。不同宿主不混合；先每案每条件一次探索，再至少3个独立会话/适用条件；同模型设置输入与工具限制，评价者盲评并引用证据。新增路由冲突案例需在正式试验前冻结（翻译不误触发、价格异议与成交信号、跟进与停止、换客户、陪练与真实业务）；不得事后挑样。关键项100%，非关键适用项≥90%，全覆盖；候选无关键退化，并相对 C 在对应专项预登记功能上有可观察增益，保留分母与不确定性。无证据不集成；HCQC 自然度和语义保真双评审，分歧复核。原始结果仅授权环境留存。当前未执行，具体矩阵、样本 ID、判据和资源摘要须下一任务冻结。

## 研发工作包
| ID | 任务 | 状态 |
|---|---|---|
| P3-01 | 资产盘点与静态检查 | 远程摘要核对完成；本地校验/测试待执行 |
| P3-02 | 应用级路由与最小交接 | 计划稿 |
| P3-03 | 对照评估预登记及独立基线 | 方案草案；待冻结与运行 |
| P3-04 | 按证据最小集成候选 | blocked by P3-03 |
| P3-05 | 输入输出契约、注册、宿主试验 | 待行为证据 |
| P3-06 | 授权真实业务对照与发布评审 | 待执行及独立授权 |

沿用 SA-001 商业价值试点定义：报价后有意义回复率、报价成交率、英文准备耗时与风险护栏；不预设增幅，不使用真实客户数据进入Git。静态验收应执行 python3 scripts/validate_docs.py 及仓库适用测试；尚未执行。未经批准不发布、不公开、不更改冻结文件。本计划不替代产品规格、工作流、现有验收、ADR 和路线图。

## P3-01 审计更新
[销售能力审计 v1.0](capability-audit.md)：11 项源码职责审查及远程元数据检查完成；四项集成缺口已记录。仓库完整静态检查与行为验证仍待执行。下一步 P3-02 共享交接和冲突路由设计。

## P3-02 设计更新
[编排规范](orchestration-spec.md) 与 [22 项路由冲突设计用例](routing-cases.md) 已编写；[ADR 0013](../../docs/adr/0013-sales-assistant-orchestration.md) Proposed。P3-01 完整静态门禁仍开放。P3-03 下一步：固定实验输入、资源摘要、分组及独立盲评判据。未实现自动路由/运行、未修改冻结资产。

## P3-03 预登记更新
[SAI-001](../../evals/sales-integration-001/README.md) 已准备：53 案例、134 case-arm cells、402 formal sessions/host cohort；增加 O 组隔离编排增益，D 为单专项受控加载。固定资产及用例摘要见 freeze.json；评审判据独立；沿用既有 100%/90%/10pp 门禁。未运行，本地静态检查待完成，P3-04 仍受独立证据门禁阻断。

## P3-03-T1 Runner
Offline manual-host adapter and fixture tests added under evals. See [SAI-001 usage](../../evals/sales-integration-001/README.md). Tool execution, CI and independent model results remain pending; no integration authorization.

## P3-03-T2 engineering validation
Draft PR #3 created; CI #982 passed 176 tests; gate fix and regression CI #986 passed 177 tests (5 SAI). [Engineering evidence](../../evals/sales-integration-001/engineering-validation.md). Remote static checks passed at tested code revision. Actual exploration 0/134, formal 0/402; next select controlled host/model/settings, generate operator packet and collect independent responses and blind grades. P3-04 remains blocked; no merge or release authorization.

## P3-03-T3 负责人决定
真实模型验证延后至 Codex 自动化执行；手工逐案测试暂停。Task-01 用户提交原始回答一条，来源设置未确认、未导入/评审，不计合规实验完成。后续先验证执行器、独立会话、模型/宿主/配置与授权计费；若切换宿主或协议，执行前独立登记并保持冻结基线及评审门禁。P3-04 仍阻断，无发布授权。

## 并行设计工作 PX-01
负责人同意在 Codex 接管真实模型验证前推进 [产品与使用体验设计](experience-design.md)。PX-01 为设计工作，不替代 P3-03-T3 或 P3-04 门禁；后续可推进场景旅程与交互案例、个性化需求草稿。无运行时或注册变更。

## 并行设计 PX-02
[用户旅程设计](user-journey.md) 已编写：九类销售场景、四组连续合成走查及体验验收候选。未执行行为测试、不更改冻结基线或 SAI-001。下一步 PX-03 个性化配置需求，仅设计；正式集成仍待 Codex 评估证据。

## 并行设计 PX-03
[个性化配置需求](personalization-spec.md) 已编写，企业/业务员/客户商机三层边界、权限与适用性冲突、Fouwell 实践映射及十项体验验收候选。未批准生产政策、未实现加载或持久化；真实行为及 P3-04 门禁不变。下一候选设计 PX-04 输出与交互交付规范。

## 并行设计 PX-04
[响应与交互交付规范](response-interaction-standard.md) 已编写，五类可选交付维度、最小输出选择、主动询盘及四类跟进、十二项合成交互示例。PX-01–04 设计工作已形成草稿链；下一步汇总 Codex 接管清单与证据门禁，不继续扩展未经验证的能力。冻结资产、评估协议及 P3-04 阻断保持。

## 并行设计 PX-05 / 当前接管入口
[Codex Engineering Handover](codex-handover.md) 已形成，PX-01–04 设计资产与负责人实践蒸馏可追溯。设计快照 237d1352 的 CI #1034 成功；合并检查 MVP/SAI 冻结路径 18/18 blob 一致。后续从 C01/C02（可信 checkout、执行器可行性与授权）开始；不提前执行付费模型或正式集成。SAI 实际合规探索 0/134、正式 0/402；P3-04/05/06 门禁不变。此段及冻结清单优先于上文早期草案状态，不修改历史记录。
