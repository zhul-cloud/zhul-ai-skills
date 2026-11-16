# sales-conversation · M04 隔离候选

候选版本 **0.2.1 Draft**（仅本 README 记录）；未经行为复测，未替换冻结版本，未注册、不分发。

来源：[冻结原件](../../../../skills/domain/sales-conversation/SKILL.md)，基线 commit `18b5f4c800ddde191e1d42a9883324b3354ba4d0`，Git blob `ccfcebe736a5c089a92c055add40419e333bbe64`。原件及 SAI freeze 保持不变，内部复用原资产，无新增外部来源。

差异：显式引用 [HCQC](../../../../docs/human-communication-standard.md)，补独立宿主不能读取规范时的内置最小规则及评审要求；保留既有真实性、非强推、权限和选用边界。另加候选状态标记并修正搬家后的引用，不复制原资源。

最小用法：当前只审阅[候选正文](SKILL.md)与[未执行用例](tests/cases.md)；未来须另获隔离评估协议和执行授权，明确实际加载文件。规范不可读时仍执行内置规则，不能声称已加载规范或调用其他技能。不是安装入口，不自动发送或接入冻结应用。

[共同验收与集成边界](../README.md)。复用现有 HCQC 与销售沟通知识，无新领域知识增量，不另建重复知识文档。
