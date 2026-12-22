# 烛龙站点 SEO/GEO 检查 | ZHUL Site SEO & GEO Audit
site-seo-geo-audit，Domain v0.5.0 Draft。对已生成的静态网站文件夹做离线检查，给出 SEO 就绪分和 GEO 就绪分。

## 定位
建站完成后回答“这些文件是否具备被收录和被 AI 搜索读取的基本条件”。可单独使用，也由 [B2B 询盘站](../b2b-inquiry-site/README.md) 在生成后调用。

## 使用
```text
python skills/domain/site-seo-geo-audit/scripts/site_score.py dist --origin https://example.com --routes routes.json --json report.json
```
只用 Python 标准库。只读取给定目录，只写 `--json` 指定的文件，不联网、不启动其他进程。`--fail-under N` 在任一分数低于 N 时以退出码 1 结束。

## 边界与当前状态
- 分数描述文件内容，不预测排名、流量或 AI 引用。
- 评分规则是本项目自定的启发式，阈值未经真实站点数据校准。
- 不抓取线上网址，不审计他人网站，不检测页面速度和外链。
- 脚本有离线测试。模型行为做过两轮同模型的探索性测试，见 [首轮记录](../../../evals/standalone-site-001/README.md) 与含对照组的 [第二轮记录](../../../evals/standalone-site-002/README.md)；不构成行为验收。第二轮发现的四处脚本弱点（跨页正文重复、无效图片文件、询盘检查偏宽、联系页识别）已在评分规则 v0.4.0 中修复并有离线测试；修复后只做过一次 7 例的定向测试。该测试显示重复内容扣得偏轻、可见占位不算阻断项，评分规则 v0.5.0 已改为：正文九成五以上相同的页面和带未填占位的页面都是阻断项；这一版只有离线测试，没有做行为测试。脚本仍不判断内容是否真实、有用，满分不代表内容到位。

[执行规则](SKILL.md) · [评分规则](references/scoring-rubric.md) · [测试计划](tests/cases.md) · [研究记录](../../../research/analyses/standalone-site-001.md)
