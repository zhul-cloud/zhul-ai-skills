# Profiles | 企业配置
可复用业务方法在 [Domain](../skills/domain/README.md)，企业政策与参数在本目录；不得将敏感客户信息、内部报价、账号或凭据提交源码。
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 D["Domain 通用业务方法"] --> H["宿主：显式输入与授权"]
 P["企业已批准配置"] --> H
 H --> O["企业化建议与报告"]
```
当前只有 [Fouwell 拟议配置](enterprise/fouwell/README.md)，尚无批准的生产配置，也没有自动配置加载器。配置与技能独立版本管理，变更须明确依据、生效范围、审批及回滚；未知值不得默认为通过。

## 销售助手配置候选
[PX-03 个性化配置需求](../applications/sales-assistant/personalization-spec.md) 定义三层逻辑边界；现有企业配置治理不变，无新增运行加载器、持久化或已批准政策。
