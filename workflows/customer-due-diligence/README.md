# Customer Due Diligence Workflow v0.1.0 (draft)
单次本地工作区，显式人工交接；不调用 API、不访问网络、不写 CRM。默认拒绝 Draft，试验须显式许可。
```mermaid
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
python3 workflows/customer-due-diligence/engine.py import-report --run /tmp/zhul-workflow --report outputs/customer-due-diligence/examples/full.json
python3 workflows/customer-due-diligence/engine.py render --run /tmp/zhul-workflow
```
示例报告与示例输入并非同一询盘；命令仅演示接口，不是业务验收。实际报告须绑定交接包、由操作者核对来源和事实；工作流不验证语义或证明技能已执行。复核记录需要实际检查所有页面、确认报告内容与输入一致。单操作者、无并发与恶意本地写入防护；不要共享或提交真实工作区。[协议](../../docs/workflow-engine-protocol.md)。
