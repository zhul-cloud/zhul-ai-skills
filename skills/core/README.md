# Core Skills | 核心思维能力
12 个独立技能，全部 Draft。能力地图不是强制执行链。
## 1. 核心思维架构
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 Z["ZHUL Thinking Skills"]
 Z --> A["认识与求真"]
 Z --> B["分析与洞察"]
 Z --> C["战略与决策"]
 Z --> D["实践与进化"]
 A --> A1["苏格拉底式提问"]
 A --> A2["批判性思维"]
 A --> A3["调查研究"]
 B --> B1["第一性原理"]
 B --> B2["系统思维"]
 B --> B3["根因分析"]
 B --> B4["矛盾分析"]
 C --> C1["科学决策"]
 C --> C2["战略思维"]
 C --> C3["资源聚焦"]
 D --> D1["实践思维"]
 D --> D2["自我纠偏"]
```
## 2. 技能选择矩阵
| Skill | 核心问题 | 输出 | 场景 | Router intent |
|---|---|---|---|---|
| [苏格拉底式提问](socratic-questioning/README.md) | 问题是否问对？ | 澄清目标和假设 | 询盘多但成交少 | diagnose |
| [批判性思维](critical-thinking/README.md) | 主张有证据吗？ | 证据判断 | 供应商宣传核验 | verify-claim |
| [调查研究](investigation-research/README.md) | 缺哪些一线事实？ | 调查计划 | 调查失单 | gather-evidence |
| [第一性原理](first-principles/README.md) | 哪些条件真正必要？ | 重建方案 | 是否需要微服务 | redesign |
| [系统思维](systems-thinking/README.md) | 各部分如何影响？ | 系统地图和干预 | 报价积压 | analyze-system |
| [根因分析](root-cause-analysis/README.md) | 偏差由什么造成？ | 因果假说及验证 | 成交率下降 | investigate-cause |
| [矛盾分析](contradiction-analysis/README.md) | 当前主要制约关系？ | 主次关系和变化条件 | 增长与现金流 | analyze-contradictions |
| [科学决策](decision-making/README.md) | 哪个选项更适合？ | 条件性决策 | 供应商选型 | choose-option |
| [战略思维](strategic-thinking/README.md) | 长期目标如何实现？ | 阶段战略 | 建立市场优势 | plan-strategy |
| [资源聚焦](resource-concentration/README.md) | 有限资源投向哪里？ | 配置及复盘条件 | 产品线取舍 | focus-resources |
| [实践思维](practice-driven-thinking/README.md) | 怎样验证假设？ | 最小实验 | 报价模板试点 | test-in-practice |
| [自我纠偏](self-correction/README.md) | 反馈后修正什么？ | 修正记录 | 预测与结果不符 | correct-judgment |
## 3. 思维技能协作关系
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A["澄清问题 / 调查研究"] --> B["批判性思维：证据检验"]
 B --> C["根因 / 系统 / 矛盾分析"]
 C --> D["第一性原理 / 战略思维"]
 D --> E["科学决策 / 资源聚焦"]
 E --> F["实践思维"]
 F -->|真实结果| G["自我纠偏"]
 G -.->|另行发起| A
```
这是概念互补图，不是固定依赖或自动调用链。仅选必要技能；批判性思维与系统思维的正文明确简单执行/局部任务边界。
## 4. 已注册组合
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 subgraph T["thinking-decision"]
 S["苏格拉底式提问"] --> F["第一性原理"]
 end
 subgraph M["mao-methodology"]
 I["调查研究"] --> C["矛盾分析"] --> R["战略思维"]
 end
 subgraph P["strategy-practice"]
 X["资源聚焦"] --> Y["实践思维"] --> Z{"获得真实结果？"}
 Z -->|是| W["自我纠偏"]
 Z -->|否| H["停止等待"]
 end
 R -.->|另行启动，不自动衔接| X
```
组合为 Draft 编排计划，planner 不执行暂停、恢复或模型调用；其他组合仍是建议。
## 5. 来源与验证
[Thinking Pack](../../docs/thinking-skills-pack.md) · [毛选方法论包](../../docs/mao-methodology-pack.md) · [历史研究记录](../../research/analyses/mao-methodology-001.md) · [组合注册表](../../registry/compositions.json)。现代企业应用与历史原著分开，不套用政治动员或军事敌我逻辑。CI 不代表独立行为、宿主测试或发布通过。

[SR-001 审查修订候选](../../evals/skill-review-repair-001/README.md)：隔离 Draft 对照；既有注册版本、知识资产、冻结和运行规则不变，行为验收未执行。
