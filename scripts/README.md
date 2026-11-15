# Scripts | 工程校验
从仓库根目录执行：
```sh
python3 scripts/validate.py
python3 -m unittest discover -s evals/tests -v
python3 -m unittest discover -s runtime/tests -v
```
[validate.py](validate.py) 校验技能注册、命名、版本、层级、frontmatter、路径、测试文件和无环依赖等静态要求。离线单元测试不触发付费 API；不能将其结果等同于模型行为、宿主安装或合规通过。新增脚本需说明输入、权限、输出及副作用。

文档校验：`python3 scripts/validate_docs.py`；测试：`python3 -m unittest discover -s scripts/tests -v`。检查必须的 README、标题正文、受支持的相对链接与 Mermaid 围栏；不检查外部链接、锚点、渲染或语义。详见 [文档规范](../docs/documentation-standard.md)。

[Knowledge Value Chain Offline Pilot](knowledge-value-chain-pilot.md)：K04–K06 离线候选；合成端到端 CLI、文本/授权转写输入、人工候选证据关卡、内容/知识产品草稿和收益计算。无模型/API/网络、无发布、无已验证收益；真实资料在获授权本地环境处理。
