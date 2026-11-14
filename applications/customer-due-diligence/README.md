# 烛龙客户背调 | ZHUL Customer Due Diligence
版本 v0.1.0 Draft；面向 B2B 业务员，核查客户真实背景、采购需求与跟进价值。别名：客户背调、客户背景调查、客户调查、背调客户。工程 ID customer-due-diligence。
## 使用场景
公司名、网址、邮箱、询盘或两者组合。自然语言设计示例：“烛龙客户背调，帮我调查 Example Automation Ltd.”、“客户背调：分析这条询盘”。这些是未来宿主触发示例，当前 CLI 仅精确解析独立应用名称；不支持整句路由。
## 本地调用
从仓库根目录安装 outputs/customer-due-diligence/requirements.txt。
```sh
python3 applications/launch.py list
python3 applications/launch.py resolve "客户背调"
python3 applications/launch.py start "烛龙客户背调" --kind text --source inputs/customer-due-diligence/examples/inquiry.txt --out /tmp/zhul-app-run --allow-draft
```
后续按 [工作流说明](../../workflows/customer-due-diligence/README.md) 人工确认输入、执行技能交接、导入报告和生成文件。输出 Markdown、PDF、结构化 JSON 及人工复核记录。缺证据暂缓评分；拟议企业政策未批准。仅本地 MVP，不自动查询网络、不发消息、不写 CRM、无 ChatGPT 安装。真实业务验收未执行。
