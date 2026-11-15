# Applications | 业务应用中心
以用户目标命名，隐藏工程组合细节。首个 [烛龙客户背调](customer-due-diligence/README.md) 为 Draft。统一 [应用规范](../docs/application-standard.md)、[注册表](../registry/applications.json)；入口 [launch.py](launch.py) 支持精确名称，本轮 [invoke.py](invoke.py) 增加显式调用语法、发现、计划及确认门禁；未接入 ChatGPT 自然语言触发或自动模型执行。
## 应用层架构

```mermaid
flowchart TD
 U["用户业务请求"]:::user
 D["Application Discovery & Routing<br/>应用发现与路由"]:::app
 R["Application Registry<br/>应用注册表"]:::app
 U --> D --> R
 N["自由语言意图识别<br/>宿主待接入"]:::planned
 U -.-> N -.-> D
 subgraph AP["Business Applications · 业务应用"]
 direction LR
 A1["烛龙客户背调<br/>Draft · 已注册"]:::skill
 A2["烛龙销售助手<br/>Manual pilot · not registered"]:::planned
 A3["烛龙客户开发<br/>Planned"]:::planned
 A4["沟通模式 · 客户解读 / 英文回复<br/>Draft skills, not apps"]:::planned
 A5["烛龙销售成交<br/>Planned"]:::planned
 A6["烛龙智能询价<br/>Planned"]:::planned
 A7["烛龙经营复盘<br/>Planned"]:::planned
 A8["烛龙知识助手<br/>Manual pilot · not registered"]:::planned
 A9["烛龙内容助手<br/>Planned"]:::planned
 end
 R --> A1
 R -.-> A2 & A3 & A5 & A6 & A7
 U -.-> A8
 A8 -.-> A9
 A2 -.-> A4
 W["Workflow Engine<br/>人工交接 MVP"]:::workflow
 P["Invocation Plan<br/>版本/摘要与人工确认"]:::gate
 A1 --> P --> W
 classDef user fill:#f1f5f9,stroke:#64748b,color:#334155
 classDef app fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
 classDef workflow fill:#ede9fe,stroke:#9333ea,color:#581c87
 classDef skill fill:#ccfbf1,stroke:#0d9488,color:#134e4a
 classDef gate fill:#fef3c7,stroke:#d97706,color:#78350f
 classDef planned fill:#f8fafc,stroke:#94a3b8,color:#475569,stroke-dasharray:5 4
```

蓝色：应用入口与注册表；青色：已注册的 Draft 应用；紫色：工作流；琥珀色：确认门禁；灰色虚线：规划能力。实线表示当前参考实现的接口关系，不代表已在 ChatGPT 安装或完成业务验证。规划应用未注册、不可调用。

## 应用目录

| 规划名称 | 工程 ID | 状态 |
|---|---|---|
| 烛龙客户背调 | customer-due-diligence | draft |
| [烛龙销售助手](sales-assistant/README.md) | sales-assistant | manual-pilot Draft（未注册） |
| 烛龙客户开发 | customer-development | planned |
| 烛龙销售成交 | deal-closer | planned |
| 烛龙智能询价 | procurement-inquiry | planned |
| 烛龙经营复盘 | business-review | planned |
| [烛龙知识助手](knowledge-assistant/README.md) | knowledge-assistant | manual-pilot Draft（未注册） |
| [烛龙内容助手](content-assistant/README.md) | content-assistant | manual-pilot Draft（未注册） |
只有首个应用已注册，规划名称不产生可调用入口。客户解读与英文回复作为销售助手的两个模式及独立 Domain Skills，不再预设为两个单独应用。

## 应用调用协议
[Application Invocation Protocol](../docs/application-invocation-protocol.md) · [调用程序](invoke.py)。支持精确名称、调用/使用前缀，命令与业务资料独立。默认发现仅展示 verified/released；Draft 试验显式 opt-in。计划与实际 dispatch 分离；调用成功仅表示本地工作流启动。

[知识助手手工试用](knowledge-assistant/manual-pilot.md)：独立候选 reference planner，不属于现有注册/dispatch；无宿主安装或真实行为证据。

[烛龙知识助手应用架构图](../docs/assets/architecture/knowledge-assistant-architecture.svg) · 手工 Draft、按需能力编排与独立审核门禁；详见 [应用入口](knowledge-assistant/README.md)。

[K05 烛龙内容助手](content-assistant/README.md) · [应用架构图](../docs/assets/architecture/content-assistant-architecture.svg) · 未注册或实际宿主验收。
