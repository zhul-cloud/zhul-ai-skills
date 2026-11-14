# GitHub Engineering | CI 与研发治理
```mermaid
flowchart TD
 A["开发分支"] --> B["PR"]
 B --> C["Validate skills：静态检查 / 离线测试"]
 C --> D["人工评审与行为证据"]
 D --> E["授权合并及发布"]
 E -.-> F["可选 Eval Lab：明确授权付费运行"]
```
[validate.yml](workflows/validate.yml) 在 push/PR 执行静态检查及离线测试。[eval-lab.yml](workflows/eval-lab.yml) 为单独的手动付费实验，需可信 main、环境密钥及明确授权。不要在 PR 中运行带密钥的不可信代码；不强推、不擅自发布。研发里程碑合并不等于正式发布，CI 通过不代表发布授权。

Validate skills 同时执行文档静态检查和对应离线单元测试，人工语义、渲染和行为验证仍独立。参见 [文档规范](../docs/documentation-standard.md)。
