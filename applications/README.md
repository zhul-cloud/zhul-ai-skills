# Applications | 业务应用中心
以用户目标命名，隐藏工程组合细节。首个 [烛龙客户背调](customer-due-diligence/README.md) 为 Draft。统一 [应用规范](../docs/application-standard.md)、[注册表](../registry/applications.json)；入口 [launch.py](launch.py) 仅支持精确名称解析及本地工作流转发，未接入 ChatGPT 自然语言触发或自动执行。
## 应用层架构

```mermaid
flowchart TD
 U["用户业务请求"]:::user
 D["Application Discovery & Routing<br/>应用发现与路由"]:::app
 R["Application Registry<br/>应用注册表"]:::app
 U --> D --> R
 N["自然语言意图识别<br/>规划中"]:::planned
 U -.-> N -.-> D
 subgraph AP["Business Applications · 业务应用"]
 direction LR
 A1["烛龙客户背调<br/>Draft · 已注册"]:::skill
 A2["烛龙客户解读<br/>Planned"]:::planned
 A3["烛龙客户开发<br/>Planned"]:::planned
 A4["烛龙英文回复<br/>Planned"]:::planned
 A5["烛龙销售成交<br/>Planned"]:::planned
 A6["烛龙智能询价<br/>Planned"]:::planned
 A7["烛龙经营复盘<br/>Planned"]:::planned
 end
 R --> A1
 R -.-> A2 & A3 & A4 & A5 & A6 & A7
 W["Workflow Engine<br/>人工交接 MVP"]:::workflow
 A1 --> W
 classDef user fill:#f1f5f9,stroke:#64748b,color:#334155
 classDef app fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
 classDef workflow fill:#ede9fe,stroke:#9333ea,color:#581c87
 classDef skill fill:#ccfbf1,stroke:#0d9488,color:#134e4a
 classDef planned fill:#f8fafc,stroke:#94a3b8,color:#475569,stroke-dasharray:5 4
```

蓝色：应用入口与注册表；青色：已注册的 Draft 应用；紫色：工作流；灰色虚线：规划能力。实线表示当前参考实现的接口关系，不代表已在 ChatGPT 安装或完成业务验证。规划应用未注册、不可调用。

## 应用目录

| 规划名称 | 工程 ID | 状态 |
|---|---|---|
| 烛龙客户背调 | customer-due-diligence | draft |
| 烛龙客户解读 | customer-interpreter | planned |
| 烛龙客户开发 | customer-development | planned |
| 烛龙英文回复 | english-reply | planned |
| 烛龙销售成交 | deal-closer | planned |
| 烛龙智能询价 | procurement-inquiry | planned |
| 烛龙经营复盘 | business-review | planned |
只有首个应用已注册，规划名称不产生可调用入口。
