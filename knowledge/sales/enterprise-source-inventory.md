# Enterprise & Sales Source Intake · 企业与销售知识源盘点
Phase 4-K02 · Draft intake plan. ID K-ENTERPRISE-001. Fouwell 首个企业实践候选，不是企业政策或公开授权。维护负责人 unknown，审批 unknown，效果 not-run。原始资料保留原授权企业环境，仓库仅记录非敏感的资产类别、公开可存已有研发衍生文档及缺口；不保存原始文件、私有路径、真实客户数据、内部报价或批准凭据。

## 企业知识与规则的最小采集清单
| ID | 资产类别 | 当前可核对状态 | 确认事项 / 所需权威来源 |
|---|---|---|---|
| ES-01 | 企业身份、产品与服务 | [PX-03](../../applications/sales-assistant/personalization-spec.md) 字段候选；无获批生产配置 | 负责人确认公司介绍、服务能力、适用范围；每项声明有证据 |
| ES-02 | 新商机销售 SOP | [主动询盘旅程](methodology/proactive-inquiry-journey.md) 已蒸馏；完整权威 SOP 未确认 | 现行版本、客观状态/动作/质量/推进条件、适用业务对象 |
| ES-03 | 销售行动指南与培训 | [场景指南](playbooks/README.md)、[案例](cases/README.md) 为通用 Draft | 真实企业指南版本、案例授权、维护者与培训目标 |
| ES-04 | Order Fulfillment | [用户旅程 J08](../../applications/sales-assistant/user-journey.md) 沟通设计；完整 SOP 未确认 | 实际收款/发货/验收证据、责任角色、异常交接 |
| ES-05 | After-sales & Review | JY-02 合成走查 | 投诉、质保、退换、评价及复盘的批准流程；不替代正式政策 |
| ES-06 | Customer Growth & Repurchase | [客户开发知识](methodology/customer-development.md) 与开发指南；完整企业 SOP 未确认 | 客户经营授权、关系与交易边界、新需求交接、实际版本 |
| ES-07 | Outbound Sales | 客户开发通用 Draft | 目标客户定义、允许渠道与联系权限、停止条件及合规要求 |
| ES-08 | 商务政策与评分 | [Fouwell 配置提案](../../profiles/enterprise/fouwell/README.md) | 价格/折扣、付款、交期、质保、评分等实际生效审批及范围；不得从模板推知现行规则 |
| ES-09 | 跟进与 CRM 管理口径 | [跟进提案](../../profiles/enterprise/fouwell/sales-follow-up-policy-proposal.md) 未批准 | 节点定义、适用阶段、例外、结束与停止规则、CRM 外部权威 |
| ES-10 | 实践与复盘 | 合成示例、授权范围内的已有实践蒸馏 | 允许复用的经验、失败样本、证据及脱敏复核；不搬运原始对话 |

本次仅记录类别及仓库内证据，并非企业已批准、已完整取得或可分发的来源清单。外部/私有候选资料只有经过用户确认当前版本、用途、许可及脱敏复核后，才可决定是否在本仓库新增非敏感知识衍生条目。不要自动接入文件服务或读取整个企业资料库。

## Intake worksheet (manual)
每项候选确认稳定资产 ID、权威存放位置（只在授权环境记敏感链接或路径）、文件标题与版本、维护角色及实际负责人、适用范围、批准/生效时间、许可与脱敏状态、现有重复/冲突、拟蒸馏的通用方法、不得入库内容及验收计划。历史版本冲突由负责人确认，不按文件日期自动认定权威。未批准企业政策留 profiles 的提案或授权环境，不写进通用 Skill。真实业务事实由外部权威系统提供。
采用的仓库内资料保留原文及 Git 固定引用；新候选知识按 [条目模板](../../templates/knowledge-asset-template.md) 审查。无来源或未授权时只保留缺口。

## 本轮权威确认（2026-11-15）
负责人指定五套 Fouwell v1.0 SOP 与简洁版总图为销售业务权威源。ES-02、ES-04–07 当前来源版本已确认；ES-03 其中工作簿的培训示例可定位，独立行动指南权威版本仍待核对；ES-01、08–10 不因此获得额外授权。详见 [权威记录与35阶段索引](../../profiles/enterprise/fouwell/sales-sop-authority.md)。原始文件不入 Git，尚无批准的运行绑定；内部编号差异与专门 Gate 需核对，维护人/生效范围细节仍待确认。

负责人进一步确认“按详细Excel为准”：五份 v1.0 详细工作簿为唯一 SOP 权威源；简图仅用于展示，不能作为阶段、Gate 或触发规则依据。工作簿内部冲突仍需澄清。
