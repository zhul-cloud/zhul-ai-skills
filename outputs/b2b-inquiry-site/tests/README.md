# 验证说明

从仓库根目录运行：

```sh
python3 -m unittest discover -s outputs/b2b-inquiry-site/tests -v
```

[test_contract.py](test_contract.py) 检查四件事：

1. [最小示例](../examples/minimal/delivery-notes.md) 通过 [validate.py](../validate.py) 的结构检查。
2. 同一个示例用评分脚本检查，没有阻断项。
3. 路由清单的各种错误写法（没有首页、感谢页可收录、路径不合规、类型不在取值内、路径重复）被检查器拒绝；清单与文件不一致、缺少站点级文件、交付说明缺章节或顺序颠倒、把交付说明放进 `dist`，都被报出。
4. `output-schema.json` 与检查器使用同一组取值；环境中装有 `jsonschema` 时，再用它按 schema 校验示例和几个反例。没有安装时这一项跳过，跳过不算通过。

这些是工程检查。它们不说明技能在模型上实际产出的交付物是否符合契约，也不涉及渲染效果、内容真实性和询盘是否送达。
