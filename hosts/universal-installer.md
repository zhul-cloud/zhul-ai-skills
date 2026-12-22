# ZHUL Universal Installer · 烛龙统一安装器

Codex 三助手请使用[新版说明](codex/assistants.md)。`--assistants` 仅选择这三个应用，其他入口仍遵循各自的试用条件。以下保留早期安装方案。

v0.1.0 Draft · [首页 Quickstart](../README.md#quickstart) · [实现](../install.py) · [回归用例](tests/test_universal_installer.py).

## 第一阶段：Codex 使用唯一烛龙销售助手名称（PR #58 候选）

负责人明确：业务员在 Codex 中安装 ZHUL AI Skills 后仅选择 **`$zhul-sales-assistant`**。不得向业务员分发独立的 vNext/Practice 名称；单独 ERP 界面在后续 ERP 项目实现。

PR #58 对 Codex 的 `zhul-sales-assistant` **替换候选包内容**，同时保留旧冻结原始源文件及非 Codex 宿主的历史内容。Codex 的分发入口数量维持43项，**不是**新增第44项。当前 PR 仍为受控合成 Draft，不能按 main 已发布处理。

首次安装（已审核的 PR #58 checkout，仅一项）：

```sh
python3 install.py install --host codex --scope user --select zhul-sales-assistant --allow-draft --confirm
python3 install.py verify --host codex --scope user --select zhul-sales-assistant
```

已经安装过旧版同名 `zhul-sales-assistant` 时，**不能直接覆盖**；当前提供的明确迁移命令会先归档受管理的旧版，再原子切换，且默认拒绝未经管理或被篡改的安装：

```sh
python3 install.py install --host codex --scope user --select zhul-sales-assistant --allow-draft --confirm --replace-existing
python3 install.py verify --host codex --scope user --select zhul-sales-assistant
```

**上述是旧版安全替换命令。** Beta 自动更新的新入口统一见 [一次安装与本地更新](codex/sales-beta.md)，不要用普通 replace-existing 覆盖已加入 Beta 通道的版本。以下为历史需求说明： 负责人要求补齐已批准 Beta Release 通道的自动检查/下载/签名或摘要校验、预检、备份、原子切换、失败回滚和版本固定。必须用单独授权的本地更新器（而不是令 SKILL.md 自动执行 Shell），不下载执行未审脚本、不自动应用研发分支或未审批发布、不改变模型/工具授权。可自动安装经批准的更新，但**已经打开的 Codex 会话不承诺热交换；在下一新会话生效**。实际已验与未验范围以 Beta 操作说明为准，不将工程测试等同于宿主发现或正式发行。发布前需经过新版本本人授权和独立安装/发现核查。

重新打开 Codex，明确选择 `$zhul-sales-assistant`；只用合成或已被授权且妥善处理的资料，当前 Beta 仍限合成。不要声称已加载没实际读取的引用。不允许自动发送客户消息或访问 ERP。

## One library, four hosts
负责人要求一次安装、按需调用。当前候选覆盖 registry/skills.json 全部 40 项 Draft（原始 SKILL.md 逐字节保留在 references/source.md；生成独立入口以要求显式选择和 Draft 同意，附同目录现有 Markdown references），以及四个应用入口：zhul-customer-due-diligence（现有注册应用）、zhul-sales-assistant（冻结 v0.1.0）、zhul-knowledge-assistant（固定六项候选 pins）、zhul-content-assistant（现有手工 v0.1.0）。三个手工应用不是新注册项；不升级销售 v0.2，不改变任何原始 Skill 或冻结文件。
另新增 zhul-sales-assistant-practice 独立 Draft 入口，复用原销售两项固定 Domain 字节并附权限协议、HCQC；全量分发共 45 个入口，注册技能为 40（2026-12-22 新增两项独立站 Draft；其中站点检查技能的评分脚本按名单随 Codex 和 Claude Code 的入口分发，上传包不带，见下文“随入口分发的脚本”）、应用仍为四个候选/入口类别。原离线销售包不变。见 [Practice 指令](../applications/sales-assistant/practice-instructions.md)。
复用 native_sales payload、既有客户背调资产收集及 manager 路径守卫；背调包保留已有 Fouwell 未批准示例配置，不得将其作为批准政策。仅分发指令与现有明确参考；不复制整个企业知识库、原始业务/客户数据、名单以外的执行脚本或 AGENTS.md，不自动加载所有能力。仓库级规范、外部知识等缺失时按原指令停止或降级，须显式提供适用材料。若注册项增加新状态、依赖或非现有参考格式，先评审分发支持。
[Codex/Claude user scope](https://developers.openai.com/api/reference/cli) 支持 ~/.agents/skills 与 ~/.claude/skills，或显式项目路径。平台实际技能发现、同名冲突、引用访问和行为仍待验证；不能推断云端同步。ChatGPT [Skills 官方说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) 限符合条件的工作区（未默认支持 Plus）；[WorkBuddy 技能结构](https://open.workbuddy.cn/docs/skill) 支持单根技能格式。统一 export 每入口一个 ZIP，生成清单并校验内容；不假设一个 ZIP 可安装多个入口，不自动上传，真实导入待验。
## 随入口分发的脚本
负责人 2026-12-22 决定（[ADR-0028](../docs/adr/0028-standalone-site-capability.md)）。安装器里的 `SCRIPTS` 名单逐个写明可分发的脚本及其 Git blob 值，目前只有 `site-seo-geo-audit` 的 `scripts/site_score.py`。技能目录里出现名单外的脚本，或脚本内容与固定值不符，`install.py` 对所有宿主都报 blocked，先评审再更新名单。脚本只进 Codex 和 Claude Code 的入口，并记入该入口的 SHA-256 回执；ChatGPT、WorkBuddy 的 ZIP 不带脚本，这两个宿主里评分一步按技能说明标为 not-run。安装器不运行脚本，不改宿主权限；脚本能否运行由宿主和用户决定。已装过旧版 `site-seo-geo-audit` 的，用 `update` 换成带脚本的入口。

## 随入口分发的站点素材
负责人 2026-12-23 决定：字体以及同类的公共素材放进技能的素材文件夹，建站时直接复制使用。安装器里的 `ASSETS` 名单逐个写明可分发的素材路径及其 Git blob 值，目前只有 `b2b-inquiry-site` 的 `assets/`：五份样式、一份浏览器脚本、风格卡模板、两份说明，以及 11 个开源字体文件和 9 份许可文本。素材是给生成的站点用的静态文件，不在安装的机器上运行；其中的脚本会在访客的浏览器里运行，所以与脚本一样按固定值管理：技能目录里出现名单外的素材，或内容与固定值不符，`install.py` 对所有宿主都报 blocked，先评审再更新名单。素材进所有宿主的包：Codex 和 Claude Code 的入口（记入回执），以及 ChatGPT、WorkBuddy 的上传包。上传包带素材是负责人 2026-12-23 的决定，只适用于 `ASSETS` 名单里的入口，其余入口的上传包仍然只有说明和参考文件，脚本仍然不进上传包。`b2b-inquiry-site` 的上传包因此约 430 KB，其余包不超过 23 KB。上传宿主能不能读出并复制包里的字体文件没有实测；复制不了时技能不引入字体样式，页面用系统字体。字体文件同样逐个登记固定值。

## Windows 上入口目录的读取权限
2026-12-22 在 Codex CLI 里实测发现并修复（[记录](../evals/standalone-site-005/host-check.md)）。此前安装器用 `tempfile.mkdtemp` 建暂存目录，这种目录只对所有者开放；在 Windows 上，入口建成并改名到技能目录后仍带着这份限制。运行宿主的本人能读，所以技能能被列出；Codex 把命令放在另一个沙箱账户下执行，就读不了入口里的文件。现在暂存目录按普通方式创建，入口的权限与所在技能目录一致，并有测试覆盖安装、更新和替换三条路径。

用旧版安装器在 Windows 上装过的入口不会自动修复：卸载后重装，或在 PowerShell 里运行 `icacls <入口目录> /reset /T`。`distribution/sales_beta.py` 的更新器使用同一种暂存方式，尚未修改和验证。

## 按操作系统安装
[首页 Quickstart](../README.md#quickstart) 提供 macOS Terminal、Windows PowerShell、Linux Bash 三套完整命令，默认 clone main。安装器纯 Python，使用 pathlib.Path.home()；macOS/Linux 下为 ~/.agents/skills 或 ~/.claude/skills，Windows 下为当前 Python 用户主目录中的 .agents/skills 或 .claude/skills（通常 C:\\Users\\用户名）。不要使用管理员/sudo，确保宿主与安装器使用同一用户及文件系统。Windows 运行 py -3，若无 launcher 可使用经版本核实的 python；macOS/Linux 使用 python3。先核对 Git 与 Python 3.12/3.13，缺失则从官方渠道安装。安装路径与宿主发现不是同一证据。
WSL 应在 WSL 内用 Linux 命令，并在该环境运行宿主；Windows 和 WSL 的安装互不假定可见。安装器不更改 PowerShell 执行策略、系统 PATH、权限或宿主配置。路径包含空格时引用整个 --project 参数。遇到同名/权限/路径问题停止，不覆盖非托管技能、不绕过链接防护。
当前工程 CI 历史覆盖 Ubuntu 与 Windows（Python 3.12/3.13）；macOS 原生、WSL 及具体客户端尚未实际验收。平台客户端或账号不支持时，不承诺可安装；ZIP 可在获准的 Python 环境构建，导入按客户端能力处理。
## 命令与安全
从获准的可信 checkout 根目录运行（Python 3.12+，无需第三方依赖），关闭目标宿主会话。示例在首页；默认 all/user，--select NAME 可重复；--all 与 --select 互斥。install/verify/list/update/uninstall 仅 Codex/Claude Code；ChatGPT/WorkBuddy 仅 export/list（list 是候选目录，不是账户已安装列表）。install/update/uninstall/export 均需 --confirm --allow-draft。先审查可信源码，不能把不可信 repo 的 Python 当作安全沙箱。
- install：预检全部选择项；相同且完整的已托管入口可重跑，非托管/被改动/不同版本须停止；不覆盖冲突。若宿主其他发现根存在同名系统 Skill（如 skill-creator），须检查真实来源，不以名称证明已加载烛龙版本。可先用独立项目 scope 或明确选择入口。
- list / verify：根据本地 receipt 与 SHA256 判断选定入口当前、其他内容版本、缺失或未托管/修改；不表示签名、真实发现、行为或资格。
- update：从显式审核的新 checkout 比对内容摘要；只更新完整且托管的项，增加缺失项，先归档旧内容再置换。不是自动更新；内容版本不是 SemVer 强制升级，旧注册项不自动删除。已删除的注册项须人工另查，不自动覆盖。单操作者，逐项操作，不提供跨全库事务或恶意并发防护。
- uninstall：先核全部选择项的完整性，再将目录移至发现路径外的 .zhul-library-backups 下，不永久删除任何文件；部分安装用 --select。保留旧内容与 receipt；恢复前人工核验相应归档，关闭宿主，把完整目录移回不存在的原路径，并以相应可信旧 checkout verify。无自动 rollback，勿用覆盖恢复。若错误或部分处理，保留现场与备份，不盲目重试，不提交本地备份到 Git。
- 旧 distribution/manager.py 和 sales_quickstart.py 单应用入口仍兼容、各自的托管格式不混用。现有手工或托管第三方目录不接管。没有网络访问、模型调用、生产动作、安装账号权限或自动发布。全库安装与每个入口的明确同意独立。
## Existing skill conflicts
既有技能目录中可以存在第三方符号链接。仅检查选定名称；无关链接不影响安装。默认同名非托管目录、文件或链接停止并报告具体路径；不要删除、移动或覆盖原技能。确认保留原技能时，可显式使用：

```bash
python3 install.py install --host codex --all --allow-draft --confirm --skip-conflicts
python3 install.py verify --host codex --all --skip-conflicts
```

Windows 将 python3 替换为 py -3。输出 count 为实际选择并校验的数量，requested 为原请求数量，skipped 为未安装/未校验的冲突项；partial 不是全量成功。此选项仅限 native install/verify；存在 receipt 的非链接托管项仍须完整性验证，修改或损坏继续阻断。不会跟随冲突链接、放宽根路径/内部链接守卫、接管第三方技能或删除内容。若需同时使用烛龙同名版本，可在独立项目中安装该项并确认实际宿主发现来源；全局名称重命名不是本次修复。
### 统一测试版本：备份并替换
关闭宿主，在已经审核的源码根目录运行（Windows 将 python3 换为 py -3）：
```bash
python3 install.py install --host codex --all --allow-draft --confirm --replace-existing
python3 install.py verify --host codex --all
```
仅显式选定的同名入口可被替换；无关技能保持原样。先预检托管完整性并建立已验证的新入口，再通过重命名把旧目录、普通文件或链接本身移动到发现路径之外的 .zhul-library-backups/replace-*，不遍历或改写链接目标。输出 archive 与 replaced；保留备份，不自动删除、跨全库事务或自动回滚。已被篡改的托管项仍拒绝覆盖。相对链接归档后可能无法解析，恢复必须移动回原路径，不要复制链接目标。关闭宿主、核对备份和安装位置，移走新的对应入口后才能恢复旧入口；勿覆盖其他目录。其他宿主发现根仍可能存在同名技能，须实际核对来源。此开关仅 native install，不能与 --skip-conflicts 同用。
## Interrupted installation
安装本身完全离线；网络中断若发生在 git clone/pull，先恢复可信 checkout，再执行安装。关闭宿主，单操作者运行。新入口与 update 缺失入口均先在发现路径之外的 .zhul-library-backups/stage-* 完整写入及校验，再以同文件系统目录重命名发布；已验证且匹配的入口不重写。替换过程中旧入口归档后若进程中断，重跑会补齐缺失入口并保留原备份。暂存失败不发布；残留 stage 仅留作排查，不自动执行或清除。此为逐入口恢复，不承诺全库事务、断电持久性或恶意并发安全。
重跑与首次相同的命令即可：
```bash
python3 install.py install --host codex --all --allow-draft --confirm --replace-existing
python3 install.py verify --host codex --all
```
旧版可能留下没有 receipt 的不完整目录，显式 replace-existing 会将其归档。若旧 receipt 损坏、内容不一致或人为修改，默认停止；确认要以可信仓库内容恢复后额外使用 --repair-existing（必须与 --replace-existing 同用）。这同样仅归档选中同名入口本身，不跟随链接目标，不删除无关技能；包含用户修改的旧内容也保留。Windows 使用 py -3。普通重试不需要 repair，也不需要先卸载。旧备份、暂存目录需要人工核对后处理。ZIP export 的既有新输出目录约束不变；账号导入由宿主控制。
## 验收
离线回归覆盖全量目录、两个宿主临时用户路径、重复安装、冲突拒绝、内容改动阻断、升级及归档卸载、各 ZIP。实际 CI 以对应提交为准；真实宿主至少记录可见入口、明确选择、实际参考加载、首次合成回答、非触发/无授权条件、工具边界。先 Codex 销售助手虚构案例，不混入正式行为评估，后续逐宿主验收。未执行真实安装/发布。
