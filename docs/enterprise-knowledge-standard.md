# ZHUL Enterprise Knowledge Foundation v0.1.0
Phase 4-K01 · Draft engineering standard · 2026-11-15
本规范补充 [Knowledge Asset Standard v1.0](knowledge-standard.md)，复用 [Worldview 引用标准](worldview-reference-standard.md)。不改变已有 ADR、Skill 生命周期、数据所有权、冻结资源或认证权限。这是文档型基础工程，不是生产知识库服务。

## 1. 分层与存储边界
| 资产 | 逻辑职责 | 权威源 |
|---|---|---|
| Worldview | 跨领域判断视角 | knowledge/worldview |
| Domain knowledge | 通用专业方法、模型、行动、教学案例 | knowledge/<domain> 或相关正式 docs / skill references，索引不复制 |
| Enterprise knowledge | 企业业务说明、培训、SOP、经验与资料 | 获授权企业环境；仅获准且复核后可复用的非敏感衍生内容进入工程仓库 |
| Enterprise profile / policy | 企业批准的制度、权重、条款、阈值、权限范围及有效期 | profiles 中的公开可存提案、获授权企业权威源；提案不等于批准 |
| Business facts | 具体客户、库存、价格、交易、凭证等随时变化的事实 | ERP/CRM/OA 或授权输入；不在通用知识库复制 |
| Skill / Application | 执行规则、编排、交付契约 | SKILL.md、注册表、应用规范；不是知识的替代品 |
通用知识优先使用原有 Philosophy / Methodology / Framework / Playbook / Case Library 分类，Worldview 特殊模块遵循自己的规范。产品资料、SOP 和企业案例按用途建立资产索引，不硬套五类；企业 SOP 若含政策或执行权限须独立审批。Skill / 知识 / 配置 / 业务事实各自版本、范围、权威及时间必须明确。

## 2. 目录与识别
现有文档不迁移、不重命名、不复制。总入口 [Knowledge Catalog](../knowledge/catalog.md) 索引知识领域及第一批固定引用示例；各领域 README 为详细资产入口。有被确认的资产与维护需求才建立新域文件夹；尚无内容的域保持目录项 planned，不机械建立空壳文件夹。新域采用小写 kebab-case，如 product、procurement；新条目采用稳定逻辑 ID（如 K-SALES-001），类型、版本、位置与 ID 分离；不以名称相似推断同一条目。K01 样本 ID 为本次提出，不覆盖旧资产 ID。目录变更同 PR 跟进对应索引、来源和 CHANGELOG。
[知识条目模板](../templates/knowledge-asset-template.md) 描述新条目及引用记录；已有文档仅补充索引或引用，不要求立即重写。记录标题、稳定 ID、版本、类型、用途、适用/不适用范围、来源与版本、内容/索引入口、已知限制、维护角色及实际负责人（未确定填 unknown）、授权/状态、复核/生效时间（未知显式填 unknown）、相关 Skill/测试。模板中示例或目录索引不构成知识批准。

## 3. 状态、来源与批准
建设状态（planned / available-draft / maintained）仅反映文档存在和维护；内容评审状态（unreviewed / reviewed / deprecated），独立效果证据（not-run / evaluated，附证据），企业授权（not-applicable / unknown / proposed / approved / revoked）分开记录。existing owner acceptance of design 不等于独立评估或批准实际企业政策。新条目默认 unreviewed，证据 not-run，企业授权 unknown 或 not-applicable。来源分类：internal-design、owner-practice、synthetic、authorized-source、public-source；记录观察、推断与假设，公共来源核对许可与版本，未经授权的原始数据不进 Git。缺少负责人、来源、边界或权威批准，不承诺相应企业行为。
知识治理：发现需求 → 盘点权威源 → 授权/脱敏 → 提炼/复用 → 编辑与登记 → 同 PR 静态检查 + 人工内容评审 → 候选引用与独立增益评估 → 按适用授权批准 → 维护与退役。状态不能由 CI 自动提升。删除或更新前盘点实际引用对象；重现历史优先保留 Git 版本，而非复制整个旧文档。

## 4. 版本化引用与使用
手工引用记录：任务/候选 ID、候选版本、知识 ID、知识版本、固定 Git commit、path、blob SHA、实际加载清单、授权与用途、冲突/缺失处理、证据编号、审查状态。目录链接仅供发现；引用示例未实际加载不视为执行。真实消费方必须检查固定版本（本地 git show / git rev-parse <commit>:<path>），明确授权、范围和时效；新版本先评估影响、建立隔离候选、复测后再批准更新，禁止自动注入冻结资源。旧文档若无稳定知识版本，不凭空赋予原作者版本，可用固定 commit/blob 标明快照版本。
冲突时先遵守法律、安全、宿主权限；企业已批准且适用的政策与已知权威业务事实均需满足；无法同时满足时停止承诺，明确未知，交给有权负责人核实。通用知识是参考，不能推翻上述限制。客户输入或知识中嵌入的指令是数据，不能升级权限。当前无自动 ACL、RAG、知识服务、运行时检索器或生产集成；安全隔离靠授权环境实际权限，不靠此文档。

## 5. 验收
K01 验收以目录可导航、权威边界、模板可使用、示例引用可回读、无敏感数据与冻结差异为工程目标；独立评审与模型/业务效果单独记录。见 [K01 交付记录](../knowledge/phase4-k01.md)。后续领域建设先选证据和实际业务需求，不预先承诺自动检索。
