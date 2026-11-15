# K03-R01–R08 · 接管审计补充记录
2026-11-15 · Draft developer review, not independent acceptance.
基线 main 55fa3c2d329ec3f82e3615ae338b2d2f4334559a；PR #7 已合并，受测 head 4b6da87e64dc0b8d48a4fd2bce59f805ce8ef9fe 的 CI #1228 成功。依据 [剩余任务交接](phase4-k03-handover.md)。本轮只读核查 GitHub 已有资产及公开官网页面，无个人 Wiki 本地访问或本地 checkout。无新增源文件上传、源许可批准、模型试验或发布。

## R01 · 覆盖核查（blocked）
原报告十个 Markdown 分类计数和为 166，与原报告候选数一致；26 个非 Markdown 文件未读内容。22,798 是观察总量，不是完成审计的分母。商品 158、业务记录 30、企业/创业/营销约 3,000 均为原报告分类统计，是否互斥、其余文件去向未知；无全目录前后哈希，不能声称已对账或逐文件语义审核。零观察到的规范化重复簇不等于无语义重复。
本地关闭条件：在授权环境提供逐文件唯一 ID、独占分类（已读、部分读、不可读、商品排除、敏感排除、其他排除）、格式、实际读取范围/原因、链接和归档处理、源版本及计数对账；详细台账留本地，仅安全聚合入 Git。不能重建历史哈希则明确未知。

## R02 · 仓库候选语义对照（partial）
回读 [16 方法](sales/phrase-distillation-candidates.md)、[旧复用表](sales/phrase-reuse-map.md)、[5 例](sales/playbooks/phrase-examples-001.md)、[HCQC](../docs/human-communication-standard.md) 及基线的 customer-message-analysis、sales-discovery、sales-conversation、sales-follow-up、objection-handling、deal-closing、customer-development、business-english-reply、sales-coaching SKILL.md 与 objection-playbook。下表仅比较已蒸馏候选和实际回读规则，不是对私人原始话术或全部 Wiki 内容的保真判定。increment 只指教学场景增量；政策门禁独立。
| ID | 建议处置 | 语义依据与边界 |
|---|---|---|
| PH-01 | reuse | sales-discovery 2–5 已覆盖真实需求及关键缺口，不新增规则 |
| PH-02 | increment | customer-message-analysis 2/4 核对冲突；明确告知自身错误及选型影响适合作为教学实例 |
| PH-03 | reuse | objection-handling 3–5 已覆盖供应与授权替代；替代型号需专业核实 |
| PH-04 | reuse | sales-follow-up 3–6 已覆盖低负担问题、等待与停止 |
| PH-05 | increment + policy gate | objection-handling 4 已要求批准；样品费用、免样、抵扣独立授权是具体教学场景 |
| PH-06 | conflict / increment candidate | 原方法直接提结算、多退少补，英文回复禁止新增承诺；例 001 已明确禁止未授权退款。须修正方法表述后才能复用 |
| PH-07 | increment | sales-follow-up 1–5 已覆盖真实状态与条件检查点；运单生成≠揽收为具体教学增量 |
| PH-08 | reuse | objection-handling 5 / sales-follow-up 5 已覆盖核实后的更新、替代方案；不得限制真实重要更新次数 |
| PH-09 | reuse + policy gate | deal-closing 3–4 / follow-up 已覆盖实际约定与付款核实；不虚构日期/金额 |
| PH-10 | reuse + policy gate | objection-playbook 错货例、objection-handling 1/5 证据先行；退款赔偿须批准 |
| PH-11 | reuse | customer-development 1/5 先服务再判断新需求，不假定复购 |
| PH-12 | increment | sales-conversation 真实性、公司话题边界；贸易商身份直答是具体教学场景 |
| PH-13 | conflict / policy gate | deal-closing 3–4、objection-playbook 禁止擅自账期；担保、分批或预付款都不是默认可提供方案 |
| PH-14 | increment + policy gate | objection-handling 承认问题及授权路径；合同漏项教学候选，需合同审核及同意，不单方收费或改模板 |
| PH-15 | reject as script / reuse principle | conversation 3 证据和日期、development 5 禁止恐惧营销；保留可核验情景分析原则 |
| PH-16 | reuse | sales-follow-up 2–6 既有暂停、尊重拒绝和再判断 |
没有依据研发新 Skill。PH-06/13 标记冲突并收紧；PH-14 留政策门禁；PH-15 拒绝胁迫脚本。34 样本原文与采购、SEO/GEO、AI、个人方法候选仍未逐项核对，须本地语义评审。

## R03 · 候选来源与评估台账（partial）
固定基线同上。以下 Git blob 为已蒸馏文档摘要而非原始来源哈希；全部实际维护人 unknown，内容独立评审 unreviewed，效果 not-run；企业授权 unknown/proposed，非生产批准。价值和成本是待验证判断，不是实测。
| 组 | 派生证据（基线 blob） | 目标/价值与局限 | 成本与验收 |
|---|---|---|---|
| A 采购 | [audit](phase4-k03-audit.md) cfb51b045bafeeebab3d6c192dd7b31b6f97b7b0 | methodology/framework；可能填补缺口；仅主题统计 | 中；本地核源、脱敏、比较、合成用例 |
| B/G 销售 | [methods](sales/phrase-distillation-candidates.md) 37910801f76163793f555c93000dcba5fd536690；[examples](sales/playbooks/phrase-examples-001.md) 38bb884843b886821ec056d39e43f98d86fb31fc | playbook 教学，部分通用，第三方课程许可未知；R02 为派生对照 | 中，政策场景高；逐项来源确认、独立 HCQC |
| C SEO/GEO | audit 同上 | methodology/playbook；平台规则时效性强，来源与许可未知 | 高；核实可靠出处和日期、当前规则及内容权利 |
| D AI 架构 | audit 同上 | research/design；外部观点/个人判断未区分 | 中；核对 ADR 与证据 |
| 个人方法 | audit 同上 | Worldview 候选；私人范围未知 | 中；未授权不迁移，重复直接引用 |
| E 企业介绍 | [profile](../profiles/enterprise/fouwell/company-profile-candidate.md) 9fbca37c14ebcc2447b9a2d45b8408d9c41ecb17 | enterprise profile；A1 资料处理授权不等于对外主张审批 | 高；逐项证据、范围、时效及负责人核准 |
| F 营销 V2 | [V2](../profiles/enterprise/fouwell/marketing-strategy-candidate.md) ebb4e8f13a3d8d5f27de28f36645c52eb522160d | enterprise strategy；负责人指定 V2 主版本；2026-08-12 快照，现状不明 | 高；确认有效策略、渠道/流程状态及素材权利 |
尚欠本地原始来源固定版本/摘要、读到的定位、作者/许可和用途、实际维护人、每候选证据、限制及验收。只保存获准安全聚合，不复制私有路径、原文或敏感标识。不得以本表替代原始台账。

## R04 · 治理收敛
对照仓库 [domain-map](domain-map.md)、[source-registry](source-registry.md)、[entry-template](entry-template.md) 和 [catalog](catalog.md)、[基础规范](../docs/enterprise-knowledge-standard.md)、[统一模板](../templates/knowledge-asset-template.md)。选择既有 catalog 为唯一域/资产入口，基础规范为状态/权威边界，统一模板为新资产模板；旧 map/template 改为导航并保留 Git 历史；source-registry 保留来源登记入口但去掉漂移 HEAD 和无证据 reviewed 声明，采用固定快照和独立状态。Product/Procurement 仅有 README，域正文仍 planned，资料不迁移。网页端无法比较个人本地保留版本，R04 仓库纠错交付，待本地一致性确认及 PR 评审。

## R05 · 话术索引与 HCQC（partial）
34 行索引的候选 ID、工作表标识、标题短哈希分别各有 34 个不同值，34/34 pending；不证明原文提取完整、标题内容唯一或来源合法。367/371 是工作表总数，365 是历史课程编号口径，福唯版 369 是脚本报告场景行计数，不能混同唯一主题。363 重叠与 4 新增的集合口径缺失；若 369 全为唯一标题且交集 363，则差集会为 6，此前记录不能直接合算。主题标签数合计 448，是否正确多标签及去重未知。两版非空行总量与集合重叠计数也不能直接相减，缺去重口径。需本地重算并核缺列、公式、图像、附件、课程权利。
以下对已提交合成文本作本轮研发者静态审阅（非独立、不声称真实模型行为）。五例均为人工候选，不能替代来源许可。
| Case | 语义/自然度观察 | 反例与门禁 |
|---|---|---|
| PH-02 | 中英一致，仅英文附档表达要求实际附档；英文 select the part 稍偏具体零件选型但本场景可理解 | 未附档则不用 attached；技术影响未知升级 |
| PH-05 | 简洁、一问一行动，费用未承诺；数量已知不再问 | 无核费能力不得承诺；已知数量直接核费 |
| PH-06 | 承认差异而非虚构体积重，双语一致；billing basis 略生硬，可考虑 how the carrier calculated the charge | 真实算错直接更正；不承诺退款 |
| PH-07 | tracking 未更新不等于实际揽收；英语末句重复 confirm，建议后续评审判断 | 没有可查询渠道不承诺联系；无证据不说在途 |
| PH-12 | 直接回答贸易身份，英语 proof of sourcing 适合采购语境但需具体可提供文件 | 已知顾虑不再追问；无资质证据不承诺 |
不改合成例原文，保留受审版本。不把此表当独立 HCQC 合格证据。独立评审包最小输入为固定五例（含正/反例上下文）、HCQC 原则、保真/自然度/权限分开判据；评审人记录身份或授权角色、隔离会话、版本、原始评价、判据、证据和问题。研发者不冒充隔离评审人，不执行付费调用。原始课程内容仅获准本地审查，禁止批量传播。

## R06 · 企业事实与时效（partial）
2026-11-15 只读观察公开官网 https://fouwell.com/ 和其产品与联系/询盘页面：存在公开产品展示、联系与询盘入口；不测试提交，不采集商品主数据或联系方式入 Git。网站本身的品牌/服务/响应与交付时限/库存/订单/评价/ERP 功能等宣传属于企业自述，未核实，不作为授权承诺。首页与联系页面对询盘处理路径表达有差异（系统流转 vs 邮件承接），实际后端未知。V2 原策略的“尚待站点承载条件”仅为 2026-08-12 历史记录，现有展示页面不证明实际 SEO、报价、表单、系统或转化能力。各渠道真实运营状态未核实。
需负责人及有权证据逐项核准：公司身份/主营类别及对外范围；资质有效证书与使用权；服务实际能力和可承诺范围；数字指标定义、时间窗和可信业务记录；实际网站/渠道/ERP/询盘流程、当前 V2 有效性及素材许可。只提交证据类型与核准状态，不上传原件、银行/客户资料等。当前均待核；不扩大 A1 授权。

## R07 · 文档纠错与导航（partial）
纠正初步统计的 reconciled/完成等措辞，区分历史统计和当前事实；K04=Multi-format Knowledge Intake、K05=Content Factory、K06=Knowledge Products & Feedback；将 K03 最新状态与规范入口关联，不改历史事实及冻结。相对链接、CI 与实际渲染分别记录，尚未完成全仓本地校验或浏览器渲染验证。

## R08 · 独立评审与验收（blocked）
本文件为开发者审阅补充，不是独立内容评审；负责人对具体候选及授权/处置尚未最终批准。K03 整体 open；K04–K06 未实施，须 K03 审计和负责人评审后按路线图推进。独立评审需书面证据和实际隔离，未具备时保留阻断。PR #7 合并不等于通过。MVP/SAI 清单在基线 Git tree 核对 18/18 唯一路径一致，真实试验仍按原门禁（SAI 探索 0/134、正式 0/402），不修改 Skill、注册、冻结、原始资料、模型/宿主门禁或发布权限。
