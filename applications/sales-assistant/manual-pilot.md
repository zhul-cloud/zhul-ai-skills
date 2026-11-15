# Sales Assistant MVP | Claude Code 手工试用
状态：指令实现已编写，实际宿主执行 not-run；不属于 registry/applications.json 的可自动调用应用，也不改变现有 universal exporter。适合在可信本地 checkout 进行 SA-001。无安装脚本、依赖或客户数据。
## 使用步骤
1. 在可信开发 checkout 切换到 feat/business-validation-v0.2，确认工作区无意外修改，记录 git rev-parse HEAD；参考本目录 frozen-assets.json 固定资源 blob。不要使用真实客户材料做合成测试。
2. 从该仓库根目录启动 Claude Code，使用受限权限、新会话，不批准工具外发/写入。明确发送如下初始化指令（仅阅读已审阅的本地工程文件，不读取其他文件）：
```
请只读取 applications/sales-assistant/mvp-instructions.md、skills/domain/customer-message-analysis/SKILL.md、skills/domain/business-english-reply/SKILL.md 三个文件，将其作为本会话的应用指导。启动烛龙销售助手，我同意 v0.1.0 Draft 试验。仅使用我提供的资料，不联网、不写文件、不发送消息、不执行CRM或其他外部操作。加载后只确认准备就绪，等待我的业务消息。
```
若文件无法读取或缺失则停止，不能假称加载。Claude Code 具体发现、权限、模型行为待实际验收。也可人工粘贴同三份文件指令到新会话，记录加载方式；不是 SKILL 自动发现。
3. 发送 [固定案例](../../evals/sales-assistant-001/README.md) 中的 prompt，按预登记 followup 继续。每案独立会话，保留实际首回及第二轮，未经批准不重试。用户可自由试用合成示例，但不要混入正式基准。
4. 比较同模型、同设置、不加载助手的对照；原始报告与日志仅在授权本地。无实际结果不填通过。真实客户试用需独立批准和隐私控制。
## 简单使用示例（非测试结果）
- 我知道怎么说但不会英文：告诉客户预计收到款后两周发货。
- 客户来信：Can you confirm availability? 仓库还未核实，怎么回复？
- 报价后客户没回应，我问过是否收到报价了，下一次该聊什么？
- 换一个客户：给一家做包装设备的虚构公司写首条开发消息。
可要求更简短或只要英文。助手只出草稿，业务员自行确认、发送。
[执行指令](mvp-instructions.md) · [固定资源](frozen-assets.json) · [研发调研](../../research/analyses/sales-assistant-001.md)
