# ZHUL Skills 能力全景
面向人的导航；执行规则以 SKILL.md 为准，版本和状态以注册表为准。
当前 40 个 Draft：Core 12、Domain 19、Meta 9；Enterprise 尚无注册技能。
## 总体架构
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 E["Enterprise 企业专属：政策、SOP、配置"] --> D["Domain 业务：销售、知识工程、采购、营销、管理"]
 D --> C["Core 思维：认识、分析、战略、实践"]
 E --> C
 M["Meta 研发工厂"] -.->|研发服务| C
 M -.->|研发服务| D
 I["Factory / Eval / Runtime"] -.-> M
```
实线表示允许依赖方向，虚线表示研发服务；并非当前全部已实现。
## 阅读入口
| 层 | 能力地图 |
|---|---|
| Core | [核心思维架构及协作](core/README.md) |
| Domain | [业务能力地图](domain/README.md) |
| Enterprise | [企业能力与配置](enterprise/README.md) |
| Meta | [技能工厂](meta/README.md) |
## 使用原则
简单任务直接完成，一个技能足够则不组合；组合最多三步，明确上下文、授权和停止条件。当前 Runtime 仅编译 Core 计划，不执行模型或自动安装。Draft 仅供显式试验。
[架构](../docs/architecture.md) · [运行协议](../docs/skill-runtime-protocol.md) · [组合协议](../docs/skill-composition-protocol.md) · [技能注册表](../registry/skills.json) · [组合注册表](../registry/compositions.json)

[烛龙销售跟进](domain/sales-follow-up/README.md) — 时机、价值、节奏、反馈；Draft。

[烛龙异议处理](domain/objection-handling/README.md) — 明确顾虑、证据与授权解决路径，Draft。

[烛龙成交推进](domain/deal-closing/README.md) — 成交信号、就绪门槛、承诺和交接，Draft。

[烛龙客户开发](domain/customer-development/README.md) — 客户画像、价值匹配、开发与增长，Draft。

[烛龙销售教练](domain/sales-coaching/README.md) — 行为复盘、陪练与复训，Draft。

[烛龙 B2B 询盘站](domain/b2b-inquiry-site/README.md) — 用真实资料生成询盘型静态独立站并评分，Draft。

[烛龙站点 SEO/GEO 检查](domain/site-seo-geo-audit/README.md) — 对静态站文件离线给出 SEO 与 GEO 就绪分，Draft。

[知识工程六项 Draft](domain/README.md) · [KE-001](../evals/knowledge-engineering-001/README.md)，非运行时已绑定能力。
