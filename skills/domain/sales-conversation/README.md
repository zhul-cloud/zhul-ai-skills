# 烛龙销售沟通 | ZHUL Sales Conversation
ID sales-conversation，Domain v0.2.0 Draft。解决“不知道和客户聊什么”；支持人际关系、专业价值与商业机会。五维话题回答聊什么，七类目的回答为什么聊，不是固定销售阶段。
输入：销售处境、已知事实、最近互动（如有）；输出：主话题、主目的、适宜行动及反馈方向。支持关系型问候、条件性公开信息查证、等待/停止。不自动检索、发送、跟踪或调度；无授权默认仅使用提供资料。
可独立使用；与 [客户解读](../customer-message-analysis/README.md) 和 [英文回复](../business-english-reply/README.md) 手工交接。
[执行规则](SKILL.md) · [双轴参考](references/conversation-model.md) · [SC-001 原回归](tests/cases.md) · [SC-002 扩展](tests/relationship-cases.md) · [专项调研](../../../research/analyses/sales-conversation-001.md) · [v0.2 设计记录](../../../research/analyses/sales-conversation-002.md)。未纳入销售助手冻结MVP，尚未验证增益或宿主安装。

SC-002 的 v0.1.0 对照引用已核对历史提交中的 Git blob；仅纠正基线元数据，原技能正文、案例判据与冻结版本不变，行为比较仍未执行。

[本轮隔离候选差异与限制](../../../evals/skill-review-repair-001/candidates/domain/sales-conversation/README.md)。
