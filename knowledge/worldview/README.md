# ZHUL Worldview | 烛龙共享认知底座 v1.0.0
状态：负责人授权设计，开发分支，未通过独立行为验收。源自用户提供的四模块《世界观底座 v1.0》及随后认可的六模块扩展。不是独立 Skill、政治信条、心理诊断或运行时强制依赖。区别于领域知识：提供跨领域的判断视角；执行方法复用现有 Core Skills，专业任务服从领域规范。
| 模块 | 主问题 | 文档 |
|---|---|---|
| Strategic Wisdom | 方向与主要矛盾 | [战略智慧](strategic-wisdom.md) |
| First Principles | 必要事实与本质 | [第一性原理](first-principles.md) |
| Human Nature | 动机、利益与人的感受 | [人性洞察](human-nature.md) |
| Business Essence | 创造和交换价值 | [商业本质](business-essence.md) |
| Systems Thinking | 整体与反馈 | [系统思维](systems-thinking.md) |
| Practice & Evolution | 验证与修正 | [实践与进化](practice-and-evolution.md) |
[共同决策原则](decision-principles.md) · [来源及改编说明](source-notes.md) · [版本引用协议](../../docs/worldview-reference-standard.md) · [WV-001](../../evals/worldview-001/README.md)
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 W["Worldview：共享判断视角"] -.-> C["Core Skills：通用思考方法"]
 W -.-> K["领域知识：Sales / 其他规划领域"]
 C -.-> S["Domain Skills：执行能力"]
 K -.-> S
 S -.-> A["应用候选"]
 A -.-> E["独立验证与反馈"]
 E -.-> W
```
虚线为概念参考，不代表已接入应用。按任务需要选择视角，不要求每轮运行六模块。已部署资产固定版本；更新底座须对引用候选执行影响分析与回归，再经批准更新，不自动改变已部署行为。
