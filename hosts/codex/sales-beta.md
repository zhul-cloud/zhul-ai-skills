# 烛龙销售助手 Beta · 一次安装与受控更新

**直接安装请查看[Codex 三助手 v0.1.0](assistants.md)。以下为旧 Beta 通道说明。旧版 v0.1.0-beta.1 预发布包保留原始状态。唯一调用 `$zhul-sales-assistant`。** 合成资料试用，不许可真实客户数据、外部发送或 ERP。NBA、五维/七目的、证据约束复用现有指令与固定专业资源，不新增销售方法。历史冻结源码、v0.2 和 Formal36 不变。

## 直接安装 Beta（推荐新试用者）

见[首页快速开始](../../README.md#quickstart)。在源码目录运行单项安装命令后，新开 Codex 会话，直接用 `$zhul-sales-assistant` 提供模拟场景。无需额外确认 Draft。仅限模拟资料，禁止外部操作。此路径不下载发布包、不启用调度，也不覆盖同名旧安装。

将单项安装命令中 `install.py` 后的 `install` 换成 `verify` 可校验，换成 `uninstall` 可备份后卸载。普通安装器管理的旧版可用 `update` 备份更新。使用过自动更新通道的用户请继续使用原通道管理，不要手动覆盖。

## 已安装 Beta.1 的用户

原 bootstrap 只接受私有仓库。仓库公开后，原更新器会拒绝在线检查，已安装内容保留。可在原更新器的 runtime 子目录运行 `python3 install.py beta pause` 暂停。不要删除状态目录、备份或重复注册。经审阅的修复版源码可手动运行 `python3 install.py beta check` 检查并应用获批更新（即使暂停也会执行，固定版本时会跳过）。这不会替换定时任务使用的旧代码。计划任务迁移需另行审阅和部署新版 bootstrap。

## 首次安装（限获批试用人员）

需要 Python 3.9+、本机 Codex CLI 0.167.0+、已登录且有目标仓库读取权限的 GitHub CLI `gh`。不使用管理员/sudo。macOS/Windows 使用同一用户的 Codex 和 Python；Windows 命令将 `python3` 换成 `py -3`，路径加引号。在负责人提供的固定 Release 下载 bootstrap ZIP、manifest.json、Skill ZIP，按负责人独立提供的 SHA256 核验后解压 bootstrap；不是下载执行远程脚本。

在 bootstrap 根目录运行（占位符必须替换为负责人最终批准的值，旧包的在线检查限制见上文）：

```sh
python3 install.py beta install --manifest manifest.json --package zhul-sales-assistant-v0.1.0-beta.1.zip --expected-manifest-sha256 <负责人提供的64位SHA256> --confirm --enable-beta-auto-update
```

安装到 `~/.agents/skills/zhul-sales-assistant`，更新器到 `~/.zhul-sales-assistant-updater`。首次命令明确同意内部 Beta 自动更新。受管理旧版先验收据，再备份；非托管或被本地修改的同名目录默认拒绝，核对原因并同意保留备份后才附加 `--consent-migration`。符号链接/Windows reparse point 不接管。其他 Skill 不动。

重新打开 Codex，选择 `$zhul-sales-assistant`，明确“同意 Beta/Draft，Sandbox，仅合成资料，不联网、不发送”。输入客户原话、业务目标和渠道。新 app-server 的项目级 skills/list 已实际发现包内 Beta（准确路径、enabled=true）；**用户级新对话及模型实际参考读取尚未验收**，不以项目发现替代完整升级验收。当前运行的旧会话不主动刷新；若要确保使用新版本，请新开会话。

## 更新控制（不再需要 Git checkout）

以下入口是已首装的本地代码，macOS 的 `~` 写成实际用户路径或放在引号外；Windows 使用 `%USERPROFILE%` 对应绝对路径。

```sh
python3 ~/.zhul-sales-assistant-updater/runtime/install.py beta status
python3 ~/.zhul-sales-assistant-updater/runtime/install.py beta check
python3 ~/.zhul-sales-assistant-updater/runtime/install.py beta pause
python3 ~/.zhul-sales-assistant-updater/runtime/install.py beta pin --version v0.1.0-beta.1
python3 ~/.zhul-sales-assistant-updater/runtime/install.py beta unpin
python3 ~/.zhul-sales-assistant-updater/runtime/install.py beta resume
python3 ~/.zhul-sales-assistant-updater/runtime/install.py beta rollback --backup <status列出的备份ID> --confirm
```

`status` 校验本地收据和所有文件；`check` 立即检查并应用获批更新（固定版本时不更新）；`pause` 关闭自动应用，手动 `check` 仍是明确授权的检查；`pin` 固定当前已装版本。回滚保留当前版本备份、暂停自动更新并固定恢复版本，避免马上升级回去。非托管/被改动的旧备份拒绝自动恢复，需人工核对后恢复目录。历史备份不自动清理，注意磁盘空间。

macOS 用户级 LaunchAgent：`com.zhul.sales-beta`；Windows 用户级任务：`ZHUL-Sales-Beta`，InteractiveToken/LeastPrivilege，每小时、用户登录时运行。定时任务运行已审阅本地 Python，不调用模型。首次记录 Codex/gh 绝对路径，避免计划任务 PATH 与终端不同。网络失败、登录失效、无获批版本、权限不足、同版本包被替换、摘要错误、权限变更或本地修改都会停止。暂停仍保留任务定义，回调不联网。卸载计划任务由用户在 launchd/任务计划程序停用；不要清除备份来“修复”失败。

更新采用暂存、完整备份、重命名发布与恢复日志，并非跨平台单次系统调用交换目录。切换有短暂路径间隙；未保证断电持久性或恶意并发安全。请勿同时运行旧统一安装命令修改该 Skill。旧参考保留在原相对路径，新入口绑定版本路径；运行中会话没有热替换保证，需新会话。参见 [ADR](../../docs/adr/0026-sales-beta-local-updater.md)。

## 发行准入与最终批准

修复版只读取固定仓库 `zhul-cloud/zhul-ai-skills` 的非 Draft Pre-release，不下载分支、PR 或浮动脚本。Release body 必须含：

```text
ZHUL_BETA_APPROVAL_COMMENT_ID=<本仓库负责人审批评论的数字ID>
```

负责人在本仓库 PR/issue 手工签署的评论必须含（**开发者不能代签**）：

```text
ZHUL_BETA_APPROVED_MANIFEST_SHA256=<批准包对应的Manifest SHA256>
```

仓库 ID 必须为 `1457723151`，仓库所有者与审批评论作者的 ID 必须同为 `131134476`，作者登录名必须为 `zhul-cloud`。仓库可为公开或私有，试用范围仍由负责人批准。Manifest 绑定源码 commit、唯一名称、版本、范围、兼容性、包摘要、每个参考文件摘要；未经批准的包不能触发更新。依赖 GitHub TLS/账号权限，不是离线签名；负责人评论删除/撤回或摘要变更会阻断后续升级。自动安装不扩大模型/工具权限。bootstrap 不自动更新；若未来需要变更新版本更新器，必须另行审阅和安装。

构建与版本固定：从干净、已提交源码运行：

```sh
python3 distribution/build_sales_beta.py --expected-commit <完整源码Commit> --output <尚不存在的本地输出目录>
```

输出 Skill ZIP、bootstrap ZIP、manifest.json 和 SHA256SUMS；ZIP 固定时间戳、排序，可重建对比。所有安装内容为本仓库固定资料，不依赖研发者私有模板。最终源码、包摘要、验证及 Release Notes 见 [Beta 验证记录](../../applications/sales-assistant/beta-delivery.md)。审批前不创建 Pre-release、不上传公共市场。

## 反馈

向负责人提交脱敏条目：版本（`status`）、合成场景、预期、实际表现、严重程度（critical/functional/usability）、复现步骤、是否超时与本地证据指纹。不要提交真实客户原话、身份、账户、报价或凭据。人工/独立 HCQC 与正式发布门禁独立保留，Beta 名称不表示 Verified。
