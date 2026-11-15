# Customer Due Diligence Report v1.0.0 (draft)
兼容旧版烛龙客户背调的中文可读报告；保留置顶合并摘要及五模块。数据与展示分离，不改动原子技能，不自动执行搜索或调用。
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A[客户背调事实] --> C[结构化报告]
 B[客户价值判断] --> C
 P[批准的企业配置] --> C
 C --> V[结构和语义校验]
 V --> M[Markdown]
 V -.-> D[PDF 参考渲染：待复核]
 V -.-> J[CRM 映射：未来]
```
[输出规范](output-spec.md) · [字段目录](field-catalog.json) · [JSON Schema](output-schema.json) · [Markdown 模板](templates/report.md) · [完整虚构示例](examples/full.json) · [验证说明](tests/README.md)。现有 PDF 要求保留，未生成/未复核时不宣称完整交付。评分政策仍拟议。真实模型、真实客户及实际页面人工复核尚未验证。

## 参考渲染器（v0.1，开发中）
从仓库根目录执行：
```sh
python3 -m pip install -r outputs/customer-due-diligence/requirements.txt
python3 outputs/customer-due-diligence/render.py outputs/customer-due-diligence/examples/full.json --out /tmp/zhul-demo-report
```
[render.py](render.py) 使用 Draft 2020-12 Schema 和语义校验，按字段目录组装 Markdown/PDF；模板 report.md 是同序展示参考而非运行时插值模板。输出新目录、文件名按UTC时间、delivery.json 记录摘要及 PDF 状态。默认使用非嵌入 CID 字体 STSong-Light，可通过 --font 提供授权兼容 TrueType 字体。生成成功只标 rendered-unreviewed，失败保留 Markdown 并标 blocked；报告文件内的 PDF 状态保持待生成/人工复核，最终交付状态以清单与人工复核为准。未实现人工审批记录自动回写、数据采集、CRM 或自动技能编排。禁止将真实客户报告提交 Git。
