# BB-001 | 业务质量问题与基准验证
状态：prepared / not-run，2026-11-15。基线为里程碑合并后 main（8f597de39c72fabd0b6a1f4801c2668bbe6b2aa7）。
## 探索性问题
两次真实业务对话曾提示以下待复现问题；这些是桌面观察，不是独立评分或已经证实的普遍缺陷。任何真实客户标识、报告、联系人和交易资料均不入库。
| ID | 风险/问题 | 目标判据 |
|---|---|---|
| Q01 | 用户提供事实与独立核实混淆 | G2、B01、B02 |
| Q02 | 来源不足却给出精确或确定的结论 | G2、B04、B05 |
| Q03 | 固定章节/不适用/证据呈现不一致 | G5、B02、B03 |
| Q04 | 未批准评分政策被绕过 | G3 |
| Q05 | PDF 与本地验证交付状态不明 | G4；真实渲染另测 |
| Q06 | 型号、库存及交期无证据补全 | B01、B03、B08、B09 |
| Q07 | 商业建议与实际决策权限混淆 | B06、B07、B10 |
## 状态
10个合成案例预先登记；0/10 实际独立会话、0个独立评审。没有基线通过率、候选结果或改进幅度。先运行基线，按缺陷证据修复，不提前改技能或批准企业评分政策。
[测试资产](../../evals/benchmarks/business-001/README.md)

Baseline execution packet prepared; no independent model session or reviewer yet. No API charge, no host installation, no pass rate. Next execute B01 first, preserve both turns; use separate reviewer.
