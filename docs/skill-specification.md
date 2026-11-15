# ZHUL AI Skill Specification v1.2

九项强制原则：模块化 Modular、标准化 Standardized、可复用 Reusable、可组合 Composable、可进化 Evolvable、自描述 Self-Describing、自文档化 Self-Documenting、可验证 Verifiable、可追溯 Traceable。每个技能必须单一职责、统一结构、避免企业硬编码、显式依赖、版本可追溯。

## 必须项
目录名与 name 一致（小写 kebab-case）；SKILL.md 使用 YAML frontmatter，至少包含 name、description（说明能力及触发条件）。正文包含目标、触发与不适用场景、输入、原则、工作流、决策规则、输出、质量门槛及停止条件。依赖、版本、状态在 registry/skills.json 中声明。至少一个正例和一个反例测试场景。复杂技能按需增加 references、examples、scripts。避免在主文件复制大段参考资料。

## 质量门槛
无虚构事实；缺失信息显式标记；关键假设可验证；决策规则可执行；无敏感数据；依赖存在且无环；最少权限；输出与目标一致。测试包含正常、边界、非触发场景。静态校验不代表行为测试通过。

## 版本
SemVer：破坏性变更 major，新增兼容功能 minor，修复 patch。注册表与变更记录同步。草稿不得标记为 verified，未经实测不得宣称通过。发布前评审并生成可安装包（依据目标平台）。

## 研发与兼容
Research First、Reuse First、Contract First、Evidence Driven。按 [开放能力复用策略](open-capability-strategy.md) 优先评估 Adopt/Adapt/Distill/Build；允许合法直接采用成熟 Skill，仍须满足本规范、固定上游版本/许可、输入输出/权限、依赖与独立行为评估。实际注册的名称、版本和路径不隐式指向浮动上游；更换实现须经回归与批准，不改冻结基线。遵从 Agent Skills 格式：name 最长64字符，description 非空且最长1024字符；资源按需读取。外部来源记录在 research 与 upstream registry，版本和许可需核实。Meta 为横向研发层，依赖约束见架构。行为验证采用独立基线对照；发布门槛见 skill-lifecycle.md。

## 面向人的文档
新增技能提供同目录 README.md，说明定位、使用场景、能力边界及相关技能链接。同步所属层 README 的能力地图；涉及组合时区分概念关系、注册计划和宿主实际执行。版本与状态以注册表为准；行为规则只在 SKILL.md 维护，不复制全文。

遵循 [工程原则](engineering-principles.md) 与 [文档规范](documentation-standard.md)，静态文档检查纳入 CI。重大决策记录 ADR；不以文档替代行为证据。

## 输出契约
复杂稳定交付物遵循 [Output Contract](output-contract-standard.md)，独立版本化字段、语义、顺序、模板、示例及验证，不强制简单技能增加文件。

## 输入契约
复杂稳定业务输入遵循 [Input Contract](input-contract-standard.md)，按业务场景定义独立 Schema、来源、最低执行条件、清洗与验证、路由；简单任务无需强制结构化。输入与输出契约独立版本化，不把输入数据当作授权或事实核实。

## 对客沟通质量
新增或修订的对客沟通技能须落实 [Human Communication Standard v1.0](human-communication-standard.md)，提供真实性、商业语义保真、渠道/关系适配和自然度验收；不改变已冻结版本，候选通过独立对照后再集成。

## 知识沉淀
新增或修订领域技能按 [知识资产规范](knowledge-standard.md) 沉淀/复用核心思想、方法、模型、指南与案例；记录知识增量或无需新增的理由，不重复维护行为规则。
