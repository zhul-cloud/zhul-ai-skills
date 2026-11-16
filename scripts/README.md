# Scripts | 工程校验
从仓库根目录执行：
```sh
python3 scripts/validate.py
python3 -m unittest discover -s evals/tests -v
python3 -m unittest discover -s runtime/tests -v
```
[validate.py](validate.py) 校验技能注册、命名、版本、层级、frontmatter、路径、测试文件和无环依赖等静态要求。离线单元测试不触发付费 API；不能将其结果等同于模型行为、宿主安装或合规通过。新增脚本需说明输入、权限、输出及副作用。

文档校验：`python3 scripts/validate_docs.py`；测试：`python3 -m unittest discover -s scripts/tests -v`。检查必须的 README、标题正文、受支持的相对链接与 Mermaid 围栏；不检查外部链接、锚点、渲染或语义。详见 [文档规范](../docs/documentation-standard.md)。

完整离线检查入口为 `python scripts/run_checks.py`：需要 Git、Python 3.12/3.13 和经审阅的 `inputs/customer-due-diligence/requirements.txt`、`outputs/customer-due-diligence/requirements.txt` 依赖。依次执行三项静态检查（技能、文档及视觉资产审计）、11 套 unittest 和三条合成 demo，任一命令失败即返回其退出状态；不安装依赖、不调用网络或模型。Demo 写入系统临时目录（CI 使用 `RUNNER_TEMP`）并自动清理，不产生仓库交付物。checkout 测试只在临时小型 Git 仓库提交合成测试快照，实际测试 `core.autocrlf=true` 的检出及四类离线入口，不写用户 Git 配置或本项目历史。

仓库 `.gitattributes` 为自动识别的文本固定 LF，二进制不转换；旧 checkout 的换行修复须先确认没有既有内容变化，只恢复与 HEAD 对象完全相同的文本，不能重算或替换冻结哈希。CI 矩阵、触发条件与权限覆盖说明见 [工程治理](../.github/ENGINEERING.md)。

[ci_change_scope.py](ci_change_scope.py) 决定一次改动需要启动哪些 CI 矩阵作业：从标准输入读取改动文件列表（每行一个路径），用 `--event` 传入 GitHub 事件名，输出一个 JSON 数组，每项是一个 `os` 和 `python` 的组合，空数组表示只需轻量作业；不读写文件、不访问网络或 Git，无副作用。PR 上叙述文档不启动矩阵，内容资产只启动一个 Ubuntu 作业，代码和配置再加 Windows；其他事件始终输出完整矩阵。被代码读取、打包或固定的文档登记在脚本的 `RUNTIME_DOCS` 中，[回归测试](tests/test_ci_change_scope.py)保证名单不遗漏。
