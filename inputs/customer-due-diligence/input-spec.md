# Customer Due Diligence Input Specification v1.0.0 (draft)

## 业务输入
公司：公司名、网站、国家、联系人、邮箱、电话、WhatsApp。询盘：原文、渠道、产品行（品牌、型号、正整数数量）、要求到货日期。上下文：客户及报价历史。字段统一为 value/source_ids/status；unknown 与 conflict 必须 null，conflict 至少两个不同来源，provided/extracted 必须有值与来源引用。source.reference 是授权宿主可追溯引用或虚构示例标识，不要求把原文、路径或客户资料写入仓库。宿主须保留原始数据，并处理冲突；不能把推断作为提取事实。

## 标准化
只接受已映射的结构化候选 JSON；缺字段时补 unknown，拒绝未知键、错误类型、非法枚举及无来源值。去除字段首尾空白（询盘原文保留内部与首尾字符、空白文本转 unknown 仅当无来源状态）；邮箱只降域名大小写，网址只接受 http/https、无用户名密码，域名小写，不移除路径/查询，不自动访问。电话保持原格式，不猜国家区号；品牌型号保留大小写与标点，数量只接收正整数，日期严格 YYYY-MM-DD，不猜相对日期。网站必须含有效域名或 IP 格式（结构检查非真实性）。资料不自动抓取。

## 路由
| 模式 | 最低条件 | 计划 |
|---|---|---|
| full | 公司名/网站/邮箱至少一项 + 询盘原文或至少一项非空产品描述 | customer-research → customer-qualification |
| company_only | 仅主体线索 | customer-research |
| inquiry_only | 仅有效询盘 | customer-qualification，身份待核实 |
| insufficient_input | 两类线索都没有 | needs-input |
| conflict | 任一冲突字段 | needs-input，先消歧 |

邮箱只是主体搜索线索，不证明公司存在；个人邮箱需进一步消歧。仅数量、国家、联系姓名或空白字符串不构成主体/询盘。产品行不是独立客户。任一显式冲突保守停止，后续可细化非关键字段冲突策略。任何需要网络研究的计划仍需宿主授权核查，不执行工具；无授权仅可分析已给数据。路由计划不是 Core planner 的新增执行器。输出格式默认 Markdown/PDF，PDF 缺失或未复核不声称完成；选项属于请求，不是授权。

## 验证
JSON Schema + 语义检查（来源、日期、URL、状态、数量、路由）；不验证真实企业、邮箱可投递性、权限真伪。完整报告沿用 [输出契约](../../outputs/customer-due-diligence/README.md)。P0 有限文本适配器将明确标签、独立主体线索、明显询盘和候选产品映射为此结构；复杂语义提取、原始截图/OCR、批量解析仍待开发。适配器复核状态独立于 Schema 路由，宿主不得绕过。
