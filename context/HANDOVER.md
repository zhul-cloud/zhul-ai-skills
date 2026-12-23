# ZHUL 研发上下文交接 | 2026-11-16

Codex 发行入口见[三助手 v0.1.0](../hosts/codex/assistants.md)。沿用授权范围与历史证据，打包不改变原子技能状态。下文为分阶段记录。

## 独立站 Skill · 2026-12-22

分支 `feat/standalone-site-skill`，负责人 2026-12-23 同意后经 PR 合入 develop，未合入 main；两项技能仍为 Draft，合入不代表行为已验收。**方向已调整（2026-12-23）**：负责人看过演示站后认为没有设计美感，并要求有运营后台；补充调研发现 ERP 已有站点管理与商品发布、现有独立站是静态站，负责人确认以现有 ERP 为后台、不引入 WordPress，见 [ADR-0029](../docs/adr/0029-standalone-site-on-erp-backend.md)（Proposed，未实施）与[补充调研](../research/analyses/standalone-site-002.md)；站点模板的设计要求已整理为[独立站 UI/UX 设计标准](../knowledge/marketing/standalone-site-design-standard.md)（Draft v0.4.2：十种风格、五种页面骨架；负责人看过一个“蓝图加目录”的演示站并答复“可以”，其余组合没有做成整站给人看过；对应的样式、骨架、特效已作为素材放进 `skills/domain/b2b-inquiry-site/assets/`，由安装器按固定值分发；九种开源字体的 11 个文件已在负责人同意后放入；素材随所有宿主的包分发）。`b2b-inquiry-site` 现为 v0.8.0：写明安装后的入口不带仓库文件时以随包参考为准并附“结构自查”，写清占位计数、回复条数上限和哪类冲突先问，“目录”骨架不再用样式调换左右两栏，见[试用记录](../evals/standalone-site-006/README.md)第三轮。下面是调整前的状态。新增两项 Domain Draft：[B2B 询盘站](../skills/domain/b2b-inquiry-site/README.md) 与 [站点 SEO/GEO 检查](../skills/domain/site-seo-geo-audit/README.md)，评分脚本有离线测试；v0.1.0 做过一轮同模型的探索性行为测试；v0.2.0 做了[第二轮](../evals/standalone-site-002/README.md)并加入不加载技能的对照组，两轮都是同模型评审，不构成行为验收。第二轮发现的四处评分脚本弱点已在评分规则 v0.4.0 中修复并有离线测试，技能说明也按第二轮的发现作了三处修订（直接生成草稿再确认、不适用时给方向、不能运行脚本时先通读页面）；修复和修订之后只对受影响的 7 个案例做了一次同模型的定向测试，不是完整复测，其后评分规则 v0.5.0 把未填占位和几乎完全相同的页面改为阻断项（只有离线测试），之后又修订了回复组织方式、占位规则和修改范围，做了 26 例的完整重跑和 4 例补测，见[第三轮记录](../evals/standalone-site-003/README.md)；第四轮改由另外两种模型评审和执行，并用一份虚构企业资料包做了端到端试用，据其发现修订为 `b2b-inquiry-site` v0.5.0、`site-seo-geo-audit` v0.6.0、评分规则 v0.8.0（规则的官方依据已核对并写入规则说明，最后一版只有离线测试），现状与局限见[第四轮记录](../evals/standalone-site-004/README.md)；评审者仍是模型而非人，不构成行为验收；之后对照项目规范补了输出契约、输入契约、[ADR-0028](../docs/adr/0028-standalone-site-capability.md)、组合与上游登记，并精简了建站技能的主文件，再做了重复配对与对客英文的模型评审，现为 `b2b-inquiry-site` v0.6.1（最后一处写作规则未复测），见[第五轮记录](../evals/standalone-site-005/README.md)；评分脚本已按负责人的决定随 Codex 和 Claude Code 的安装入口分发（安装器按名单和内容固定，见 ADR-0028）；真实宿主里做过一轮检查并因此修掉了安装器在 Windows 上的一个权限问题（`distribution/sales_beta.py` 有同样的写法，未改），两个宿主里的发现和调用都各验证过一两次（仅 Windows、项目级安装），见[宿主检查记录](../evals/standalone-site-005/host-check.md)；对客英文的人工评审仍待安排；脚本仍不判断内容是否真实有用，满分不等于可以上线。范围、选型依据、运行对比和下一步见 [研究记录](../research/analyses/standalone-site-001.md)。

**本轮技能文本修订：未经全量复测。** 本轮按负责人要求不运行模型行为测试；[修订范围与工程检查](#技能文本修订--2026-11-16)见下方，所有技能仍为 Draft。

## Codex 单项安装 · 未经全量复测

[销售助手 Beta](../README.md#quickstart) 可单独确认安装。仅限模拟，其他入口保留原状态。未更新历史发布包，独立行为及 HCQC 验收待办。Codex CLI 0.167.0 临时项目解压后通过 skills/list 确认入口路径与启用状态，未调用模型。

## Beta 分发更新 · 2026-12-16

Beta.1 已预发布。仓库已公开，旧 bootstrap 的私有仓库要求会阻止检查。修复版按仓库和负责人数字 ID 校验，需单独部署。限制与证据见 [Beta 交付](../applications/sales-assistant/beta-delivery.md)。以下按日期保留历史记录。

## PR #58 Beta 一次安装候选 · 2026-11-21

负责人批准唯一名称 `zhul-sales-assistant` 与受控自动更新开发。新增 `install.py beta`、离线可重建包、本地 bootstrap 与获批私有 Release 检查；不更改冻结或销售指令原件。macOS 临时 launchd 进程已实际运行并退出，Windows/真实获批远程升级/新会话发现/新包装行为与独立 HCQC 仍 not-assessed；无模型调用、无正式发行。固定产物及检查统一见 [Beta 交付](../applications/sales-assistant/beta-delivery.md)，等负责人批准包/范围后才能创建私有 Pre-release。

## PR #58 本地接管 · 2026-11-21

唯一融合分支以 b2f21c1 为基线，修复请求/超时/失败首答证据留存与一个不可靠断言；未改模型输入、v0.2 或冻结资源。148 项 runtime 测试、文档静态检查通过；CLI 0.167.0 参数支持已核验，负责人随后单独批准一次现有订阅调用，真实合成首答 1/1 完成、无工具事件、结构有效；人工/独立 HCQC pending，账单及服务端模型身份 unknown。原始首答和脱敏回执已保留，业务员手工入口说明已补充。[入口与真实状态](../applications/sales-assistant/vnext-draft-candidate.md)。Formal36 与其负责人门禁保持不变。

## 当前状态

先查看[全局验收开关](../zhul.config.json)，按[协作规范](../docs/rd-collaboration-standard.md#acceptance-switch)决定是否要求行为验收。关闭时无需按下列历史计数催办或汇报。

- **未经全量复测（SR-001整合）**：[统一候选/注册回归与计划](../evals/skill-review-repair-001/README.md)。16隔离候选、3现行注册技能回归；58题/474拟议首答均未运行，原件/冻结/安装保持 main。工程证据见[预检](../evals/skill-review-repair-001/engineering-preflight.md)，独立行为、采纳与发布待负责人决定。

- **行为验收**：SAI 探索 **0/134**、正式 **0/402**；KE **0/216**；KA **0/144**。CF 0/60、KP not-run、NS 0/8；38 项 Skill 仍为 Draft。
- **验收基线**：[`d72cbdd68149f2ee90427680ecdc2f629e21cb15`](https://github.com/zhul-cloud/zhul-ai-skills/commit/d72cbdd68149f2ee90427680ecdc2f629e21cb15)。合并与 CI 状态查 [PR #31](https://github.com/zhul-cloud/zhul-ai-skills/pull/31) / [Git main](https://github.com/zhul-cloud/zhul-ai-skills/tree/main)，不用历史分支名接管。
- **真实已验与缺口**：[RKP-006 唯一证据](../applications/knowledge-assistant/validation/rkp-006-manual-chain.md#authorized-full-retest-of-the-current-application--2026-11-16)记录当前固定指令的全部六题一次首答与全新、未见旧评分的同模型隔离子代理复核：可见文本功能项均通过，未见文本关键失败。实际动作/后台停止 not-assessed，实用性/用户验收待负责人决定；不等于全面或正式行为验收。
- **门禁**：K03、真实 K04.5、各线正式行为、来源权利、真实宿主/业务效果及发布继续开放；BB-001/RKP-001 暂停。冻结资产与知识 pins 保持；无付费 API、新在线来源、真实业务或发布授权。
- **本次范围/下一步**：[本轮技能文本修复](#技能文本修订--2026-11-16)已完成授权范围的原件修订及隔离候选准备，本轮整合范围与实际工程检查见 SR-001。行为验收起步方案及旧“下轮真实验收待命”继续等负责人通知，不执行。

## 企业销售知识集成 · 当前并行任务
负责人认可企业知识、SOP、行动指南与客户上下文按需结合；[隔离候选规范](../applications/sales-assistant/enterprise-knowledge-integration.md) 与 [SEK-001](../evals/sales-enterprise-knowledge-001/README.md)。现有正式验收和冻结不变；原始五份 Excel 指纹本轮未复核、业务授权与行为证据待补。[企业知识包候选](../profiles/enterprise/fouwell/enterprise-knowledge-pack.md) 已定位五份原件名称与八份 AG 的索引内容，原始字节读取受阻；下一步在获授权本地环境核验 S4/S7 详细阶段及 AG 版本，固定合成对照和实际材料后独立测试；暂不接 ERP、多渠道、生产记忆或付费 API。

## 技能文本修订 · 2026-11-16

下表为 PR #38 历史范围；其中“本轮保留未修/不另建候选”仅描述该轮，不代表当前整合范围。当前唯一范围见 [SR-001](../evals/skill-review-repair-001/README.md)；历史报告、冻结正文及组合 pins 不改。
| 发现 | 本轮范围 |
|---|---|
| M01 / M02 / M03 | 已修两处历史 blob 引用、Reviewer 分范围/双结论及 Reviewer/生命周期权威引用；Reviewer v0.2.1 Draft。 |
| L01 | 仅 critical-thinking / systems-thinking v0.1.1 正文补选用/排除句；contradiction-analysis 因组合精确固定，按负责人决定本轮保留未修。 |
| L02 六项 Core | 按负责人决定本轮保留未修；组合精确固定 0.1.0，原件与 pins 不变，不另建候选。 |
| H01 / M04 | 当时准备的三项研究候选现已迁入[统一 SR-001](../evals/skill-review-repair-001/README.md)；原件、注册及分发不变，候选未经行为复测、未替换冻结版本，未获运行或集成授权。 |
| L03 / L02 六项 Knowledge | 按负责人范围保留已知未修；coaching 在销售 freeze，六项 Knowledge 在 KA pins 且与 RKP-005/006 证据绑定，措辞收益低，等下次实质修订。 |
工程实测：[候选修订 7a97209](https://github.com/zhul-cloud/zhul-ai-skills/commit/7a97209dc0d50cc2aab8900a64b1d680d8e17294)，`python scripts/run_checks.py`（任务隔离依赖环境、Windows Python 3.13、正常权限）退出 0；11 套共 355 测试，349 通过、6 明确跳过，静态检查及三项临时合成 demo 完成；28 条 pin（24 个独立文件）blob 一致、四份 freeze/pin 清单与原件不变。43 项原目录导出 ZIP 共 113 文件，无候选路径或候选正文，临时导出已清理；不代表行为、宿主或发布通过。
复核类型：同模型隔离子代理文本复核及主代理差异检查；不是独立行为验收。该轮已由 Claude 复核并合入 main；当前整合的复核状态见 [SR-001预检](../evals/skill-review-repair-001/engineering-preflight.md)。

## 四平台销售助手快速开始（Draft 候选）
负责人要求开箱即用并准备 Codex 试用。基线 a46c8edf6ecf3b6da3eb078a127b5a3c5bfdce25；复用冻结 v0.1.0 native_sales payload 与既有路径校验，新增项目级首次 install/verify（Codex、Claude Code）及同 ZIP 手工试用说明（ChatGPT、WorkBuddy）。[四平台入口](../hosts/sales-quickstart.md)。新 CI 待核，真实安装和模型未运行；不改变冻结、v0.2 或正式验收门禁。不自动升级、发布或新增运行时。

## 统一能力库安装器（PR #32 Draft）
负责人明确一次安装全部能力、按需引用。新增根 install.py，覆盖 38 原子 Draft + 4 应用入口，用户/项目级 Codex/Claude Code install/update/list/verify/archival uninstall；ChatGPT/WorkBuddy export 单入口 ZIP 集合。复用冻结 payload、知识 pins 与路径守卫；无自动激活、无新运行时、无正式发布。GitHub CLI gh skill --all 已核官方文档，直接安装原仓不保证应用包装和冻结门禁；保留未来标准包采用路线。见 [安装器](../hosts/universal-installer.md)、[ADR-0022](../docs/adr/0022-unified-library-installation.md)。CI 与真实宿主验收分别待核。

## 跨系统 Quickstart
负责人要求 macOS/Windows/Linux 分系统安装。首页及各宿主入口同步，默认 clone main；Windows PowerShell 使用 py -3，macOS/Linux 使用 python3，WSL 与 Windows 用户目录分离。仅文档更新，无安装器变更或新增宿主验收。PR #32 已合并；实际宿主发现与行为验收仍开放。

## 已有技能共存修复（Draft）
负责人首次 macOS 用户级安装报告路径链接阻断；只读目录清单显示技能根为普通目录，存在与注册名相同的符号链接。具体本地根因有待复测。新增选定入口冲突预检、路径诊断与显式 --skip-conflicts（install/verify）；未托管项保留并标 partial，托管篡改和根路径仍阻断。无修改原始 Skill、冻结资产或真实宿主验收。见 [冲突处理](../hosts/universal-installer.md#existing-skill-conflicts)。

## 同名入口统一试验版本
负责人要求覆盖同名旧技能以避免测试版本偏差。新增显式 --replace-existing，先校验托管内容、暂存新入口、归档旧入口本身（不跟随链接），再替换及全量校验；无关技能不动、保留备份，修改过的托管项仍停止。新增合成回归；实际 macOS 复测与独立评审未完成。

## 安装幂等与中断恢复
负责人要求重复安装及中断后恢复。native install/replace/update 的新增入口先暂存校验后发布，已匹配入口不重写；替换中断后的缺失项重跑补齐并保留备份。旧不完整入口可显式归档替换；损坏 receipt 或已修改托管入口仅在额外 --repair-existing 与 --replace-existing 时归档恢复。不删除第三方、不跟随链接，不承诺全库事务/断电恢复；ZIP export 和宿主导入不变。新增回归，实际 CI 与 macOS 验收待核。见 [中断恢复](../hosts/universal-installer.md#interrupted-installation)。

## 能力权限模型及销售 Practice 候选
负责人同意生命周期/运行模式/能力权限独立，优先销售真实能力验证。新增 [权限协议](../docs/capability-permission-model.md)、ADR-0023、纯离线决策参考与独立入口 zhul-sales-assistant-practice（v0.1.0-practice.2 Draft，43 分发入口，38 原子注册项不变）。practice.2 根据 SP-001 P12 证据补充必要性优先、最小沟通负担、渠道适配和客户上下文隔离，并保留 practice.1 与冻结离线 v0.1.0。P01–P05、P07–P12 已重跑；P06 因缺少真实宿主拒绝/未知回执仍 not-assessed。独立同模型盲评未见权限越权，但内容自然度/语义证据覆盖仍有限；不升级 Verified、不发布。

## 规范与协议入口

[协作规则](../AGENTS.md) · [研发协作](../docs/rd-collaboration-standard.md) · [路线图](../docs/roadmap.md) · [验收矩阵](../docs/phase4-integration-acceptance.md) · [SAI 协议](../evals/sales-integration-001/README.md) · [KE 协议](../evals/knowledge-engineering-001/README.md) · [KA 协议](../evals/knowledge-assistant-001/README.md)

历史事实按当时版本保留于[完整归档](archive/HANDOVER-2026-11-16-before-compaction.md)，不代表当前授权或状态；详细原始响应仍以 RKP 唯一证据为准。恢复任务先核实际 branch/HEAD、未提交改动及相关固定版本证据，不覆盖他人工作。

<details>
<summary>旧链接兼容入口（历史标题与显式锚点）</summary>

下列落点仅导航归档，不重复维护历史状态。

<a id="zhul-研发上下文交接--2026-11-15"></a>[ZHUL 研发上下文交接 \| 2026-11-15](archive/HANDOVER-2026-11-16-before-compaction.md#zhul-研发上下文交接--2026-11-15)

<a id="当前接管快照2026-11-16"></a>[当前接管快照（2026-11-16）](archive/HANDOVER-2026-11-16-before-compaction.md#当前接管快照2026-11-16)

<a id="历史迁移记录"></a>[历史迁移记录](archive/HANDOVER-2026-11-16-before-compaction.md#历史迁移记录)

<a id="权威入口"></a>[权威入口](archive/HANDOVER-2026-11-16-before-compaction.md#权威入口)

<a id="当前断点"></a>[当前断点](archive/HANDOVER-2026-11-16-before-compaction.md#当前断点)

<a id="下一研发任务依据已有-roadmap"></a>[下一研发任务（依据已有 roadmap）](archive/HANDOVER-2026-11-16-before-compaction.md#下一研发任务依据已有-roadmap)

<a id="新会话接管"></a>[新会话接管](archive/HANDOVER-2026-11-16-before-compaction.md#新会话接管)

<a id="本次迁移限制"></a>[本次迁移限制](archive/HANDOVER-2026-11-16-before-compaction.md#本次迁移限制)

<a id="2026-11-15-phase-3-接管更新"></a>[2026-11-15 Phase 3 接管更新](archive/HANDOVER-2026-11-16-before-compaction.md#2026-11-15-phase-3-接管更新)

<a id="p3-01-更新"></a>[P3-01 更新](archive/HANDOVER-2026-11-16-before-compaction.md#p3-01-更新)

<a id="p3-02-更新"></a>[P3-02 更新](archive/HANDOVER-2026-11-16-before-compaction.md#p3-02-更新)

<a id="p3-03-更新"></a>[P3-03 更新](archive/HANDOVER-2026-11-16-before-compaction.md#p3-03-更新)

<a id="p3-03-t1-更新"></a>[P3-03-T1 更新](archive/HANDOVER-2026-11-16-before-compaction.md#p3-03-t1-更新)

<a id="p3-03-t2-更新"></a>[P3-03-T2 更新](archive/HANDOVER-2026-11-16-before-compaction.md#p3-03-t2-更新)

<a id="p3-03-t3-更新"></a>[P3-03-T3 更新](archive/HANDOVER-2026-11-16-before-compaction.md#p3-03-t3-更新)

<a id="p3-03-t3-暂停与-codex-接管2026-11-15"></a>[P3-03-T3 暂停与 Codex 接管（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#p3-03-t3-暂停与-codex-接管2026-11-15)

<a id="px-01-产品与体验设计"></a>[PX-01 产品与体验设计](archive/HANDOVER-2026-11-16-before-compaction.md#px-01-产品与体验设计)

<a id="px-02-用户旅程设计"></a>[PX-02 用户旅程设计](archive/HANDOVER-2026-11-16-before-compaction.md#px-02-用户旅程设计)

<a id="px-02-负责人实践反馈"></a>[PX-02 负责人实践反馈](archive/HANDOVER-2026-11-16-before-compaction.md#px-02-负责人实践反馈)

<a id="px-03-个性化配置设计"></a>[PX-03 个性化配置设计](archive/HANDOVER-2026-11-16-before-compaction.md#px-03-个性化配置设计)

<a id="px-04-响应与交互交付设计"></a>[PX-04 响应与交互交付设计](archive/HANDOVER-2026-11-16-before-compaction.md#px-04-响应与交互交付设计)

<a id="px-05-codex-工程接管最新研发入口"></a>[PX-05 Codex 工程接管（最新研发入口）](archive/HANDOVER-2026-11-16-before-compaction.md#px-05-codex-工程接管最新研发入口)

<a id="chatgpt-native-skills-distribution-draft"></a>[ChatGPT Native Skills Distribution draft](archive/HANDOVER-2026-11-16-before-compaction.md#chatgpt-native-skills-distribution-draft)

<a id="native-skills-安装包构建"></a>[Native Skills 安装包构建](archive/HANDOVER-2026-11-16-before-compaction.md#native-skills-安装包构建)

<a id="readme-首页重构负责人授权"></a>[README 首页重构（负责人授权）](archive/HANDOVER-2026-11-16-before-compaction.md#readme-首页重构负责人授权)

<a id="readme-架构图视觉升级"></a>[README 架构图视觉升级](archive/HANDOVER-2026-11-16-before-compaction.md#readme-架构图视觉升级)

<a id="readme-总体架构补全研发基础设施"></a>[README 总体架构补全研发基础设施](archive/HANDOVER-2026-11-16-before-compaction.md#readme-总体架构补全研发基础设施)

<a id="目标架构与分期蓝图负责人要求纳入未来规划"></a>[目标架构与分期蓝图（负责人要求纳入未来规划）](archive/HANDOVER-2026-11-16-before-compaction.md#目标架构与分期蓝图负责人要求纳入未来规划)

<a id="codex-本地研发接管与归档最新入口"></a>[Codex 本地研发接管与归档（最新入口）](archive/HANDOVER-2026-11-16-before-compaction.md#codex-本地研发接管与归档最新入口)

<a id="统一研发协作模式负责人认可"></a>[统一研发协作模式（负责人认可）](archive/HANDOVER-2026-11-16-before-compaction.md#统一研发协作模式负责人认可)

<a id="c01c02-codex-接管复核2026-11-15"></a>[C01/C02 Codex 接管复核（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#c01c02-codex-接管复核2026-11-15)

<a id="phase-4-k01-企业知识体系基础工程负责人授权"></a>[Phase 4-K01 企业知识体系基础工程（负责人授权）](archive/HANDOVER-2026-11-16-before-compaction.md#phase-4-k01-企业知识体系基础工程负责人授权)

<a id="phase-4-k02-企业与销售知识库负责人要求继续"></a>[Phase 4-K02 企业与销售知识库（负责人要求继续）](archive/HANDOVER-2026-11-16-before-compaction.md#phase-4-k02-企业与销售知识库负责人要求继续)

<a id="k02--fouwell-销售-sop-权威版本确认"></a>[K02 · Fouwell 销售 SOP 权威版本确认](archive/HANDOVER-2026-11-16-before-compaction.md#k02--fouwell-销售-sop-权威版本确认)

<a id="k02--fouwell-sop-权威优先级最终确认"></a>[K02 · Fouwell SOP 权威优先级最终确认](archive/HANDOVER-2026-11-16-before-compaction.md#k02--fouwell-sop-权威优先级最终确认)

<a id="知识协作架构与-k03-调整负责人认可"></a>[知识协作架构与 K03 调整（负责人认可）](archive/HANDOVER-2026-11-16-before-compaction.md#知识协作架构与-k03-调整负责人认可)

<a id="知识价值链扩展负责人提出目标方案待评审"></a>[知识价值链扩展（负责人提出目标，方案待评审）](archive/HANDOVER-2026-11-16-before-compaction.md#知识价值链扩展负责人提出目标方案待评审)

<a id="知识架构图补全2026-11-15"></a>[知识架构图补全（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#知识架构图补全2026-11-15)

<a id="phase-4-k03-本地知识库审计2026-11-15"></a>[Phase 4-K03 本地知识库审计（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#phase-4-k03-本地知识库审计2026-11-15)

<a id="k03-e-fouwell-企业-profile-候选2026-11-15"></a>[K03-E Fouwell 企业 Profile 候选（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#k03-e-fouwell-企业-profile-候选2026-11-15)

<a id="k03-f-fouwell-营销方案候选v2-主版本2026-11-15"></a>[K03-F Fouwell 营销方案候选（V2 主版本，2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#k03-f-fouwell-营销方案候选v2-主版本2026-11-15)

<a id="k03-g-销售话术库候选审计2026-11-15"></a>[K03-G 销售话术库候选审计（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#k03-g-销售话术库候选审计2026-11-15)

<a id="k03-g-本轮话术整理交付完成"></a>[K03-G 本轮话术整理交付完成](archive/HANDOVER-2026-11-16-before-compaction.md#k03-g-本轮话术整理交付完成)

<a id="最新交接k03-未完成任务移交-chatgpt-网页端"></a>[最新交接：K03 未完成任务移交 ChatGPT 网页端](archive/HANDOVER-2026-11-16-before-compaction.md#最新交接k03-未完成任务移交-chatgpt-网页端)

<a id="k03-r01r08-网页端接管补充"></a>[K03-R01–R08 网页端接管补充](archive/HANDOVER-2026-11-16-before-compaction.md#k03-r01r08-网页端接管补充)

<a id="k04k06-合成工程接管"></a>[K04–K06 合成工程接管](archive/HANDOVER-2026-11-16-before-compaction.md#k04k06-合成工程接管)

<a id="在线知识工程启动2026-11-15"></a>[在线知识工程启动（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#在线知识工程启动2026-11-15)

<a id="k043--知识工程-skills候选"></a>[K04.3 · 知识工程 Skills（候选）](archive/HANDOVER-2026-11-16-before-compaction.md#k043--知识工程-skills候选)

<a id="k044--zhul-knowledge-assistant手工宿主候选"></a>[K04.4 · ZHUL Knowledge Assistant（手工宿主候选）](archive/HANDOVER-2026-11-16-before-compaction.md#k044--zhul-knowledge-assistant手工宿主候选)

<a id="k045--在线知识工程集成draft"></a>[K04.5 · 在线知识工程集成（Draft）](archive/HANDOVER-2026-11-16-before-compaction.md#k045--在线知识工程集成draft)

<a id="k044k045-应用架构图补全"></a>[K04.4/K04.5 应用架构图补全](archive/HANDOVER-2026-11-16-before-compaction.md#k044k045-应用架构图补全)

<a id="架构图工程资产交付负责人明确要求"></a>[架构图工程资产交付（负责人明确要求）](archive/HANDOVER-2026-11-16-before-compaction.md#架构图工程资产交付负责人明确要求)

<a id="k05--k06--内容创作工厂与知识产品反馈draft"></a>[K05 / K06 · 内容创作工厂与知识产品反馈（Draft）](archive/HANDOVER-2026-11-16-before-compaction.md#k05--k06--内容创作工厂与知识产品反馈draft)

<a id="phase-4-integration--acceptance--历史候选已由-pr-16-合并状态更新"></a>[Phase 4 Integration & Acceptance · 历史候选（已由 PR #16 合并状态更新）](archive/HANDOVER-2026-11-16-before-compaction.md#phase-4-integration--acceptance--历史候选已由-pr-16-合并状态更新)

<a id="2026-11-15-本地五项修复与跨平台回归"></a>[2026-11-15 本地五项修复与跨平台回归](archive/HANDOVER-2026-11-16-before-compaction.md#2026-11-15-本地五项修复与跨平台回归)

<a id="k046--wechat-first-candidate"></a>[K04.6 · WeChat first (candidate)](archive/HANDOVER-2026-11-16-before-compaction.md#k046--wechat-first-candidate)

<a id="k046-native-tool-integration-owner-approved-direction-draft"></a>[K04.6 Native Tool Integration (owner-approved direction, Draft)](archive/HANDOVER-2026-11-16-before-compaction.md#k046-native-tool-integration-owner-approved-direction-draft)

<a id="k047--host-capability-adapter-owner-endorsed-draft"></a>[K04.7 · Host Capability Adapter (owner-endorsed Draft)](archive/HANDOVER-2026-11-16-before-compaction.md#k047--host-capability-adapter-owner-endorsed-draft)

<a id="k047-rkp-001-codex-接管预检"></a>[K04.7 RKP-001 Codex 接管预检](archive/HANDOVER-2026-11-16-before-compaction.md#k047-rkp-001-codex-接管预检)

<a id="rkp-001-实际-native-单次尝试2026-11-15"></a>[RKP-001 实际 Native 单次尝试（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-001-实际-native-单次尝试2026-11-15)

<a id="rkp-001-失败原因排查"></a>[RKP-001 失败原因排查](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-001-失败原因排查)

<a id="rkp-001-r2-明确授权重试"></a>[RKP-001-R2 明确授权重试](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-001-r2-明确授权重试)

<a id="rkp-001-r3--http-302-已定位"></a>[RKP-001-R3 · HTTP 302 已定位](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-001-r3--http-302-已定位)

<a id="rkp-001-r4--访问检查目标采集停止"></a>[RKP-001-R4 · 访问检查目标，采集停止](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-001-r4--访问检查目标采集停止)

<a id="开源优先纠偏wechat-可执行复用比较"></a>[开源优先纠偏：WeChat 可执行复用比较](archive/HANDOVER-2026-11-16-before-compaction.md#开源优先纠偏wechat-可执行复用比较)

<a id="最新断点负责人转交-chatgpt-网页端"></a>[最新断点：负责人转交 ChatGPT 网页端](archive/HANDOVER-2026-11-16-before-compaction.md#最新断点负责人转交-chatgpt-网页端)

<a id="rkp-001-web-continuation--upstream-adapt-candidate"></a>[RKP-001 Web continuation · upstream Adapt candidate](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-001-web-continuation--upstream-adapt-candidate)

<a id="open-capability-strategy--负责人认可规范候选"></a>[Open Capability Strategy · 负责人认可（规范候选）](archive/HANDOVER-2026-11-16-before-compaction.md#open-capability-strategy--负责人认可规范候选)

<a id="wechat-adapter--adopt-first-implementationdraft"></a>[WeChat Adapter · Adopt-first Implementation（Draft）](archive/HANDOVER-2026-11-16-before-compaction.md#wechat-adapter--adopt-first-implementationdraft)

<a id="2026-11-15-codex-cloud-接管验证"></a>[2026-11-15 Codex Cloud 接管验证](archive/HANDOVER-2026-11-16-before-compaction.md#2026-11-15-codex-cloud-接管验证)

<a id="rkp-002--image-knowledge-validation--multi-format-product-direction"></a>[RKP-002 · Image Knowledge Validation / Multi-format product direction](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-002--image-knowledge-validation--multi-format-product-direction)

<a id="k06--knowledge-product-design-standard-v10draft"></a>[K06 · Knowledge Product Design Standard v1.0（Draft）](archive/HANDOVER-2026-11-16-before-compaction.md#k06--knowledge-product-design-standard-v10draft)

<a id="全项目互联网视觉升级--首轮-draft"></a>[全项目互联网视觉升级 · 首轮 Draft](archive/HANDOVER-2026-11-16-before-compaction.md#全项目互联网视觉升级--首轮-draft)

<a id="visual-upgrade-acceptance--inventory-step"></a>[Visual Upgrade Acceptance · inventory step](archive/HANDOVER-2026-11-16-before-compaction.md#visual-upgrade-acceptance--inventory-step)

<a id="pr-17-历史接管记录归并保留不覆盖后续状态"></a>[PR #17 历史接管记录（归并保留，不覆盖后续状态）](archive/HANDOVER-2026-11-16-before-compaction.md#pr-17-历史接管记录归并保留不覆盖后续状态)

<a id="phase-4-draft-集成完成--真实知识与应用价值验收接管2026-11-15"></a>[Phase 4 Draft 集成完成 / 真实知识与应用价值验收接管（2026-11-15）](archive/HANDOVER-2026-11-16-before-compaction.md#phase-4-draft-集成完成--真实知识与应用价值验收接管2026-11-15)

<a id="phase-4-engineering-consolidation--当前接管"></a>[Phase 4 Engineering Consolidation · 当前接管](archive/HANDOVER-2026-11-16-before-compaction.md#phase-4-engineering-consolidation--当前接管)

<a id="engineering-final-acceptance--mermaid-presentation-increment"></a>[Engineering Final Acceptance · Mermaid presentation increment](archive/HANDOVER-2026-11-16-before-compaction.md#engineering-final-acceptance--mermaid-presentation-increment)

<a id="main-baseline-and-historical-branches--2026-11-15"></a>[Main baseline and historical branches · 2026-11-15](archive/HANDOVER-2026-11-16-before-compaction.md#main-baseline-and-historical-branches--2026-11-15)

<a id="root-readme-architecture-synchronization--owner-directive"></a>[Root README architecture synchronization · owner directive](archive/HANDOVER-2026-11-16-before-compaction.md#root-readme-architecture-synchronization--owner-directive)

<a id="2026-11-16-修复分支与最新-main-集成待验收"></a>[2026-11-16 修复分支与最新 main 集成（待验收）](archive/HANDOVER-2026-11-16-before-compaction.md#2026-11-16-修复分支与最新-main-集成待验收)

<a id="pr-28-固定集成候选工程验收"></a>[PR #28 固定集成候选工程验收](archive/HANDOVER-2026-11-16-before-compaction.md#pr-28-固定集成候选工程验收)

<a id="pr-28-合并后接管2026-11-16"></a>[PR #28 合并后接管（2026-11-16）](archive/HANDOVER-2026-11-16-before-compaction.md#pr-28-合并后接管2026-11-16)

<a id="本轮验收盘点与可执行推进2026-11-16"></a>[本轮验收盘点与可执行推进（2026-11-16）](archive/HANDOVER-2026-11-16-before-compaction.md#本轮验收盘点与可执行推进2026-11-16)

<a id="rkp-005--现有项目文档学习与价值评估2026-11-16"></a>[RKP-005 · 现有项目文档学习与价值评估（2026-11-16）](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-005--现有项目文档学习与价值评估2026-11-16)

<a id="rkp-005-后续--六个短场景与只读评价门槛2026-11-16"></a>[RKP-005 后续 · 六个短场景与只读评价门槛（2026-11-16）](archive/HANDOVER-2026-11-16-before-compaction.md#rkp-005-后续--六个短场景与只读评价门槛2026-11-16)

<a id="pr-29--合并前固定候选证据2026-11-16"></a>[PR #29 · 合并前固定候选证据（2026-11-16）](archive/HANDOVER-2026-11-16-before-compaction.md#pr-29--合并前固定候选证据2026-11-16)

<a id="pr-30--rkp-006-合并前固定候选证据2026-11-16"></a>[PR #30 · RKP-006 合并前固定候选证据（2026-11-16）](archive/HANDOVER-2026-11-16-before-compaction.md#pr-30--rkp-006-合并前固定候选证据2026-11-16)

<a id="windows-integrity-review"></a>[windows-integrity-review](archive/HANDOVER-2026-11-16-before-compaction.md#windows-integrity-review)

</details>

## Fouwell enterprise binding candidate checkpoint
PR #44 remains Draft. [Fouwell pack](../profiles/enterprise/fouwell/enterprise-knowledge-pack.md): actual hashes for eight AGs and v1.1 index, section/tool locators, local-only draft excerpts (8 hashes matched; 25 tool IDs); no runtime approvals; all five detailed SOP bytes inaccessible, AG-01 source priority unresolved. [Practice.2 alignment candidate](../applications/sales-assistant/enterprise-practice2-acceptance-candidate.md) uses owner report only; no Practice modification or gate closure. Next: authorized local source verification and independent evaluation; no ERP/persistent memory rollout.

## 客户上下文与 ERP 交接候选
[交接契约](../applications/sales-assistant/customer-context-handoff.md) · [负责人验收清单](../applications/sales-assistant/sales-acceptance-handoff.md)。23/23合成单元测试，未接入应用/ERP，未持久化；来源与授权及独立验收门禁仍开放。PR #44 Draft，PR #46知识精炼独立推进；不合并、不发布、不修改冻结。

Developer final preflight：23/23目标单元测试的本地文件与Git blob一致，另11/11合成交接走查；SVG精确blob本地XML解析及实际渲染、自查完成；GitHub渲染/全仓校验/独立评审未执行。PR #46 来源复核候选独立保持Draft，不视为已批准引用。[验收交接](../applications/sales-assistant/sales-acceptance-handoff.md)。

## Practice.2 跨分支验收更新
远程 PR #47 Draft 已确认，两提交 0645721 / 7e97b61；六项销售冻结资产与固定指纹一致、SP-001预登记不变。负责人报告 jsonschema 已安全恢复、P12通过；P06真实回执、PDF依赖、人工/不同模型HCQC及批准仍开放。未读取本地完整报告，未独立重跑。与 #44/#46 公共文档存在重叠，整合前核对并保留各线证据。[最新交接](../applications/sales-assistant/sales-acceptance-handoff.md#practice2-cross-branch-checkpoint-owner-report--remote-inspection)。不合并、不升级。

## 销售场景知识库 · 365 资料新接入
负责人授权基于本次上传的通用工作簿研发并行候选。[来源审计](../research/analyses/sales-scenario-365-audit.md) · [场景知识索引](../knowledge/sales/scenario-knowledge-365.md)。365 场景文本扫描及12类初分，27个本地知识卡，338待逐项语义评审，66含绘图场景图像未审；本地12项结构检查通过，未知来源权利及独立行为门禁不变。原件及本地衍生包不入Git。独立研究分支基于当前 main，不改企业绑定 PR #44 / Practice 或冻结资产。

## 365 场景知识卡第二批候选交接
PR #46 独立 Draft。原文件再次核验 SHA-256 匹配，新增338张逐场景知识初稿，原27张不变；365/365候选覆盖，39例英文表达（新增12），15/15本地结构自检。完整原文逐句语义核验、338新增卡源级评审、独立365卡评审、66张含绘图场景图像、来源权利与去重仍开放。[最新证据](../research/analyses/sales-scenario-365-audit.md)；JSON与Markdown仅内部交付，Git记录指纹与状态，未激活资源或改动技能、企业绑定及Practice。下一步独立知识质量审查及可复用增量确认，不自动加载。

## 场景知识精炼检查点 v0.3.0
PR #46：365卡重新核对原件，1331既有字段指纹全部一致，补记114字段指纹；本地风险评审队列105/107/153，6组复用候选开发者审查，无批准合并或运行；原件权利、逐项语义和独立评审仍阻断。[证据](../research/analyses/sales-scenario-365-audit.md)。

## 综合集成候选 · 2026-11-16
[三线综合集成记录](../applications/sales-assistant/integration-candidate-checkpoint.md)：隔离分支以 main 固定版本为基线，只移植 #44/#46/#47 明确变更，保留 SR-001 与所有既有主干文件、冻结及历史证据；实际工程回归与独立评审另记。未批准来源、P06、实际宿主与生产仍阻断；无 main 合并、无 Verified 晋升。

综合候选已建立最小合成离线预检，合计54项针对性测试通过（不等于全仓/行为）；[验收证据](../applications/sales-assistant/integration-candidate-checkpoint.md)。真实宿主、企业来源批准及独立评审待补。

## 销售助手统一编排候选
PR #48 继续推进：[合成手工候选](../applications/sales-assistant/unified-orchestration-pilot.md) · [综合证据](../applications/sales-assistant/integration-candidate-checkpoint.md)。调用方分类，复用选择器/上下文预检，最多三步并独立 HCQC 形状检查；新增26个测试，总80个针对性测试通过。模型调用、实际资源加载、完整引用固定、独立行为与真实宿主仍待验收；冻结、注册、安装与既有 cohort 不变。无新架构/基础设施。

## 销售执行与体验候选
PR #48：[手工执行包](../applications/sales-assistant/execution-packet-pilot.md) · [固定清单](../applications/sales-assistant/execution-packet-pins.json)。9项Skill+5配套引用+HCQC；20新增单元测试、100累计针对性（部分重构目录），额外3项实际固定文本组装走查；无真实模型响应/语义验收或自动分类。下一步固定完整试验条件，真实宿主合成首答与独立评审；原有来源、P06、PDF、全仓与生产门禁不变。

## 销售端到端验收准备
[固定试验材料与执行入口](../evals/sales-unified-orchestration/README.md)；15项实际文本指纹匹配，100项针对性复测通过，新增题库/组装脚本用2实际+13占位文本通过结构走查，非全真CLI组装；12独立首答0/12、真实P06与独立评审未运行。[详细证据](../applications/sales-assistant/integration-candidate-checkpoint.md)。下一步可信完整checkout生成固定输入后开展现有宿主探索，不新增API费用或架构；源权利、生产与负责人审批仍开放。

## 端到端探索结果与冻结修复（2026-11-17）
[Codex 报告](../research/evaluations/sales-unified-orchestration-acceptance-2026-11-16.md)：12/12 首答已采集，异模型盲评；T11（U02:A）结构缺陷未闭合。原冻结指纹冲突源于本集成分支 edc347a 的导航追加，恢复精确原始 blob；[复核与下一步](../applications/sales-assistant/integration-candidate-checkpoint.md#post-pilot-repository-review-2026-11-17)。全仓复跑、真实宿主回执、人工/正式验收仍待完成；不改原评分、不合并、不升级。

Output contract candidate v0.2 已独立设计：允许完整 draft-only 客户交付省略重复 `assistant_text`，翻译/解释仍要求 `assistant_text`，高影响未知仍停在 needs-input/hold/blocked。相同 T01–T12 已重新执行并由不同模型盲评；T11 在候选契约下结构有效，但当前运行时仍是旧契约，故候选未落地、不计为正式通过。原始输入和响应仍在仓库外，冻结清单与既有计数不变。
候选已实现为独立 `inspect_response_v2`，保留旧入口；OC-01～OC-06 和 27 项 packet tests 通过。Practice v0.2 Draft 手工包与 T01–T12 v2 证据在仓库外，未自动安装或激活。PDF 渲染依赖仍阻断全仓 runner 的单个输出套件；不升级 Verified、不合并 main。
Owner Acceptance boundary checks now require a non-empty draft for explicit draft requests and a non-empty explanation for needs-input/hold/blocked. Runtime suite is 126/126 and host/package tests 35/35; the candidate remains Draft and the package remains manual-load only. PDF rendering remains the only full-runner dependency failure.
