# GitHub Engineering | CI 与研发治理
```mermaid
flowchart TD
 A["开发分支"] --> B["PR"]
 B --> C["Validate skills：静态检查 / 离线测试"]
 C --> D["人工评审与行为证据"]
 D --> E["授权合并及发布"]
 E -.-> F["可选 Eval Lab：明确授权付费运行"]
```
[validate.yml](workflows/validate.yml) 在 push/PR 执行静态检查及离线测试。[eval-lab.yml](workflows/eval-lab.yml) 为单独的手动付费实验，需可信 main、环境密钥及明确授权。不要在 PR 中运行带密钥的不可信代码；不强推、不擅自发布。研发里程碑合并不等于正式发布，CI 通过不代表发布授权。

Validate skills 同时执行文档静态检查和对应离线单元测试，人工语义、渲染和行为验证仍独立。参见 [文档规范](../docs/documentation-standard.md)。

## 跨平台工程回归
[validate.yml](workflows/validate.yml) 使用 Ubuntu / Windows 与 Python 3.12 / 3.13 四组合，统一 `PYTHONUTF8=1`、`PYTHONDONTWRITEBYTECODE=1`。安装经审阅的输入/输出测试依赖后，以 `python scripts/run_checks.py` 串行运行三项静态检查（技能、文档及视觉资产审计）、11 套离线 unittest 及三条合成 demo；不使用根目录 discover（不能覆盖这些独立测试目录）。PowerShell 步骤显式以 `$LASTEXITCODE` 退出，Python runner 保留子命令非零状态，失败不会被后续成功命令掩盖。

Demo 只写入 `RUNNER_TEMP` 下独立临时目录，成功或失败均清理；本地未设置该变量时使用系统临时目录。[checkout 回归](../scripts/tests/test_checkout_integrity.py) 在隔离小型 Git 仓库中以 `core.autocrlf=true` 实际 checkout，核对冻结字节、二进制保真及 SAI verify、销售 ZIP、知识 scaffold 和 FP phone 入口；不修改用户 Git 配置。`.gitattributes` 保持文本 LF，冻结哈希不因平台改变。Windows 目录联接与符号链接覆盖、权限导致的 skip 应逐项记录，不能将 skip 写成通过。CI 配置提交不等于四个组合已经运行，实际 Actions 结果按受测 revision 单独核对。
