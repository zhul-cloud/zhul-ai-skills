# Domain Skills | 通用业务能力
销售方向十一项、知识工程六项与独立站两项已注册 Draft；行为验证未完成。
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 D["Domain Skills"] --> S["销售：初版"]
 D --> K["知识工程：Draft"]
 D --> P["采购：规划"]
 D --> M["营销：规划"]
 D --> W["独立站：Draft"]
 W --> W1["B2B 询盘站"]
 W --> W2["站点 SEO/GEO 检查"]
 W1 -.-> W2
 D --> O["经营管理：规划"]
 S --> R["客户背调"]
 S --> Q["客户价值判断"]
 S --> A["客户解读"]
 S --> E["英文回复"]
 S --> T["主动销售沟通"]
 S --> X["需求挖掘"]
 S --> F["销售跟进"]
 S --> B["异议处理"]
 S --> J["成交推进"]
 S --> V["客户开发"]
 S --> L["销售教练"]
 S -.-> N["其他销售专项：候选"]
```
## 客户背调协作
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A{"输入"} -->|公司信息或两者都有| R["客户背调：事实与证据"]
 A -->|仅询盘| Q["价值判断：身份待核实"]
 R --> G{"有询盘？"}
 G -->|有| Q
 G -->|无| O["背景报告与待核实项"]
 Q --> H["跟进建议及关键卡点"]
 O --> P["宿主渲染报告"]
 H --> P
```
| Skill | 职责 |
|---|---|
| [customer-research](customer-research/README.md) | 主体、行业、贸易记录、证据 |
| [customer-qualification](customer-qualification/README.md) | 采购背景、支付证据、意向、供应、跟进决策 |
| [customer-message-analysis](customer-message-analysis/README.md) | 来信翻译、证据化意图解读、回复策略、中文草稿 |
| [business-english-reply](business-english-reply/README.md) | 已确认意图的商务英文表达 |
Core 方法参考：调查研究采集事实、批判性思维核验、苏格拉底式提问识别缺口、矛盾分析识别卡点、第一性原理分析需求、科学决策选择行动。非自动调用或程序依赖。
[迁移记录](../../research/analyses/customer-research-001.md) · [工作流](../../docs/customer-research-workflow.md) · [拟议企业配置](../../profiles/enterprise/fouwell/customer-research-v0.1.json)。手工交接，PDF 尚未适配，无自动 CRM 写入及真实客户验证。

## 标准输出
[客户背调报告契约](../../outputs/customer-due-diligence/README.md) 定义完整字段、模板与校验；有参考 Markdown/PDF 渲染器，尚未接入自动技能执行或完成实际报告验收。

## 沟通能力协作（概念、手工交接）
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 U{用户目标} -->|理解客户| A[客户解读]
 U -->|已有回复意图| E[英文回复]
 A -.->|可选：确认草稿与交易条件| E
 A --> C[中文草稿与策略]
 E --> R[可复制英文草稿]
```
两项独立 Domain Skill，无程序依赖；虚线为可选人工交接，不表示自动调用。品牌显示名仅文档使用。无实际外发或应用注册。[迁移记录](../../research/analyses/customer-communication-001.md)

## 主动销售沟通（候选）
[本轮隔离文本修订候选](../../evals/skill-review-repair-001/README.md)。
[sales-conversation](sales-conversation/README.md) — 五维话题、七类目的、关系建设、机会发现及下一行动；不承担翻译或多日跟进节奏。可选手工交接客户解读与英文回复，尚未接入销售助手冻结 MVP。

[Sales Discovery](sales-discovery/README.md) — 明确需求、关键缺口及关联机会验证；与销售沟通互补，独立 Draft，未接入冻结 MVP。

[Sales Follow-up](sales-follow-up/README.md) — 跨轮次时机、价值、节奏、暂停与激活，HCQC；未集成冻结 MVP。

[Objection Handling](objection-handling/README.md) — 明确异议的核实、解决路径和HCQC；未集成冻结 MVP。

[Deal Closing](deal-closing/README.md) — 真实成交信号、四维就绪、授权交接及HCQC；未集成冻结 MVP。

[Customer Development](customer-development/README.md) — 新客开发、沉睡激活、老客增长与四维价值匹配；未集成冻结 MVP。

[Sales Coaching](sales-coaching/README.md) — 学习型复盘、合成陪练、复训与行为证据；未集成冻结 MVP。

## Knowledge Engineering · 知识工程（Draft）
[Knowledge Collector · 知识采集](knowledge-collector/README.md) — 单独使用或手工交接；无自动调用。

[Knowledge Evaluator · 知识价值评估](knowledge-evaluator/README.md) — 单独使用或手工交接；无自动调用。

[Knowledge Analyzer · 知识分析](knowledge-analyzer/README.md) — 单独使用或手工交接；无自动调用。

[Knowledge Distiller · 知识蒸馏](knowledge-distiller/README.md) — 单独使用或手工交接；无自动调用。

[Knowledge Reviewer · 知识评审](knowledge-reviewer/README.md) — 单独使用或手工交接；无自动调用。

[Knowledge Publisher · 知识资产登记](knowledge-publisher/README.md) — 单独使用或手工交接；无自动调用。

[KE-001](../../evals/knowledge-engineering-001/README.md) · 真实独立测试未执行，登记不等于采用/发布。

[SR-001 审查修订候选](../../evals/skill-review-repair-001/README.md)：隔离 Draft 对照；既有注册版本、知识资产、冻结和运行规则不变，行为验收未执行。

## 独立站（概念、手工交接）
| Skill | 职责 |
|---|---|
| [b2b-inquiry-site](b2b-inquiry-site/README.md) | 用企业确认的真实资料规划并生成询盘型静态独立站 |
| [site-seo-geo-audit](site-seo-geo-audit/README.md) | 对静态站文件离线检查，给出 SEO 与 GEO 就绪分 |

两项独立 Domain Skill，没有注册的硬依赖；图中虚线为建站后的手工交接，不表示自动调用。评分脚本只读本地文件、不联网。B2C 店铺不在当前范围。[研究记录](../../research/analyses/standalone-site-001.md)。
