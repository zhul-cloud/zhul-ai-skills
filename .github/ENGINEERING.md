# GitHub Engineering | CI 与研发治理
```mermaid
flowchart TD
 A["开发分支"] --> B["PR"]
 B --> C["Validate skills：静态检查 / 离线测试"]
 C --> D["人工评审与行为证据"]
 D --> E["授权合并及发布"]
 E -.-> F["可选 Eval Lab：明确授权付费运行"]
```
[validate.yml](workflows/validate.yml) 在 PR、main 的 push 及手动触发时执行静态检查及离线测试；其他分支的 push 不单独触发，由其 PR 覆盖。[eval-lab.yml](workflows/eval-lab.yml) 为单独的手动付费实验，需可信 main、环境密钥及明确授权。不要在 PR 中运行带密钥的不可信代码；不强推、不擅自发布。研发里程碑合并不等于正式发布，CI 通过不代表发布授权。

Validate skills 同时执行文档静态检查和对应离线单元测试，人工语义、渲染和行为验证仍独立。参见 [文档规范](../docs/documentation-standard.md)。

## 跨平台工程回归
[validate.yml](workflows/validate.yml) 的完整矩阵为 Ubuntu Python 3.12、Ubuntu Python 3.13 和 Windows Python 3.13 三组合（Windows 3.12 不再运行），统一 `PYTHONUTF8=1`、`PYTHONDONTWRITEBYTECODE=1`。安装经审阅的输入/输出测试依赖后，以 `python scripts/run_checks.py` 串行运行三项静态检查（技能、文档及视觉资产审计）、11 套离线 unittest 及三条合成 demo；不使用根目录 discover（不能覆盖这些独立测试目录）。PowerShell 步骤显式以 `$LASTEXITCODE` 退出，Python runner 保留子命令非零状态，失败不会被后续成功命令掩盖。

Demo 只写入 `RUNNER_TEMP` 下独立临时目录，成功或失败均清理；本地未设置该变量时使用系统临时目录。[checkout 回归](../scripts/tests/test_checkout_integrity.py) 在隔离小型 Git 仓库中以 `core.autocrlf=true` 实际 checkout，核对冻结字节、二进制保真及 SAI verify、销售 ZIP、知识 scaffold 和 FP phone 入口；不修改用户 Git 配置。`.gitattributes` 保持文本 LF，冻结哈希不因平台改变。Windows 目录联接与符号链接覆盖、权限导致的 skip 应逐项记录，不能将 skip 写成通过。CI 配置提交不等于各组合已经运行，实际 Actions 结果按受测 revision 单独核对。

## Actions 用量控制
私有仓库的 Actions 分钟数有月度上限，每个作业不足一分钟按一分钟计，Windows 按两倍计。为此：

- 同一 PR 有新推送时取消尚未完成的旧运行。main 的 push 和手动触发各自独立成组，既不取消也不互相顶替，每个合并提交都有自己的运行。
- 每次运行先执行一个 Ubuntu 轻量作业：三项静态检查、`scripts/tests`（含冻结 pin 的 checkout 回归）和 `evals/sales_integration.py verify`。它失败时不再启动完整矩阵。
- 仅当 PR 的全部改动都是叙述文档时跳过完整矩阵。规则在 [ci_change_scope.py](../scripts/ci_change_scope.py)：`docs/`、`context/`、`research/` 下的 `.md` 文件和 `docs/assets/` 下的图，以及根 `CHANGELOG.md`、根 `README.md` 和本文件。技能、应用、知识、评测、注册表、代码和工作流的任何改动都运行完整矩阵；无法判定改动范围、或改动了判断规则本身时也运行。
- 被代码读取、打包进安装入口或被清单按 Git blob 固定的文档不算叙述文档，即使位于 `docs/` 下也运行完整矩阵，名单是该脚本里的 `RUNTIME_DOCS`。[回归测试](../scripts/tests/test_ci_change_scope.py)会扫描代码和各 JSON 清单：新增了对文档路径的引用而没有登记进名单时，测试失败。
- main 的 push 和手动触发始终运行完整矩阵，作为合并后的兜底。

被跳过的完整矩阵不是通过：只改叙述文档的 PR 在合并前没有运行 11 套 unittest 和合成 demo，汇报时应写明“完整矩阵未运行”，以 main 的运行结果为准。
