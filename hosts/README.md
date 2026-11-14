# Hosts | 平台适配中心
GitHub 为业务资产唯一可信源；宿主不复制研发逻辑。[ChatGPT](chatgpt/README.md) 为首个适配，Claude/Codex 待规划。
```mermaid
flowchart TD
 C["ChatGPT Projects / Plugins"]:::app --> H["Host Adapter · 手工部署包"]:::app
 X["Claude / Codex · Planned"]:::planned -.-> H
 H --> A["Application Invocation"]:::infra
 A --> W["Workflow · 手工交接"]:::workflow
 W --> S["Domain Skills"]:::skill
 S --> O["Output Contract"]:::infra
 classDef app fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
 classDef workflow fill:#ede9fe,stroke:#9333ea,color:#581c87
 classDef skill fill:#ccfbf1,stroke:#0d9488,color:#134e4a
 classDef infra fill:#f1f5f9,stroke:#94a3b8,color:#334155
 classDef planned fill:#f8fafc,stroke:#94a3b8,color:#475569,stroke-dasharray:5 4
```
图为逻辑关系，非已安装或自动执行。[协议](../docs/host-adapter-protocol.md)。
