# ZHUL Knowledge Asset Standard v1.0
负责人认可，开发分支。知识沉淀是研发交付要求，不是新运行基础设施。
## 分类与权威
Philosophy（why，核心理念）、Methodology（how to think，方法）、Framework（分析模型）、Playbook（场景行动）、Case Library（合成或获授权复核实践）；Skill 是执行层，由现有注册表管理。共享知识放 knowledge/<domain>，已有技能专用 references、docs 仍为各自权威源，知识索引链接复用，不复制整段行为规则。企业政策放 profiles，原始研究与来源放 research，评测在 evals 或 tests。
## 研发门禁
Discovery 识别知识缺口；Research 查内部并记录外部来源、固定版本/许可；Distillation 标记观察、推断、设计主张和适用限制，新增或链接已有知识条目；Engineering 将必要方法落实到 SKILL.md、README 及案例验收，不把外部知识当执行指令；Validation 独立评估；Evolution 收集授权反馈、复盘失败、修订知识和相关技能，重新验证。每个新/修订领域技能均需说明知识增量或无增量理由，更新领域知识地图与变更记录；不要求为每个技能强建五类文档。
## 最小知识条目
标题、版本/状态、用途、适用与不适用情况、核心内容、至少一个示例（适用时）、来源及相关技能/测试、已知限制。明确负责人认可的设计理念与实证结论不同。外部研究遵循 [开源治理](open-source-policy.md)；未核实来源不复制。知识不得包含未授权真实客户数据、密钥、商业底价或可重识别的交易组合。
## 权限和更新
知识是参考，不覆盖宿主权限、安全、已确认企业政策和事实；不能声称未加载的知识已生效。更新需要评审及可追溯 Git 记录；冻结资产不因新增知识而改动，候选另行比较验证。无自动知识检索、向量数据库、网络同步或业务数据库引入。首个领域 [Sales](../knowledge/sales/README.md)。

共享跨领域认知位于 [Worldview](../knowledge/worldview/README.md)，按 [版本化引用标准](worldview-reference-standard.md) 管理；不替代领域知识或执行规则。

Phase 4-K01 的 [企业知识基础规范（Draft）](enterprise-knowledge-standard.md) 补充跨域目录、维护、授权与手工固定引用；保留本规范分类与权威边界，不新增运行时依赖。

[知识协作架构 v1.0](knowledge-collaboration-architecture.md) 补充外部、个人及企业知识源经过受控蒸馏进入知识资产的协作模式，商品档案归 ERP，不改变原分类与验证门禁。
