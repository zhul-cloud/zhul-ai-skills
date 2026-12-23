# B2B Inquiry Site Delivery v0.4.1 (draft)

[B2B 询盘站](../../skills/domain/b2b-inquiry-site/README.md) 一次整站交付的输出契约：交付物由哪些文件组成、路由清单的格式、交付说明的章节顺序，以及怎样用程序检查。

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 F["事实表：来源与状态"] --> S["B2B 询盘站技能"]
 S --> D["dist：每个网址一个 HTML"]
 S --> R["routes.json"]
 S --> N["delivery-notes.md"]
 R --> V["结构检查 validate.py"]
 D --> V
 N --> V
 D -.-> Q["SEO/GEO 就绪评分（另一项技能）"]
 V -.-> H["人看渲染效果与对客文字：未做"]
```

实线是文件的来源和本目录检查器实际读取的内容；虚线是另一项技能或尚未进行的人工步骤，不是自动调用。

[输出规范](output-spec.md) · [JSON Schema](output-schema.json) · [交付说明模板](templates/delivery-notes.md) · [最小虚构示例](examples/minimal/delivery-notes.md) · [验证说明](tests/README.md)

## 使用

从仓库根目录执行，参数是含 `dist`、`routes.json`、`delivery-notes.md` 的交付目录：

```sh
python3 outputs/b2b-inquiry-site/validate.py outputs/b2b-inquiry-site/examples/minimal
```

检查器只用 Python 标准库，只读给定目录，不联网。它检查交付物的组成和结构；页面内的标记由 [站点 SEO/GEO 检查](../../skills/domain/site-seo-geo-audit/README.md) 的评分脚本检查，两者不重复。

## 边界与现状

- 页面层面的规则（每页要有什么、哪些页不收录、询盘入口）写在随技能分发的 [静态输出约定](../../skills/domain/b2b-inquiry-site/references/static-output-contract.md) 里，本目录不复制；两处共用一个版本号。
- 结构通过不代表内容属实、询盘能送达或页面好看。没有人在浏览器里看过示例站的渲染效果。
- 技能运行时不会自动调用这个检查器；宿主能执行脚本时可以手工运行。
- 示例中的企业与产品均为虚构。真实企业的交付物不提交到仓库。
