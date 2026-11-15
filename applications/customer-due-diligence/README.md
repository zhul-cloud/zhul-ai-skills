# 烛龙客户背调 | ZHUL Customer Due Diligence
版本 v0.1.0 Draft；面向 B2B 业务员，核查客户真实背景、采购需求与跟进价值。别名：客户背调、客户背景调查、客户调查、背调客户。工程 ID customer-due-diligence。
## 应用架构与技能协作

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A["烛龙客户背调<br/>Customer Due Diligence"]:::app
 I["Input Adapter & Contract<br/>输入适配与标准化"]:::infra
 A --> I
 subgraph W["Workflow Engine · 人工交接 MVP"]
 direction TB
 G["Input Review Gate<br/>人工输入复核"]:::gate
 R{"输入路由"}:::workflow
 S1["Customer Research<br/>客户真实性与背景调查"]:::skill
 S2["Customer Qualification<br/>客户价值判断"]:::skill
 H["人工或宿主提交报告 JSON<br/>自动模型执行未接入"]:::gate
 G --> R
 R -->|仅公司或完整| S1
 R -->|仅询盘| S2
 S1 -.->|完整场景交接| S2
 S1 -.->|仅公司| H
 S2 -.-> H
 end
 I --> G
 O["Output Contract & Renderer<br/>报告校验与渲染"]:::infra
 H --> O
 subgraph F["Deliverables · 交付物"]
 direction LR
 M["Markdown"]:::infra
 P["PDF"]:::infra
 J["JSON"]:::infra
 end
 O --> M & P & J
 V["Delivery Review<br/>人工内容与页面复核"]:::gate
 M & P & J --> V
 classDef app fill:#EAF0FF,stroke:#2455D6,color:#17233E
 classDef workflow fill:#F1ECFF,stroke:#6941C6,color:#17233E
 classDef skill fill:#E8F8F5,stroke:#087D79,color:#17233E
 classDef infra fill:#F0F3FA,stroke:#64748B,color:#17233E
 classDef gate fill:#FFF3D9,stroke:#975711,color:#17233E
```

青色为 Domain Skill（Draft），黄色为人工交接与复核门禁；虚线为人工技能交接关系，不表示自动调用。输入有冲突或不足时暂停；报告未生成为 PDF 或未复核时不宣称完整交付。

## 使用场景
公司名、网址、邮箱、询盘或两者组合。自然语言设计示例：“烛龙客户背调，帮我调查 Example Automation Ltd.”、“客户背调：分析这条询盘”。这些是未来宿主触发示例，当前 CLI 仅精确解析独立应用名称；不支持整句路由。
## 本地调用
从仓库根目录安装 outputs/customer-due-diligence/requirements.txt。
```sh
python3 applications/launch.py list
python3 applications/launch.py resolve "客户背调"
python3 applications/launch.py start "烛龙客户背调" --kind text --source inputs/customer-due-diligence/examples/inquiry.txt --out /tmp/zhul-app-run --allow-draft
```
后续按 [工作流说明](../../workflows/customer-due-diligence/README.md) 人工确认输入、执行技能交接、导入报告和生成文件。输出 Markdown、PDF、结构化 JSON 及人工复核记录。缺证据暂缓评分；拟议企业政策未批准。仅本地 MVP，不自动查询网络、不发消息、不写 CRM、无 ChatGPT 安装。真实业务验收未执行。

## 显式调用协议（Draft）
从仓库根目录：
```sh
python3 applications/invoke.py discover --allow-draft
python3 applications/invoke.py plan '调用客户背调' --kind text --source inputs/customer-due-diligence/examples/inquiry.txt --plan /tmp/zhul-invoke.json --allow-draft
python3 applications/invoke.py dispatch '调用客户背调' --kind text --source inputs/customer-due-diligence/examples/inquiry.txt --plan /tmp/zhul-invoke.json --out /tmp/zhul-invoke-run --allow-draft --confirm
```
计划不会执行。确认启动仅进入工作流输入复核阶段；源文本不得作为命令；任意自然语言分类未接入。参见 [协议](../../docs/application-invocation-protocol.md)。

## ChatGPT 平台试验
[手工 Project 部署包](../../hosts/chatgpt/README.md)；与本地工作流验证分开，未安装或实测。
