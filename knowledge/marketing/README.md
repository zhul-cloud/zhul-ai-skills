# Marketing & Growth Knowledge

状态：entry only（仅入口和一条知识索引）· 未评审、未验证、未自动加载

## Overview

拟维护渠道、搜索与 AI 搜索可见性、内容和商机增量的方法与证据索引。当前只登记独立站相关的一条知识，其余正文待建。

## 知识索引

| 条目 | 类型 | 状态 | 权威位置 |
|---|---|---|---|
| 静态站点的 SEO 与 GEO 就绪检查 | Framework | Draft v0.8.0 | [评分规则](../../skills/domain/site-seo-geo-audit/references/scoring-rubric.md) |
| 独立站 UI/UX 设计标准 | Framework | Draft v0.4.0 | [设计标准](standalone-site-design-standard.md) · [样板页](examples/standalone-site-style-showcase.html) · [风格卡示例](examples/standalone-site-design-card.md) |
| B2B 询盘站的静态输出约定 | Playbook | Draft v0.4.0 | [静态输出约定](../../skills/domain/b2b-inquiry-site/references/static-output-contract.md) |

评分规则和输出约定的正文只在技能的 references 中维护，这里不复制。设计标准的正文在本目录：共用层、十种预设风格、五种页面骨架、主视觉版式库、差异规则、四类页面与图片表单规范、特效标准和验收清单；知识增量是把“多个站不能一模一样”和“特效可以用到什么程度”写成了可检查的规则，来源是负责人收藏的设计资料与 fouwell.com 现有样式，没有人评审，也没有用在真实站点上。

- 用途：生成询盘型独立站后，判断文件是否具备被收录和被 AI 搜索读取的基本条件。
- 适用：自有的静态站点产物。不适用：他人网站、页面速度、外链、内容真实性的判断。
- 知识增量：把“可由脚本确定检测的项”和“需要人判断的项”分开；GEO 只对可检测项计分；按询盘站的特点不要求产品标记带价格。
- 来源：对若干开源审计工具的研究与小规模运行对比，见 [研究记录](../../research/analyses/standalone-site-001.md)；规则为独立设计，没有复制上游文本或代码。
- 已知限制：阈值为自定启发式，未经真实站点数据校准；分数与排名、流量、AI 引用的关系未验证。
- 相关技能与测试：[站点 SEO/GEO 检查](../../skills/domain/site-seo-geo-audit/README.md)、[B2B 询盘站](../../skills/domain/b2b-inquiry-site/README.md)、[脚本测试](../../scripts/tests/test_site_score.py)。

## Boundary

本域不保存真实客户资料、投放账户、关键词报价、流量或成交数据，也不保存未批准的营销政策。它不能替代业务系统中的事实，不自动发布内容、投放广告或联系外部方。

## References

- [Knowledge Catalog](../catalog.md)
- [Knowledge Asset Standard](../../docs/knowledge-standard.md)
