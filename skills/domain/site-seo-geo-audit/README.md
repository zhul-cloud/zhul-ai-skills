# 烛龙站点 SEO/GEO 检查 | ZHUL Site SEO & GEO Audit
site-seo-geo-audit，Domain v0.6.2 Draft。对已生成的静态网站文件夹做离线检查，给出 SEO 就绪分和 GEO 就绪分。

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
- 定位正在调整：负责人确认独立站以现有 ERP 为后台，本技能将围绕 ERP 的站点发布流程重新定位，见 [ADR-0029](../../../docs/adr/0029-standalone-site-on-erp-backend.md)；调整落地前，下面描述的仍是现有做法。
- 用统一安装器装到 Codex 或 Claude Code 时，评分脚本随入口一起安装，在入口目录的 `scripts/` 下；ChatGPT、WorkBuddy 的上传包不带脚本。脚本每次改动都要同步更新 `install.py` 里的固定值，否则安装器拒绝工作，见 [ADR-0028](../../../docs/adr/0028-standalone-site-capability.md)。
- 脚本有离线测试。模型行为做过五轮探索性测试，前三轮为同模型评审，后两轮改由另外几种模型评审和执行，见 [首轮记录](../../../evals/standalone-site-001/README.md)、含对照组的 [第二轮记录](../../../evals/standalone-site-002/README.md) 、修订后重跑的 [第三轮记录](../../../evals/standalone-site-003/README.md)、[第四轮记录](../../../evals/standalone-site-004/README.md) 与含重复配对的 [第五轮记录](../../../evals/standalone-site-005/README.md)；评审者都是模型，不构成行为验收。评分规则现为 v0.8.0：能报出跨页正文重复、未填占位、无效或不是图片的图片文件、过宽的询盘入口，并识别常见的联系页路径；报告首行先给出与分数分开的上线门禁结论。各条规则有无官方依据见评分规则的“依据对照”。脚本仍不判断内容是否真实、有用，满分不代表内容到位。

[执行规则](SKILL.md) · [评分规则](references/scoring-rubric.md) · [测试计划](tests/cases.md) · [研究记录](../../../research/analyses/standalone-site-001.md)
