# ZHUL AI Skills Architecture v1.0

## 定位
ZHUL 是独立产品系列；GitHub 为唯一可信源，运行平台为消费端。Fouwell 是首个企业实例。

## 五项工程原则
| 原则 | 设计约束 | 验收 |
|---|---|---|
| Modular 模块化 | 单一职责，明确边界 | 可独立理解、测试 |
| Standardized 标准化 | 统一元数据、目录、输入输出及质量门槛 | 通过静态校验 |
| Reusable 可复用 | 通用能力与业务知识分离 | 不硬编码企业规则 |
| Composable 可组合 | 依赖显式化，禁止循环；不假定运行平台支持自动编排 | 依赖及交接输入输出明确 |
| Evolvable 可进化 | SemVer、测试、变更记录、可回滚 | 变更可追溯 |

## 分层
Core：思维、分析、决策；Domain：销售、采购、运营、管理；Enterprise：企业参数、政策、SOP。依赖方向 Enterprise → Domain → Core；同层依赖须无环。企业敏感数据不得进入通用层。

## 目录
skills/core、skills/domain、skills/enterprise；docs 存规范；registry 存索引；templates 存模板；scripts 与 tests 存验证；.github/workflows 存 CI。空目录按需创建。

## 生命周期
需求→蒸馏→开发→测试→评审→发布→反馈。注册表维护版本、状态和依赖。平台适配在发布时处理，禁止假定 GitHub 提交自动安装技能。
