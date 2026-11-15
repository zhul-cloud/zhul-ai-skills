# Sales Phrase Candidate Reuse Map v0.1

状态：Draft · 自动主题映射 + 人工边界判断 · 未批准

本表把 16 个话术方法候选与现有销售资产对照。关键词命中只用于定位，不能证明语义等价或内容质量。

| Candidate | Provisional disposition | Existing assets to review | Reason / next action |
|---|---|---|---|
| PH-01 | reuse | `sales-discovery`, lifecycle map, proactive inquiry | 现有需求澄清覆盖充分；只补来源索引 |
| PH-02 | increment | sales-conversation, sales-coaching | 可补“错误更正与事实修复”边界，需 HCQC |
| PH-03 | reuse + increment | objection-handling, objection playbook | 方法已存在；补供应商无货时的证据和替代选项 |
| PH-04 | reuse | sales-follow-up | 不新增节奏；只保留具体问题和停止条件 |
| PH-05 | increment | objection-handling | 样品收费边界较具体，需企业政策和授权确认 |
| PH-06 | conflict / increment candidate | sales-follow-up, logistics references | 补计费重量证据；原多退少补规则须另行批准，未授权不承诺 |
| PH-07 | increment | sales-follow-up, deal-closing | 补物流未知状态、下一次检查和降级路径 |
| PH-08 | reuse + increment | objection-handling, sales-follow-up | 复用异议框架，补一次性更新和替代方案 |
| PH-09 | reuse + policy gate | deal-closing, sales-follow-up | 付款跟进已有能力；所有金额、日期、催收边界需政策确认 |
| PH-10 | reuse + policy gate | objection-handling, deal-closing | 复用投诉处理；退款、赔偿和升级必须由授权事实支持 |
| PH-11 | reuse | customer-development, sales-conversation, deal-closing | 现有客户关系和复购知识覆盖；不新增催单脚本 |
| PH-12 | increment | customer-development, conversation model | 可补贸易公司身份的透明解释，禁止未经证实的保障承诺 |
| PH-13 | conflict / policy gate | deal-closing, objection-handling | 账期、担保、分批与预付款方案均需具体授权，暂不进入通用执行规则 |
| PH-14 | increment + policy gate | deal-closing, objection-handling | 补合同遗漏的纠错流程；不使用扣货或威胁话术 |
| PH-15 | reject as script / retain principle | customer-development, sales-conversation | 可保留数据化、情景化沟通原则；拒绝利用战争或汇率恐惧促单 |
| PH-16 | reuse | sales-follow-up, proactive inquiry journey | 现有暂停、尊重节奏和再判断规则覆盖 |

## Proposed next distillation batch

优先处理 5 个有明确增量、且可以脱离具体客户事实的候选：`PH-02`、`PH-05`、`PH-06`、`PH-07`、`PH-12`。每个候选先生成一个合成场景、一个安全示例和一个停止条件，再进行 HCQC 与独立内容评审。

暂缓 `PH-09`、`PH-10`、`PH-13`、`PH-14`，直到企业付款、售后、合同和争议政策明确。`PH-15` 不作为话术沉淀，只保留风险审查结论。

## 本轮交付

五个优先增量已形成 [合成示例 001](playbooks/phrase-examples-001.md)，含场景事实、中英文条件稿、停止条件和开发者 HCQC 自查。本轮候选编辑完成；独立内容评审、许可核验及真实模型增益仍待执行。未修改任何 Skill 或冻结指令。

## R02 补充复核
[16项逐条语义对照](../phase4-k03-review.md) 以实际回读的 Draft Skill 为依据，优先复用 PH-03/08 现有规则，五类教学候选不等于新 Skill。该表保留原初判历史，具体处置以补充记录为准；源级核验与独立评审仍开放。
