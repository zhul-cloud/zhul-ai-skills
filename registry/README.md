# Registry | 技能资产注册中心
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 U["upstream.json：来源"] -.-> S["skills.json：技能版本与依赖"]
 C["compositions.json：有序组合与版本"] --> S
 S --> F["SKILL.md"]
 S --> V["静态校验"]
 C --> P["Core reference planner"]
 S --> P
```
| 文件 | 职责 |
|---|---|
| [skills.json](skills.json) | 技能名称、层、版本、状态、路径及依赖 |
| [compositions.json](compositions.json) | 已注册有序组合、步骤技能版本与目的 |
| [upstream.json](upstream.json) | 初步外部来源、修订版、许可与采用策略 |
历史文献和旧仓库迁移证据见 Research Hub，不冒充开源软件来源。状态以注册表为准，draft 不等于 verified。新增或变更技能同步登记、测试、README、CHANGELOG；依赖无环且遵守分层。组合不是依赖 DAG；版本不匹配或缺少许可时阻断。当前静态校验与 planner 各有范围，不表示所有注册表字段均得到语义验证。

[applications.json](applications.json) 独立注册应用名称、别名、版本、工作流与契约；[应用规范](../docs/application-standard.md)。不将应用混入技能依赖图。

## 开放能力来源与实现选择
沿用现有 skills/upstream/applications/compositions 与模块清单记录实际版本、来源及选择证据。遵循 [开放能力复用策略](../docs/open-capability-strategy.md)，候选不得冒充已注册/已安装能力；不新增运行时注册表或改变现有 schema、pin 与冻结资源。首例 [WeChat 实现选择](../workflows/knowledge_value_chain/wechat-implementation-selection.md) 是候选记录，非自动路由。

未注册技能文本候选见[研究候选说明](../research/candidates/skills-text-fixes-20261116/README.md)，不属于安装目录。
