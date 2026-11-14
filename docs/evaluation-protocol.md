# ZHUL Skill Evaluation Protocol v1.0
## 职责
Creator 产出草稿与候选验收项；Tester 固定方案并独立执行；Reviewer 复核证据和风险；负责人批准发布。角色是职责约定，不等于已配置独立 Agent。
## 评估记录最小字段
skill/name/version/content revision；case_id；condition（baseline/experiment）；trial；model/version；tools/config；input snapshot；output ref；status（completed/error/not-run）；每项 criterion 的 pass/fail/not-assessed；关键项标识；cost/time（未知为 null）；评审依据与限制。生产数据须脱敏或存受控位置。
## 门禁
预注册任务、验收与增益目标。初始默认建议每用例每条件3次，关键项100%，功能项至少90%，相对基线至少提升10个百分点或达到预先约定的非劣效成本目标；不足时报告不确定性，不为过关事后改阈值。安全失败不可被平均分抵消。触发测试与加载后行为分开；静态校验、人工走查与模型行为测试分别记录。
## 交接
Creator 草稿→Tester 计划/原始输出及汇总→Reviewer 审查报告→负责人审批。变更后重测并记录新版本；不建立循环运行时依赖。缺少执行器则 not-run，保持 draft。
