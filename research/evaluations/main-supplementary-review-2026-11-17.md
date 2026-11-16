# main 补充审核：查漏报告 · 2026-11-17

当前真实行为验收：SAI 探索 0/134、正式 0/402；KE 0/216；KA 0/144。38 项注册技能均为 Draft。本轮没有运行任何模型行为测试，数字沿用[当前交接](../../context/HANDOVER.md#当前状态)。

本报告是对[固定基线只读审核](main-readonly-review-2026-11-16.md)的查漏，不重复其中已有的 12 项。审核基线为 main `f58a8c5`。结论：**新增 11 项，中 3、低 8，没有新的高级别问题**。另有 1 项此前发现的问题已在 [PR #41](https://github.com/zhul-cloud/zhul-ai-skills/pull/41) 中修复，列在末尾供对照。

审核者是 Claude，与原审核的执行者（Codex）不是同一种模型。本报告只读，没有修改任何实现、技能、注册表或既有文档；修复由 Kevin（提交作者“烛龙开源”）负责。

## 分级

- 高：会造成数据丢失、越权、安全问题，或者把失败报成成功。
- 中：会让结果出错、不稳定或无法复现，或者让评测无法按计划执行。
- 低：提示信息、重复、维护性问题，不影响结果。

每条分开写事实、影响和建议。“事实”是读代码或实际运行确认的；“影响”里凡属推断的会注明。

## 中

### S-M01 · SR 校验脚本把注册表锁在固定提交上

- **事实**：[verify.py:39](../../evals/skill-review-repair-001/verify.py#L39) 要求 `registry/skills.json` 的 Git blob 等于固定基线提交中的同名文件；[第 44 行](../../evals/skill-review-repair-001/verify.py#L44) 和[第 49 行](../../evals/skill-review-repair-001/verify.py#L49) 对每个注册回归项和候选原件做同样的要求。
- **影响**：注册表或任一被固定的原件发生正当改动后，该脚本即失败，直到有人更新 manifest 的基线。原审核 M08 建议把它接入 `run_checks.py` 和 CI；按现在的写法，接入后每次改注册表 CI 都会失败。这是确定的后果，不是推断。
- **建议**：先定义重新固定的流程，再接入统一检查：注册表或原件变化后由谁、用什么命令更新 manifest 的基线提交和 blob，更新时必须核对哪些内容。同时让脚本能在浅克隆下运行，或写明所需的克隆深度。

### S-M02 · 销售评测脚本的命令行在结论为 blocked 时仍退出 0

- **事实**：[sales_integration.py:388–395](../../evals/sales_integration.py#L388) 的 `main` 没有返回值，[第 399 行](../../evals/sales_integration.py#L399) 直接调用 `main()`。`report` 子命令只打印 `decision` 字符串；`decision` 的初始值是 `blocked`（[第 354 行](../../evals/sales_integration.py#L354)）。整个 `main` 也没有异常处理，输入不合法时抛出未处理的异常。
- **对照**：[engine.py:205](../../evals/engine.py#L205) 和 [native.py:106](../../evals/native.py#L106) 在结果未通过或不完整时退出 2。
- **影响**：依赖退出码的脚本或 CI 步骤会把 `blocked` 当成成功。目前没有自动流程调用 `report`，所以尚未造成实际误判；这一点是基于对仓库内调用方的检索得出的。
- **建议**：`report` 按 `decision` 返回退出码，`blocked` 为非零；为各子命令补上与其他脚本一致的错误输出。补一个通过子进程运行、断言退出码的测试。

### S-M03 · 安装器分发的四个应用入口不在应用注册表里，名称和版本写死在代码中

- **事实**：[registry/applications.json](../../registry/applications.json) 只登记了 `customer-due-diligence` 一项。[install.py:76–108](../../install.py#L76) 另外构造了 `zhul-sales-assistant`、`zhul-sales-assistant-practice`、`zhul-knowledge-assistant`、`zhul-content-assistant` 四个入口，它们的名称、版本文字（例如 `v0.1.0 Draft`、`v0.1.0-practice.1`）和说明直接写在代码字符串里。
- **影响**：这四个入口的版本和状态没有权威记录，应用文档或指令更新后，安装器里的版本文字不会跟着变，也没有检查能发现两者不一致。属于推断的部分：目前尚未观察到实际不一致。
- **建议**：给这四个入口一个可核对的版本来源，例如在应用注册表中登记，或者用测试把安装器里的版本文字与各应用文档中的版本绑定。应用注册表目前要求每个应用都有工作流和输入输出契约，手工应用不满足，是否放宽这一要求需要负责人决定。

## 低

### S-L01 · 卸载默认全选时在部分安装的情况下被拦住，报错看不出原因

- **事实**：[install.py:269–272](../../install.py#L269) 在卸载前对每个选中的入口调用 `installed`；未安装的入口会使 `manager.tree` 抛出 `invalid directory`。不带 `--select` 时选中的是全部 43 个入口。
- **实测**：临时项目中只安装 `first-principles` 和 `critical-thinking`，执行 `uninstall --allow-draft --confirm`，输出 `{"status": "blocked", "reason": "invalid directory"}`，退出 2。
- **影响**：[安装规范:18](../../hosts/universal-installer.md#L18) 已写明部分安装要用 `--select`，所以行为与文档一致；但 [README:147](../../README.md#L147) 的卸载示例在部分安装时不可用，报错也没有指出是哪个入口。
- **建议**：报错写明未安装的入口名称和应使用 `--select`。

### S-L02 · update 和 uninstall 无改动时也创建归档目录，并输出两行 JSON

- **事实**：[install.py:276](../../install.py#L276) 在循环之前就创建归档目录；[第 379 行](../../install.py#L379) 和[第 386 行](../../install.py#L386) 各输出一个 JSON 对象。
- **实测**：对已是最新的入口连续执行两次 `update`，`.zhul-library-backups` 下留下两个空的 `update-*` 目录。
- **建议**：有内容需要归档时才创建目录；输出合并为一个 JSON 对象。

### S-L03 · 多入口的替换和更新不是整体原子的

- **事实**：[install.py:248–261](../../install.py#L248) 和[第 277–297 行](../../install.py#L277) 逐个入口移动和发布。中途某个入口失败时，之前的入口已经替换完成，尚未处理的暂存目录留在 `.zhul-library-backups` 下。
- **影响**：单个入口的替换有回退，不会丢失内容；但一次操作可能停在“部分入口是新版本”的状态。推断：需要操作者再次运行才能收敛。
- **建议**：在规范里写明这一行为和重跑方式，或者在失败时回退本次已完成的入口。

### S-L04 · 文档链接检查只覆盖 94 个文件

- **事实**：[validate_docs.py:59–76](../../scripts/validate_docs.py#L59) 只检查固定名单中的 README 和各技能的 README，按当前注册表共 94 个文件。仓库已跟踪的 Markdown 文件有 426 个。
- **实测**：用同一个检查函数扫描全部 426 个文件，当前失效的本地链接为 0。
- **影响**：交接文档、审核报告、`docs/` 下大部分文件的链接没有持续检查，今后出现失效链接不会被发现。
- **建议**：链接检查扩大到全部已跟踪的 Markdown 文件；“必须存在的 README”名单保持不变。

### S-L05 · 技能校验脚本用 assert 做检查

- **事实**：[validate.py:11–51](../../scripts/validate.py#L11) 的全部校验都是 `assert` 语句。
- **影响**：以 `python -O` 或设置了 `PYTHONOPTIMIZE` 的环境运行时，这些检查全部被跳过，脚本照常打印通过。当前 CI 没有这样运行。
- **建议**：改为显式判断并抛出异常。

### S-L06 · 销售原生打包脚本没有错误处理，校验失败时留下压缩包

- **事实**：[native_sales.py:82–86](../../hosts/chatgpt/native_sales.py#L82) 的 `main` 没有异常处理，出错时抛出未处理的异常，与同目录其他脚本输出 `blocked` JSON 的做法不一致。[第 67–71 行](../../hosts/chatgpt/native_sales.py#L67) 先写入压缩包再校验，校验失败时已写入的文件保留在原处。
- **建议**：统一错误输出；校验失败时不留下可能被误用的压缩包，或者明确标出它未通过校验。

### S-L07 · 特定企业的未批准评分配置随通用安装包分发

- **事实**：[universal.py:21](../../hosts/universal.py#L21) 把 `profiles/enterprise/fouwell/customer-research-v0.1.json` 作为 `enterprise-profile.json` 打进客户背调入口；该文件的状态是 `proposed-not-approved`，内容是评分权重。安装器的全量目录包含这个入口。
- **已有防护**：[project-instructions.txt](../../hosts/chatgpt/project-instructions.txt) 明确要求评分配置未批准时不输出数字评分；[工作流引擎:106–107](../../workflows/customer-due-diligence/engine.py#L106) 在导入报告时拒绝任何非空评分。
- **影响**：行为上有防护，未发现会输出未批准评分的路径。需要负责人决定的是：通用安装包是否应该携带某一家企业的配置。[技能规范](../../docs/skill-specification.md)要求避免企业硬编码。
- **建议**：由负责人确认这是有意的设计还是应改为可替换的配置；本条不建议在未决定前修改。

### S-L08 · 微信上游解析器的加载只捕获部分异常

- **事实**：[wechat_adopt_tool.py:89–93](../../workflows/knowledge_value_chain/wechat_adopt_tool.py#L89) 捕获 `OSError`、`ValueError`、`AttributeError`、`SyntaxError`。被固定的上游代码在[第 52 行](../../workflows/knowledge_value_chain/wechat_adopt_tool.py#L52)执行时如果抛出其他异常（例如导入失败），会以未处理异常退出。
- **说明**：这段代码执行的是按 SHA-256 和 Git blob 固定、并要求显式确认已审阅的上游字节，没有发现它会执行未固定的内容。
- **建议**：把加载阶段的其他异常也转成统一的 blocked 输出。

## 已在 PR #41 中修复

**CI 并发组让排队中的 main 运行被顶替。** main 的 push 和手动触发原先共用一个并发组，排队中的运行会被更新的一次替换。[PR #41](https://github.com/zhul-cloud/zhul-ai-skills/pull/41) 已改为各自独立成组，同一 PR 修复了原审核的 M03。该 PR 尚未合并，也尚未在 GitHub Actions 上实际运行。

## 覆盖范围

| 范围 | 做法 | 结果 |
|---|---|---|
| 安装与分发 | 完整阅读 `install.py`、`distribution/manager.py`、`hosts/universal.py`、`hosts/sales_quickstart.py`、`hosts/chatgpt/export.py`、`hosts/chatgpt/native_sales.py`、`hosts/workbuddy/package.py`；在临时目录用合成项目实测安装、更新、卸载 | S-M03、S-L01、S-L02、S-L03、S-L06、S-L07 |
| 评测脚本 | 完整阅读 `evals/engine.py`、`evals/native.py`、`evals/lab.py`；阅读 `evals/sales_integration.py` 的装载、校验和报告部分；用合成数据复现原审核 H01 | S-M02 |
| 运行时与应用启动 | 完整阅读 `runtime/planner.py`、`runtime/capability_permissions.py`、`applications/launch.py`、`applications/invoke.py` | 未发现问题 |
| 客户背调流程 | 完整阅读 `workflows/customer-due-diligence/engine.py`、`inputs/customer-due-diligence/normalize.py` 和 `validate.py` | 未发现问题 |
| 联网摄取 | 阅读 `online_intake.py` 的地址校验、DNS 检查、固定地址连接和主流程；完整阅读 `wechat_adopt_tool.py`；阅读 `native_intake.py` 的调用部分 | S-L08；地址与重定向防护未发现绕过 |
| 校验脚本 | 完整阅读 `scripts/validate.py`、`scripts/run_checks.py`；阅读 `scripts/validate_docs.py` 的检查逻辑；对全部 426 个 Markdown 文件运行链接检查 | S-L04、S-L05 |
| SR-001 | 阅读 `verify.py` 的固定与映射检查 | S-M01 |
| 其余代码 | 只按高风险模式检索（删除、子进程、动态执行、网络、宽泛异常捕获）：`inputs/customer-due-diligence/semantic.py` 和 `adapter.py`、`outputs/customer-due-diligence/validate.py` 和 `render.py`、`workflows/knowledge_value_chain/` 下的 `pipeline.py`、`bridge.py`、`content_product.py`、`content_product_demo.py`、`host_capabilities.py`、`provided_intake.py`、`wechat_reader.py`，以及 `applications/knowledge-assistant/preview.py`、`scripts/audit_visual_assets.py` | 检索到的位置逐一查看，未发现问题；这些文件没有逐行通读 |
| 注册表与版本 | 用脚本核对技能注册表、组合清单、应用注册表，以及文档和清单中对三项已升级技能的版本引用 | 除原审核 M04 外未发现过期引用；S-M03 |
| 保密 | 在全部已跟踪文件中检索邮箱、手机号、常见密钥格式 | 未发现 |

## 没有做的

- **应用层指令没有通读。** `applications/` 下销售助手、知识助手、内容助手的指令和编排规范，本轮只核对了它们被安装器引用的方式，没有逐份阅读正文。这部分仍可能有漏报。
- **评测案例的内容没有逐题审。** 只核对了各套评测的案例数量；案例输入是否自足、判据是否可判，本轮没有在原审核 M05 之外继续查。
- **知识资产只做了保密检索。** `knowledge/` 下 51 个文件的来源、版本、适用范围是否符合知识规范，本轮没有逐份核对。
- 没有运行模型行为测试、真实宿主或实际的 GitHub Actions。
- 行号对应基线 `f58a8c5`。实测只用临时目录和合成数据，产物已清理。
