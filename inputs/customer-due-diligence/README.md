# Customer Due Diligence Input v1.0.0 (draft)
首个业务输入契约。场景最低条件沿用旧客户背调：仅公司、仅询盘或两者都有。

```mermaid
flowchart TD
 I["结构化候选 JSON"] --> V["清洗 + Schema + 语义校验"]
 V --> G{"输入条件"}
 G -->|主体与询盘| F["full：背调 + 价值判断"]
 G -->|仅主体| C["company_only：背调"]
 G -->|仅询盘| Q["inquiry_only：价值判断"]
 G -->|缺失或冲突| B["needs-input：暂停"]
 F -.-> H["宿主按授权执行：未实现"]
 C -.-> H
 Q -.-> H
```
[字段语义](input-spec.md) · [Schema](input-schema.json) · [示例](examples/full.json) · [测试](tests/README.md)。
从仓库根目录：
```sh
python3 -m pip install -r inputs/customer-due-diligence/requirements.txt
python3 inputs/customer-due-diligence/normalize.py inputs/customer-due-diligence/examples/full.json --out /tmp/zhul-input.json
python3 inputs/customer-due-diligence/validate.py /tmp/zhul-input.json
python3 -m unittest discover -s inputs/customer-due-diligence/tests -v
```
输出路径必须为新文件，normalize CLI 只打印路由，不打印客户内容。校验 CLI 只打印状态和技能计划；输入错误不回显客户原文。实际使用由宿主保护文件权限。无网络调用、无 OCR、无 CRM 写入或自动模型执行。示例全为虚构。