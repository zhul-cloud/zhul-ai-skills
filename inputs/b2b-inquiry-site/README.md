# B2B Inquiry Site Input v0.1.0 (draft)

[B2B 询盘站](../../skills/domain/b2b-inquiry-site/README.md) 的输入契约：把用户给的各种资料整理成一张事实表时，这张表长什么样、每条事实怎样标来源和状态、满足什么条件才可以开始出草稿。

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A["用户资料：对话、文档、表格、图片"] -.-> B["整理为事实表（由执行技能的模型完成）"]
 B --> C["facts.json"]
 C --> V["结构与语义检查 validate.py"]
 V --> P["起草计划：可以起草 / 先问 / 缺资料"]
 P -.-> S["B2B 询盘站技能"]
```

实线是本目录检查器实际读取和产出的内容；虚线由模型或人完成，没有自动适配器，也不会自动执行技能。

[输入规范](input-spec.md) · [JSON Schema](input-schema.json) · [完整虚构示例](examples/full.json) · [最小示例](examples/minimal.json) · [验证说明](tests/README.md)

## 使用

从仓库根目录执行。第二个参数是判断证书是否过期所用的日期，省略时用当天：

```sh
python3 inputs/b2b-inquiry-site/validate.py inputs/b2b-inquiry-site/examples/full.json 2026-01-15
```

检查器只用 Python 标准库，只读给定文件，不联网。通过后打印一份起草计划：能不能开始起草、缺什么、哪些冲突可以按较新的资料取值、哪些资质、客户和素材按保守口径不写。

## 边界与现状

- 格式正确不等于事实属实。检查器不核实任何一条内容。
- 起草计划只是给执行者的建议，不执行任何事。它实现的是 [资料处理](../../skills/domain/b2b-inquiry-site/references/source-handling.md) 里可以由程序判断的那一部分；“取对买家承诺更少的”这类需要理解内容的判断仍由模型完成。
- 技能运行时不强制产出 `facts.json`，也不会自动调用检查器。没有把自由文本转成事实表的适配器。
- 完整示例取自 [第四轮评测的虚构资料包](../../evals/standalone-site-004/dossier/README.md)，企业、客户、证书编号均为虚构。真实企业的资料不提交到仓库。
