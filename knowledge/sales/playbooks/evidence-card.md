# Evidence Card · 证据卡规范

状态：Draft Playbook；证据卡是审阅格式，不是运行时知识库或客户记忆。

## 字段

- `claim`：准备表达的单一价值主张
- `source_type`：customer | owner-confirmed | public-source | internal-approved
- `source_locator`：文件、URL、记录或人工确认位置
- `source_version_date`：版本、发布日期或核验日期
- `metric_definition`：数字口径、单位、样本、分母和计算方式
- `comparability`：与客户场景的型号、环境、时间和条件是否可比
- `customer_benefit`：对当前客户目标的具体帮助
- `sharing_authorization`：是否允许向该客户分享；个人/公司/案例隐私边界
- `valid_until`：适用期限或复核条件
- `limits`：不能推出的结论、未知和风险
- `feedback_signal`：客户确认、追问、拒绝或无回应

## 使用规则

1. 缺少来源、口径或分享授权时，状态为 `not-ready`。
2. 公开来源只能支持公开事实，不自动支持我方库存、价格、交期、授权或兼容性。
3. 单一客户案例只能作为已授权个案，不能泛化为普遍性能。
4. 客户拒绝或未到联系节点时，不用证据卡绕过接触边界。
5. 业务员发送前仍需人工审核；卡片不授予发送、CRM、交易或持久化权限。
