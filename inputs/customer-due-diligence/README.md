# Customer Due Diligence Input v1.0.0 (draft)
首个业务输入契约。场景最低条件沿用旧客户背调：仅公司、仅询盘或两者都有。

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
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

## P0 Input Adapter
[adapter.py](adapter.py) 支持独立公司名/网址/邮箱、明确标签、带明显询盘信号的文本及映射 JSON，复杂内容需人工确认。从仓库根目录运行：
```sh
python3 inputs/customer-due-diligence/adapter.py --kind text --input inputs/customer-due-diligence/examples/inquiry.txt --out /tmp/zhul-text-bundle
python3 inputs/customer-due-diligence/adapter.py --kind json --input inputs/customer-due-diligence/examples/full.json --out /tmp/zhul-json-bundle
```
省略 --input 可从 stdin 粘贴，EOF 结束。无明显线索可显式指定 --text-mode company/inquiry。--out 为新目录，生成 input.json 和 adapter-review.json（输入文件 SHA256 与复核/路由状态）；退出码 0=计划就绪、3=需要输入或复核（候选已保存）、2=无效/写入失败。候选产品匹配必须复核；不允许绕过复核直接执行 standalone route；当前没有自动复核批准流程，调用方人工纠正后再授权。原始文本由宿主保管，hash 不等于来源核实。见 [适配器规范](../../docs/input-adapter-standard.md)。

## Semantic Input Adapter v0.1 (draft)
[semantic.py](semantic.py) prepares a host-neutral extraction packet and imports candidate JSON after literal evidence checks. [Instructions](semantic-instructions.md) · [Candidate schema](semantic-schema.json) · [Protocol](../../docs/semantic-input-adapter.md).
```sh
python3 inputs/customer-due-diligence/semantic.py prepare --source inputs/customer-due-diligence/examples/semantic-source.txt --out /tmp/zhul-semantic-packet.json
python3 inputs/customer-due-diligence/semantic.py import --source inputs/customer-due-diligence/examples/semantic-source.txt --candidate /tmp/zhul-candidate.json --out /tmp/zhul-semantic-bundle
```
Prepare does not call a model. An authorized host/model or human reads the packet and produces candidate JSON with matching source_sha256. Import writes input.json, adapter-review.json and extraction-evidence.json, returns code 3 (needs-review); no automatic approval/execution. Use new paths; keep raw packet, candidate and evidence outside Git. Literal quotations are necessary but do not establish correct semantic roles or completeness.
