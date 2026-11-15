# Customer Due Diligence Workflow v0.1.0 (draft)
单次本地工作区，显式人工交接；不调用 API、不访问网络、不写 CRM。默认拒绝 Draft，试验须显式许可。
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A["输入适配"] --> B["人工输入复核"]
 B --> C["固定版本技能交接包"]
 C --> D["人工/宿主执行与报告 JSON"]
 D --> E["报告契约校验"]
 E --> F["Markdown / PDF 渲染"]
 F --> G["人工报告复核"]
 G --> H["复核记录（非发布）"]
```
从根目录安装 outputs/customer-due-diligence/requirements.txt。使用 [engine.py](engine.py)：
```sh
python3 workflows/customer-due-diligence/engine.py start --kind text --source inputs/customer-due-diligence/examples/inquiry.txt --out /tmp/zhul-workflow --allow-draft
python3 workflows/customer-due-diligence/engine.py approve-input --run /tmp/zhul-workflow --reviewer operator --confirm
python3 workflows/customer-due-diligence/engine.py import-report --run /tmp/zhul-workflow --report /tmp/your-reviewed-report.json --confirm
python3 workflows/customer-due-diligence/engine.py render --run /tmp/zhul-workflow
# 实际检查所有页面与内容后才执行：
python3 workflows/customer-due-diligence/engine.py review-report --run /tmp/zhul-workflow --reviewer operator --confirm
```
先读取 handoff.json，按实际授权执行其中的人工技能交接并准备 /tmp/your-reviewed-report.json；示例命令不代表业务验收。实际报告须绑定交接包、由操作者核对来源和事实；工作流不验证语义或证明技能已执行。复核记录需要实际检查所有页面、确认报告内容与输入一致。单操作者、无并发与恶意本地写入防护；不要共享或提交真实工作区。[协议](../../docs/workflow-engine-protocol.md)。

[工程测试](tests/README.md)。