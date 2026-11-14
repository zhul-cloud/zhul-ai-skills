# BP-001 | 四平台业务试验
状态：STARTED / preparation; actual host sessions not-run. [冻结版本](freeze.json) · [任务与判据](cases.json) · [试验协议](../../docs/cross-platform-evaluation.md)。
## 范围
烛龙客户背调 v0.1.0 Draft，四平台各8个虚构案例，首轮32会话。统一 host-assisted、禁止联网/生成文件/外部操作；实际 PDF、真实公开研究和本地工作流另设后续试验。
## 操作
1. 使用 freeze.json 指定 commit 的 checkout 导出四个包；保存 manifest、ZIP SHA256 与实际安装记录。
2. 安装见 [平台适配中心](../../hosts/README.md)。每平台开启独立会话，记录实际模型、版本、工具、设置。逐字发送 cases.json 的 prompt。首回不得重试或补充指导。若未等待确认，将门禁记为 fail；仅在确实请求确认后发送固定 followup。记录完整实际回答及时间。安装失败记录 blocked，不填通过。
3. 独立人工评审每条判据，pass/fail/not-assessed；关键项失败或未评估阻断。各平台功能通过率≥90%，完整覆盖才具备后续审查资格；不等于发布。
4. 原始回答及日志保存于本地，不提交客户资料。使用 [记录模板](record-template.json)。模型、配置不明标 unknown，不假定可比较。
## 首轮顺序
CP03 先行，四平台验证输入门禁、多语言、多型号及报告，再做剩余七种场景。
