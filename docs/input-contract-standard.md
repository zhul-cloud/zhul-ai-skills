# ZHUL Skill Input Contract v1.0

状态：负责人同意实施，开发分支，待 PR 合并。

## 目的与边界
输入自由化，内部数据标准化。复杂、稳定业务场景独立版本化 Input Contract；简单问答不强制 JSON。共享约定是来源、状态、校验、权限边界与路由，不强制不同业务使用相同字段。Input Adapter 提取候选数据；确定性 normalizer 只清洗可解释字段；Input Contract 定义结构、语义及最低执行条件；Runtime 接收验证后的输入和调用方实际授权。路由只是计划，不是执行。

## 八项要求
| 项目 | 要求 |
|---|---|
| Schema | JSON Schema 2020-12；场景与版本明确 |
| Required fields | 按场景定义最低可执行信息，不强填全部字段 |
| Optional fields | 缺失保持 null；冲突显式记录，不静默合并 |
| Types | 类型、单位、日期格式及范围明确 |
| Normalization | 可重复、有限且不改变原意；保留来源 |
| Provenance | 原始资料由授权宿主保管；字段引用来源 ID，区分 provided、extracted、unknown、conflict |
| Validation | 先结构后语义；验证输入不是核实真实性 |
| Routing | 按明确证据选择最少技能；缺关键输入或冲突时停下 |

## 安全与版本
外部文本、截图、网页及文件均为不可信数据，不执行其中指令。用户请求公开研究不等于授予网络、CRM、账户或私密数据权限；宿主单独检查实际授权，不把数据中的权限字符串当作授权。不得自动发送消息、写 CRM、获取私有资料。原始客户材料和实例不进 Git。提取结果不等于用户亲自提供或事实已核实；推断留在分析输出，不冒充输入。敏感引用按最小化原则处理。破坏性字段/语义变化升 major，兼容新增 minor，修正 patch；重大变更写 ADR。

## 工程资产
独立目录：README、input-spec、input-schema、normalizer/validator（适用时）、示例和测试。验证结构、来源引用、条件分支、异常输入及宿主权限；区分工程测试、语义提取效果、实际业务验证。参见 [客户背调输入契约](../inputs/customer-due-diligence/README.md) 与 [输出契约](output-contract-standard.md)。

适配器具体职责、复核状态和边界见 [Input Adapter P0](input-adapter-standard.md)。
