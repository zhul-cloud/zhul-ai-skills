# GitHub Engineering | CI 与研发治理
```mermaid
flowchart TD
 A["短期任务分支"] --> B["PR 到 develop"]
 B --> C["Validate skills：静态检查 / 离线测试"]
 C --> D["按全局开关决定是否要求行为证据"]
 D --> G["develop：日常集成"]
 G --> H["工程验收后 PR 到 main"]
 H --> E["授权合并及发布"]
 E -.-> F["可选 Eval Lab：明确授权付费运行"]
```
[validate.yml](workflows/validate.yml) 在非草稿 PR、`develop` 与 `main` 的 push 及手动触发时执行静态检查及离线测试；其他分支的 push 不单独触发，由其 PR 覆盖；草稿 PR 不运行，标为可评审时开始运行。[eval-lab.yml](workflows/eval-lab.yml) 为单独的手动付费实验，需可信 main、环境密钥及明确授权。不要在 PR 中运行带密钥的不可信代码；分支用途及合入规则见[分支流程](../docs/rd-collaboration-standard.md#分支流程)。不强推、不擅自发布。研发里程碑合并不等于正式发布，CI 通过不代表发布授权。

Validate skills 同时执行文档静态检查和对应离线单元测试，人工语义、渲染和行为验证仍独立。参见 [文档规范](../docs/documentation-standard.md)。

[全局开关](../docs/rd-collaboration-standard.md#acceptance-switch)关闭时，Validate skills 记录 skipped 并继续工程检查。手动 Eval Lab 在进入付费环境前先检查配置，关闭时跳过生成作业。

## 跨平台工程回归
[validate.yml](workflows/validate.yml) 的完整矩阵为 Ubuntu Python 3.12、Ubuntu Python 3.13 和 Windows Python 3.13 三组合（Windows 3.12 不再运行），统一 `PYTHONUTF8=1`、`PYTHONDONTWRITEBYTECODE=1`。安装经审阅的输入/输出测试依赖后，以 `python scripts/run_checks.py` 串行运行三项静态检查（技能、文档及视觉资产审计）、11 套离线 unittest 及三条合成 demo；不使用根目录 discover（不能覆盖这些独立测试目录）。PowerShell 步骤显式以 `$LASTEXITCODE` 退出，Python runner 保留子命令非零状态，失败不会被后续成功命令掩盖。

Demo 只写入 `RUNNER_TEMP` 下独立临时目录，成功或失败均清理；本地未设置该变量时使用系统临时目录。[checkout 回归](../scripts/tests/test_checkout_integrity.py) 在隔离小型 Git 仓库中以 `core.autocrlf=true` 实际 checkout，核对冻结字节、二进制保真及 SAI verify、销售 ZIP、知识 scaffold 和 FP phone 入口；不修改用户 Git 配置。`.gitattributes` 保持文本 LF，冻结哈希不因平台改变。Windows 目录联接与符号链接覆盖、权限导致的 skip 应逐项记录，不能将 skip 写成通过。CI 配置提交不等于各组合已经运行，实际 Actions 结果按受测 revision 单独核对。

## Actions 用量控制
本仓库自 2026-12 确认为公开仓库，标准托管 runner 免费；以下额度和计费只在仓库转为私有时适用，按改动启动作业的规则继续保留，用于减少等待。私有仓库的 Actions 用量有月度包含额度。每个作业的用时向上取整到整分钟；Windows 标准 runner 的每分钟单价高于 Linux，按 2026-11-17 查阅的 [GitHub 官方定价](https://docs.github.com/en/billing/reference/actions-runner-pricing)为 0.010 美元对 0.006 美元，约 1.67 倍。个人账户的包含额度以金额计，GitHub Free 为每月 12 美元，全部用于 Linux 标准 runner 时约合 2000 分钟；定价以官方页面为准。为此：

- 同一 PR 有新推送时取消尚未完成的旧运行。`develop`、`main` 的 push 和手动触发各自独立成组，既不取消也不互相顶替，每个合并提交都有自己的运行。
- 每次运行先执行一个 Ubuntu 轻量作业：三项静态检查、`scripts/tests`（含冻结 pin 的 checkout 回归）和 `evals/sales_integration.py verify`。它失败时不再启动完整矩阵。
- 草稿 PR 不启动任何作业。把草稿标为可评审时触发第一次运行，此后每次推送照常运行。
- 非草稿 PR 按改动内容决定启动哪些矩阵作业，规则在 [ci_change_scope.py](../scripts/ci_change_scope.py)：

  | PR 的改动 | 轻量作业之外启动的作业 |
  |---|---|
  | 全部是叙述文档：`docs/`、`context/`、`research/` 下的 `.md` 和 `docs/assets/` 下的图，根 `CHANGELOG.md`、根 `README.md`、本文件 | 无 |
  | 另有内容资产：技能、应用指令、知识、评测案例、注册表等 `.md`、`.json`、`.svg` 文件 | Ubuntu Python 3.12 |
  | 含代码或配置：Python 与其他脚本、依赖清单、`.gitattributes`、`.github/` 下的文件、其他类型的文件 | Ubuntu Python 3.12 和 Windows Python 3.13 |

- 被代码读取、打包进安装入口或被清单按 Git blob 固定的文档不算叙述文档，名单是该脚本里的 `RUNTIME_DOCS`。[回归测试](../scripts/tests/test_ci_change_scope.py)会扫描代码和各 JSON 清单：新增了对文档路径的引用而没有登记进名单时，测试失败。
- 改动范围取不到、判断结果异常，或者改动了判断脚本和工作流本身时，运行完整矩阵。
- `develop`、`main` 的 push 和手动触发始终运行完整的三组合矩阵，作为合并后的兜底。Ubuntu Python 3.13 只在这里运行。

没有启动的作业不是通过。按上表，一个 PR 在合并前可能没有运行 Windows、Ubuntu Python 3.13，或者没有运行 11 套 unittest 和合成 demo；草稿 PR 在标为可评审之前没有任何运行。汇报时应写明实际运行了哪些作业，以合并后 `develop` 或 `main` 的运行结果为准。只影响 Windows 或只影响 Python 3.13 的问题会在合并后才暴露。
