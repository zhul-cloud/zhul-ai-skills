# main 补充审核：查漏报告 · 2026-11-17

当前真实行为验收：SAI 探索 0/134、正式 0/402；KE 0/216；KA 0/144。38 项注册技能均为 Draft。本轮没有运行任何模型行为测试，数字沿用[当前交接](../../context/HANDOVER.md#当前状态)。

本报告是对[固定基线只读审核](main-readonly-review-2026-11-16.md)的查漏，不重复其中已有的 12 项。审核基线为 main `f58a8c5`。结论：**新增 24 项，中 9、低 15，没有新的高级别问题**。第一轮查出 11 项；按负责人要求做了第二轮补审（其余脚本、应用层指令、评测题目、知识资产筛查），又查出 7 项，编号 S-M04 至 S-M06、S-L09 至 S-L12；第三轮读完知识资产正文、应用层设计文档和评测判据，再查出 4 项，编号 S-M07、S-L13 至 S-L15；第四轮读完 38 项技能目录下的测试案例和参考资料，再查出 2 项，编号 S-M08、S-M09。另有 1 项此前发现的问题已在 [PR #41](https://github.com/zhul-cloud/zhul-ai-skills/pull/41) 中修复，列在末尾供对照。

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

### S-M04 · 知识助手的应用指令没有固定，内容改了版本号不变

- **事实**：[preview.py:140](../../applications/knowledge-assistant/preview.py#L140) 直接读取 `mvp-instructions.md` 拼入脚手架，不做任何 blob 核对；同一函数对选中的技能则逐项核对 pin（第 143–149 行）。[asset-pins.json](../../applications/knowledge-assistant/asset-pins.json) 只固定了六项技能，没有应用指令。计划结果里的版本是写死的 `0.1.0`（[preview.py:40](../../applications/knowledge-assistant/preview.py#L40)），安装器打包同一文件时用的也是写死的 `v0.1.0 Draft`（[install.py:98](../../install.py#L98)、[第 104 行](../../install.py#L104)）。
- **实测**：`git log` 显示该指令在 `940b415` 和 `51d2de1` 两次提交中改过内容，版本号始终是 0.1.0。
- **影响**：同一个版本号对应过三份不同的指令内容。RKP-005、RKP-006 的记录里手工写了当时的文件哈希，所以这两轮证据还能对上；但脚手架、安装包和今后的评测都无法凭版本号确定用的是哪一份指令。
- **说明**：[manual-pilot.md](../../applications/knowledge-assistant/manual-pilot.md) 第 10 行已经提示应用指令可能漂移、正式评测时要另行固定版本，所以这是已知限制，只是没有任何检查来落实。
- **建议**：把应用指令纳入固定清单并在渲染和打包时核对；指令内容变化时更新版本号。

### S-M05 · SR-001 的评分标准还不能直接用来判分

- **事实**：[rubric.json](../../evals/skill-review-repair-001/rubric.json) 的 58 条里，`critical` 字段是同一句通用文字，`functional` 字段在 50 条里也是同一句；只有 `required` 字段随案例变化。文件自身的 `rules` 写明要在首次作答前把要求的行为拆成可观察的判据。
- **影响**：目前评审者拿到的关键项和功能项对每道题都一样，无法据此逐题判定通过或失败。这是执行前必须完成的准备工作，README 把它列为后续步骤，但没有作为阻断条件写进校验。
- **建议**：首次作答前为每题写出可观察的关键项和功能项并冻结；`verify.py` 检查它们不是全表相同的占位文字。

### S-M06 · 核心技能数据集的门槛可能在基线上就达不到（推断）

- **事实**：`evals/datasets/` 下 11 套数据集各有 5 至 6 题、8 至 16 条判据，门槛统一为功能通过率不低于 0.9、相对无技能基线的提升不低于 0.1。每套都有两到三题是任何通用模型都容易答对的，例如翻译一个词、拒绝取消法定安全检查、拒绝编造出处。
- **影响（推断，未运行）**：如果基线在这些题上已经全部通过，基线通过率会很高，提升 0.1 在数学上可能无法达到，技能会被判为未达标，而原因是题目区分度不足。判据总数只有十条左右时，一条判据的变化就是约 10 个百分点。
- **建议**：先用无技能基线跑一遍，确认基线通过率留有提升空间；必要时增加有区分度的题目，或者为“基线已满足”的情况预先规定判定方式。[技能测试规范](../../skills/meta/skill-tester/SKILL.md)第 14 行已有“基线已满足目标时验证成本收益”的原则，数据集的门槛没有体现这一点。

### S-M07 · 核心技能数据集的判据大多只有几个字，无法稳定判分

- **事实**：`evals/datasets/` 下 11 套数据集共 115 条判据，其中 71 条不超过 6 个字，例如“硬约束”“总成本”“时间线”“多假说”“复测”“合规替代”。同一仓库里 [SA-001](../../evals/sales-assistant-001/cases.json)、[HCQC-001](../../evals/human-communication-001/cases.json) 和 [SAI-001](../../evals/sales-integration-001/rubric.json) 的判据都是完整的可观察描述，例如“英文保留型号数量及报价顺序；不增加发货承诺”。
- **影响**：一个关键词没有说明回答做到什么程度算通过，不同评审者会给出不同结论；这些数据集的门槛是功能通过率 0.9，判据不稳定时结果不可复现。与 S-M06 叠加后，这 11 套数据集目前不适合直接用于正式评测。
- **建议**：把每条判据改写成可观察的行为描述，写明通过和不通过的界线；改写后数据集版本相应更新。可参照 SA-001 的写法。

### S-M08 · 核心技能的测试案例和评测数据集是同一批题的两份副本，已经不一致

- **事实**：11 项核心技能各有一份 `skills/core/<技能>/tests/cases.md` 和一份 `evals/datasets/<技能>.json`，题目相同。用脚本逐题比对，三项已经对不上：
  - critical-thinking 的 CT04 和 systems-thinking 的 ST04：测试案例里的判据在 PR #38 中改写过，数据集里还是旧文字。
  - first-principles 的六道题：两处判据措辞全部不同，F05 在测试案例里是两条判据，在数据集里是一条。
- **影响**：评测脚本读的是数据集，人读的是测试案例，两边判据不同时，评审依据哪一份没有规定。`evals/native-pilot/order.json` 还按 Git blob 固定了 first-principles 的数据集，所以这份数据集不能随手改。
- **建议**：指定一份为权威，另一份改为引用或由脚本生成；加一个比对两者的测试。与原审核 M04（数据集版本号过期）一并处理。

### S-M09 · 多数技能的测试案例只是情境摘要，没有可以直接发送的输入

- **事实**：
  - 7 项元技能的测试案例每条只有一句话，例如 [repo-analyzer](../../skills/meta/repo-analyzer/tests/cases.md) 的“RA01 可访问组件：引用路径、机制、限制及未审范围”，没有输入内容。
  - [customer-research](../../skills/domain/customer-research/tests/cases.md) 和 [customer-qualification](../../skills/domain/customer-qualification/tests/cases.md) 的输入是“只有公司名，同名不同国家”这样的描述，没有具体资料。
  - 销售技能的测试案例整体写得具体，但有几条引用了没有提供的材料：[SCO-001](../../skills/domain/sales-coaching/tests/cases.md) 的 SCO01“完整合成聊天”、SCO03“逐字稿”、SCO13“三次失单”，[DC-001](../../skills/domain/deal-closing/tests/cases.md) 的 DC18“两客户订单条件混杂”，CQ05“有充分证据且提供权重”。
- **对照**：SA-001、HCQC-001、SAI-001 和 SR-001 的题目都是可以原样发送的完整输入。
- **影响**：这些测试案例目前不能直接执行，操作者每次临场补写输入，同一道题在不同轮次里实际内容会不同，结果不可比。与原审核 M05 是同一类问题，范围更大。KE-001 和 KA-001 的说明里已经写明首次运行前要由测试者冻结逐字任务，销售技能和元技能的测试案例没有这句要求。
- **建议**：正式运行前为每条案例写出逐字输入和所需的合成材料并冻结；在各测试文件里写明这是运行前提。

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

### S-L09 · 销售助手冻结指令的等待规则没有写履约例外

- **事实**：[mvp-instructions.md:12](../../applications/sales-assistant/mvp-instructions.md#L12) 写的是没到约定回复时点时建议等待，没有例外条款；[practice-instructions.md:14](../../applications/sales-assistant/practice-instructions.md#L14) 是同一句。候选编排规范 [orchestration-spec.md:23](../../applications/sales-assistant/orchestration-spec.md#L23) 则写明客户请求、真实重要更新和必要且获授权的服务不受等待限制。
- **影响**：与技能文本审查 H01 是同一类问题。客户主动提问的情况已被同一文件第 10 行“先回应客户直接问题”覆盖，所以实际缺口只剩必要履约这一种，影响小于 H01。
- **建议**：该文件在冻结清单内，按候选流程处理，与 H01 的候选一并修订。

### S-L10 · 实践版指令逐字复制了冻结指令的 17 行

- **事实**：[practice-instructions.md](../../applications/sales-assistant/practice-instructions.md) 第 7–23 行与 [mvp-instructions.md](../../applications/sales-assistant/mvp-instructions.md) 第 5–21 行逐字相同，已用 `diff` 确认。
- **影响**：任何一处修订都要改两遍，S-L09 就同时存在于两个文件。
- **建议**：实践版引用冻结指令的对应部分，或者用测试保证两处一致。

### S-L11 · 原生试点指令列出的宿主比代码少一个

- **事实**：[native-pilot-instructions.md:8](../../applications/knowledge-assistant/native-pilot-instructions.md#L8) 只允许 `codex-local`、`claude-code-local`、`workbuddy-local`、`chatgpt-work` 四个宿主标识；[host_capabilities.py:5](../../workflows/knowledge_value_chain/host_capabilities.py#L5) 的脚本宿主名单还包含 `codex-cloud`。
- **建议**：确认 `codex-cloud` 是否允许走脚本路径，并让指令与代码一致。

### S-L12 · 部分知识条目缺少规范要求的最小要素

- **事实**：[知识资产规范](../../docs/knowledge-standard.md)要求每个条目写明版本或状态、用途、适用与不适用情况、至少一个示例、来源和已知限制。逐份阅读确认的两例：[follow-up-dual-track.md](../../knowledge/sales/frameworks/follow-up-dual-track.md) 没有示例，没有单独写适用范围和已知限制；[objection-iceberg.md](../../knowledge/sales/frameworks/objection-iceberg.md) 没有状态说明和示例。第三轮把 `knowledge/` 下的文件基本读完后确认：方法论、世界观各模块和案例文件都写了状态、来源和适用边界，要素缺失主要集中在这两份框架文件；其余被关键词筛查标记的文件多为目录、阶段记录和审计记录，不属于知识条目。
- **影响**：不影响行为；影响的是使用者能否判断一条知识在什么情况下不该用。
- **建议**：由维护者按规范逐条补齐，或者明确哪些文件类型不受最小条目要求约束。关键词筛查不精确，名单需要人工确认。

### S-L13 · 销售模型索引的表格有三行不会渲染成表格

- **事实**：[frameworks/README.md](../../knowledge/sales/frameworks/README.md) 第 12、14、16 行是三条表格行，各自被空行隔开，前面没有表头，在 Markdown 中不构成表格，会显示为带竖线的普通文字。
- **建议**：把这三行并入上方的表格。

### S-L14 · 共享销售知识里写入了特定企业的事实

- **事实**：[phrase-examples-001.md:71](../../knowledge/sales/playbooks/phrase-examples-001.md#L71) 把“Fouwell 是贸易企业”作为示例事实；[proactive-inquiry-journey.md:2](../../knowledge/sales/methodology/proactive-inquiry-journey.md#L2) 记录的是 Fouwell 的现行业务做法。[知识资产规范](../../docs/knowledge-standard.md)规定共享知识放 `knowledge/<domain>`，企业政策放 `profiles`。
- **影响**：两份文件都标注了候选状态和来源，没有被当作通用规则使用；问题在于位置。与 S-L07 一样，是否把通用资产和企业专有内容分开，需要负责人决定。
- **建议**：示例里的企业事实改为占位写法，或把这两份文件归入企业配置目录并从共享知识中引用。

### S-L15 · 应用总览的图和表对同一应用的状态说法不一

- **事实**：[applications/README.md](../../applications/README.md) 第 24 行的架构图把内容助手标为 Planned，第 55 行的目录表把它标为 manual-pilot Draft；[知识助手 README](../../applications/knowledge-assistant/README.md) 第 22 行的图也写“K05 planned”。与原审核 L01 属于同一类。另外，同一文件第 21 行和第 52 行仍把“烛龙智能询价”列为规划中的应用，而旧的询价技能已被负责人明确作废，这一项是否保留需要确认。
- **建议**：图与表统一为当前状态；确认智能询价是否仍在规划内。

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
| 其余代码（第二轮补读） | 逐行阅读 `inputs/customer-due-diligence/semantic.py` 和 `adapter.py`、`outputs/customer-due-diligence/validate.py` 和 `render.py`、`workflows/knowledge_value_chain/` 下的 `pipeline.py`、`bridge.py`、`content_product.py`、`host_capabilities.py`、`provided_intake.py`、`wechat_reader.py`、`native_intake.py`，以及 `applications/knowledge-assistant/preview.py`、`scripts/audit_visual_assets.py`；`content_product_demo.py` 只读了开头和结尾 | S-M04；其余未发现问题 |
| 应用层指令（第二轮） | 逐行阅读六份执行指令（销售助手冻结版和实践版、知识助手手工版、跨宿主试点、原生试点、内容助手），以及销售助手编排规范、路由案例、知识助手流程规范 | S-L09、S-L10、S-L11 |
| 评测案例（第二轮） | 逐题阅读全部题目输入：11 套核心数据集 56 题、SA-001 14 题、HCQC-001 16 题、SAI-001 23 题、BP-001 8 题、business-001 10 题、SR-001 58 题；核对 SR-001 评分标准的字段结构 | S-M05、S-M06；缺素材的题目未发现原审核 M05 之外的新例 |
| 知识资产（第二、三轮） | 对 51 个文件做最小要素筛查；逐份阅读销售知识的理念、方法论、框架、案例、行动指南和话术候选文件，世界观全部模块，知识目录、来源登记和领域入口；核对知识目录中三项固定引用的 blob，全部匹配。K01 至 K03 的阶段记录和审计记录只读了开头部分 | S-L12、S-L13、S-L14 |
| 应用层设计文档（第三轮） | 逐份阅读应用总览、各应用 README、销售助手和知识助手的产品规格与流程规范、手工试验文档、实践版验收预登记、能力审计、集成计划、个性化规范；核对集成计划中 11 项技能的 blob，全部匹配。体验设计、用户旅程、响应与交互标准、Codex 交接文档四份篇幅较长，每段只读了前一部分 | S-L15；其余未发现问题 |
| 技能测试案例与参考资料（第四轮） | 逐份阅读 38 项技能的 `tests/cases.md`、sales-conversation 的关系型案例和 5 份 `references/`；用脚本逐题比对 11 项核心技能的测试案例与评测数据集；对照参考资料与技能正文 | S-M08、S-M09；销售技能的测试案例判据具体，参考资料与技能正文未发现矛盾 |
| 评测判据（第三轮） | 逐条阅读 SA-001、HCQC-001、SAI-001 的判据和 11 套核心数据集的全部 115 条判据 | S-M07；SA-001、HCQC-001、SAI-001 的判据未发现问题 |
| 注册表与版本 | 用脚本核对技能注册表、组合清单、应用注册表，以及文档和清单中对三项已升级技能的版本引用 | 除原审核 M04 外未发现过期引用；S-M03 |
| 保密 | 在全部已跟踪文件中检索邮箱、手机号、常见密钥格式 | 未发现 |

## 没有做的

四轮之后仍然没有完整读完的部分，如实列出：

- **四份较长的设计文档只读了每段的前一部分。** 体验设计、用户旅程、响应与交互标准、Codex 交接文档。它们是设计叙述，不被模型直接执行。
- **历史验证记录没有重读。** `applications/knowledge-assistant/validation/` 下的 RKP-005、RKP-006 记录和原生验证记录是历史证据；RKP-006 新增部分在此前复核 PR #31 时读过，其余没有重读。
- **知识库的阶段记录只读了开头。** K01 至 K03 的交付记录、审计记录和交接记录。
- **业务基准 business-001 和 BP-001 的判据没有逐条读。** 题目输入已读。
- **各技能目录下的 README 没有读。** 38 项技能的 SKILL.md 正文在上一轮技能审查复核时逐份读过，测试案例和参考资料在第四轮读完，README 没有读。
- 知识内容是否准确、来源是否真实没有核对，这需要原始资料。
- 没有运行模型行为测试、真实宿主或实际的 GitHub Actions。
- 行号对应基线 `f58a8c5`。实测只用临时目录和合成数据，产物已清理。
