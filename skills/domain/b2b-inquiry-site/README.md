# 烛龙 B2B 询盘站 | ZHUL B2B Inquiry Site
b2b-inquiry-site，Domain v0.2.1 Draft。把企业的真实资料生成为以获取询盘为目标的静态独立站，并在生成后给出 SEO 与 GEO 就绪评分。

## 定位
面向外贸工厂和 B2B 企业的产品展示与询盘网站。不做购物车、支付、订单和库存；B2C 店铺不在当前范围。

## 流程
确认范围 → 整理事实 → 规划页面并确认 → 样板页定风格 → 生成静态站 → 接通询盘路径 → 评分与修正 → 交付。

评分由 [站点 SEO/GEO 检查](../site-seo-geo-audit/README.md) 完成。两者没有注册的硬依赖，按概念手工交接：宿主中没有加载评分技能或不能运行脚本时，评分一步标为 not-run。页面文字遵守 [Human Communication Standard](../../../docs/human-communication-standard.md)。

## 边界与当前状态
- 只使用用户确认的业务事实，资料缺失处保留显式占位。
- 不部署、不注册域名、不提交搜索引擎、不发送真实询盘。
- 产物须满足 [静态输出约定](references/static-output-contract.md)。
- 模型行为做过两轮同模型的探索性测试，见 [首轮记录](../../../evals/standalone-site-001/README.md) 与含对照组的 [第二轮记录](../../../evals/standalone-site-002/README.md)；不构成行为验收。对客文字的自然度、询盘转化和各宿主中的实际表现尚未验证。

[执行规则](SKILL.md) · [静态输出约定](references/static-output-contract.md) · [测试计划](tests/cases.md) · [研究记录](../../../research/analyses/standalone-site-001.md)
