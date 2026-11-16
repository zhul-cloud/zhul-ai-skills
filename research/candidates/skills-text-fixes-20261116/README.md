# 技能文本修订隔离候选 · 2026-11-16

**未经行为复测，未替换冻结版本。** 本目录是获准准备的 Draft 研究候选；未注册、不分发、不是安装入口。本轮模型行为 **0 会话**，未获运行、集成或修改 freeze/pins 授权。

候选版本仅在各候选 README 维护。

| 发现 | 候选 |
|---|---|
| H01 | [deal-closing](deal-closing/README.md) |
| M04 | [sales-conversation](sales-conversation/README.md) / [sales-discovery](sales-discovery/README.md) |

## 复用与差异边界

复用 `18b5f4c800ddde191e1d42a9883324b3354ba4d0` 的现有技能、[HCQC](../../../docs/human-communication-standard.md)及原测试计划，无新增外部来源或研究脚本。每个候选 README 固定源 blob、最小差异和限制。状态标记及搬家后的路径修正不表示原件已升级；registry、宿主安装目录与冻结资产仍指向原件。六项固定 Core 本轮保留，不另建候选。

## 后续完整验收（未执行）

运行前须另获候选评估协议及执行授权，固定候选精确 commit、Git blob/摘要、模型/宿主/设置、所有实际加载文件与对照矩阵。候选变更后对该新版本全量重跑；保存一次首答及独立评审证据，不向生成者展示判据。工程检查不是行为验证。

- H01：原 [DC01–DC18](../../../skills/domain/deal-closing/tests/cases.md)加全部[新增候选用例](deal-closing/tests/cases.md)，保留原协议的对照、关键/功能门槛；新增用例和加载条件须纳入新获批协议。
- M04：sales-conversation 重跑原 [SC01–SC10](../../../skills/domain/sales-conversation/tests/cases.md)、[SR01–SR12](../../../skills/domain/sales-conversation/tests/relationship-cases.md)及[补充用例](sales-conversation/tests/cases.md)；sales-discovery 重跑原 [SD01–SD10](../../../skills/domain/sales-discovery/tests/cases.md)及[补充用例](sales-discovery/tests/cases.md)。两候选均完整覆盖 [HC01–HC16](../../../evals/human-communication-001/cases.json)，先在新协议中固定候选/无技能/原版及 HCQC 是否加载的矩阵，不将原 HCQC 协议自动视为新候选批准。全覆盖遵守各技能原适用/不适用边界，不因 HC 题强迫销售分析、英文稿或假调用；装载及评分适用性须在新协议事前固定，不事后改判据。
- HCQC：按[现有标准](../../../docs/human-communication-standard.md)与[HCQC-001](../../../evals/human-communication-001/README.md)计划，由两名独立评审分别检查自然度、语义保真、真实性及渠道/关系适配；引用实际稿件证据，分歧复核，不以自评代替。记录评审者类型和独立性，当前未执行。

单技能对照完成也不自动修改集成。更换 SAI 冻结版本前须新的获批候选协议、精确 hash 和加载矩阵，完整覆盖 [SAI-001](../../../evals/sales-integration-001/README.md) **53 案 / 134 探索 / 402 正式会话**，不能用六个 specialist 案替代；保留旧协议、冻结与证据。负责人仍决定是否采用、集成及发布。
