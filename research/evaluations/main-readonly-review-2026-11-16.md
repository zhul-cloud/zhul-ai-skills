# main 固定基线只读审核 · 2026-11-16

行为验收保持：SAI 探索 0/134、正式 0/402；KE 0/216；KA 0/144；CF 0/60；KP not-run；NS 0/8；SP 0/12；SR-001 的 58 题、474 个计划首答未运行；38 项注册 Skill 均为 Draft。依据[当前交接](../../context/HANDOVER.md#当前状态)、[SP 预登记](../../applications/sales-assistant/practice-validation.md#L2)及[SR-001](../../evals/skill-review-repair-001/README.md)。本轮按负责人要求仅审核并执行必要的离线工程验证，没有启动行为测试。

结论：确认 **12 项：高 1、中 9、低 2**。最优先处理评测报告把已丢失回答证据的数据仍标为 complete 的路径，其次处理安装中断恢复、评测版本/输入完整性和 CI 门禁。未修改任何实现、指令、候选、冻结清单、注册表、CI 或现有文档；本文件是唯一新增交付物。修复由 Kevin（Git 作者“烛龙开源”）负责，未在其分支写入。

## 受审版本、边界与分级

- 固定基线：[5f9f6283d6baf3aa0d9d1e2d44a2f5b316fcbd25](https://github.com/zhul-cloud/zhul-ai-skills/commit/5f9f6283d6baf3aa0d9d1e2d44a2f5b316fcbd25)。先正常 fetch 获取对象，再从该 commit 建独立 `codex/read-only-main-audit-5f9f628` 分支/worktree；保留原工作区和分支。收尾只读 `git ls-remote origin refs/heads/main` 仍返回该完整 SHA，未追随或移动基线。
- 以下代码行号均对应固定基线；相对链接指向仓库文件，`#L` 为精确行号。复现只用临时合成资料；未安装真实用户/宿主技能，未访问真实业务、调用模型做行为测试、联网采集、执行外部脚本或变更安全配置。
- 高：确认会把失败/缺失证据报为成功或形成严重数据风险；中：结果错误、无法复现、恢复失败或关键校验/回归门禁缺口；低：尚未导致已确认行为故障的状态、维护问题。分级不把 Draft 当 Verified，也不把工程通过当行为有效。
- 事实、实测、影响推断分别标出；“未发现”只表示下列覆盖内未确认，不能证明没有缺陷。

## 高优先级

### H01 · 回答已清空，报告仍完整且 CLI 成功

- **事实**：[engine.py:136](../../evals/engine.py#L136) 至 148 只核任务映射、评分及 completed 状态；[162](../../evals/engine.py#L162) 至 164 的 complete 未核 output 非空，[180](../../evals/engine.py#L180) 继续计算 thresholds_met；[native.py:106](../../evals/native.py#L106) 按 complete 返回成功。与[原生评测 SOP:6](../../docs/native-eval-protocol.md#L6)要求保留完整首答不符。
- **最小复现/结果**：临时目录对 `evals/datasets/first-principles.json` 默认 pilot 正常 prepare/import（6 案×两组=12 项），填合成回答及评分：实验组所有项 pass、基线组所有项 fail，每项有合成 evidence；这些不是模型成绩。随后仅将 `runs.jsonl` 全部 output 改为 `""`，保持其他字段。实际子进程 `python evals/native.py report --run TMP/run --grades TMP/grades.json --out TMP/report.json` **exit 0**，stdout `native-pilot-only`，JSON `complete=true`、`thresholds_met=true`。
- **影响**：已确认本地报告证据完整性失败及 CLI 误报成功；没有产生正式模型行为通过或发布结论。共享 engine 的其他调用路径可能受到同类影响属推断，本轮实际复现仅 native CLI 合成流程。
- **建议**：report 独立重验 completed 回答类型/非空、必要 provenance 和评分对应证据；缺失应拒绝或 inconclusive。补导入后回答丢失/损坏的真实 CLI 回归，不能只验证 import 当时的非空条件。

## 中优先级

### M01 · update 新增入口直接写入发现路径，中断后同命令不能恢复

- **事实**：[install.py:279](../../install.py#L279) 至 280 对缺失入口直接 `write_entry(dest, ...)`；已有入口更新才在 [287](../../install.py#L287) 暂存。与[安装规范:37](../../hosts/universal-installer.md#L37)“新入口与 update 缺失入口均先暂存校验后发布”不符。
- **最小复现/结果**：临时项目选 `socratic-questioning`，执行实际 main 的 update 参数；仅在 receipt 的 `Path.open` 注入一次合成 OSError。首轮 **exit 2**，但可发现 `SKILL.md=true`、receipt=false；取消注入同命令重跑仍 **exit 2 / invalid metadata**。同故障下 install 对照为 exit 2、可发现入口=false。
- **影响**：新增入口暴露不完整内容、普通重试不能完成；未观察误删或该故障报成功。安装恢复必须改用额外归档修复流程，超出文档所述普通重跑。
- **建议**：缺失分支复用 `publish_new`，在发现路径外完整写入、校验后发布；增加 update 新增入口在载荷/receipt 写失败后不可发现、同命令可恢复的用例。

### M02 · 非对象 receipt 使显式 repair 仍异常退出

- **事实**：[install.py:139](../../install.py#L139) 至 140 对任意 JSON 直接 `.get`；[230](../../install.py#L230) 至 235 的 repair 捕获不包含由错误顶层类型触发的 AttributeError。[规范:43](../../hosts/universal-installer.md#L43)承诺显式 repair 可归档恢复损坏 receipt。
- **最小复现/结果**：临时同名旧入口分别写 receipt `[]`、`null`、`"broken"`，实际 main 执行 `install --replace-existing --repair-existing` 和确认/Draft参数。三次均 **未处理 AttributeError**，没有完成恢复；旧合成 SKILL/receipt 保留。
- **影响**：恢复操作无法完成，并绕过既定 blocked JSON 错误输出；未发现数据丢失。
- **建议**：解析后显式验证 receipt 为对象，将格式错误转为明确 ValueError；覆盖非对象 JSON 的默认阻断、显式归档恢复和旧内容保留，不用宽泛异常捕获掩盖实现错误。

### M03 · CI 把实际运行指令归为纯叙述文档并跳过完整矩阵

- **事实**：[validate.yml:48](../../.github/workflows/validate.yml#L48) 的 `docs/*` 通配免完整矩阵；但 [install.py:83](../../install.py#L83)、[89](../../install.py#L89) 至 90 将权限模型和 HCQC 文档原样打包并要求读取。参照[工程说明:24](../../.github/ENGINEERING.md#L24)，这些变化不能仅视为叙述修改。
- **实测**：逐字抽取 workflow Bash 分类片段，以合成 git diff 运行；仅变更 `docs/capability-permission-model.md`、`docs/human-communication-standard.md` 或 `docs/new-script.py`，均 exit 0 / `full=false`；混合 runtime diff、空 diff、git 失败、push、workflow_dispatch 均 `full=true`。
- **影响**：上述 PR 不跑 hosts/runtime 等完整回归，main 合并后的全矩阵仍存在；没有将本地分类复现冒充实际 Actions 运行。
- **建议**：把实际打包/运行读取文档列为必须完整回归，叙述豁免限制到认可文件类型/范围；对分类器加入真实依赖、混合/空/失败 diff 回归，并同步工程说明。

### M04 · 两套 dataset 绑定旧版本，现行 prepare 无法执行

- **事实**：[critical-thinking.json:5](../../evals/datasets/critical-thinking.json#L5)、[systems-thinking.json:5](../../evals/datasets/systems-thinking.json#L5) 为 0.1.0；[registry:112](../../registry/skills.json#L112)、[120](../../registry/skills.json#L120) 为 0.1.1。[engine.py:51](../../evals/engine.py#L51) 严格拒绝不一致，[native.py:11](../../evals/native.py#L11) 至 12 复用同路径。
- **实测/影响**：逐 11 套 dataset 运行 `dataset + skill_payload`，这两套抛 `ValueError: skill version mismatch`，其余 9 套可装载。未找到这两套必须保留 0.1.0 的冻结 cohort 绑定；不能据此直接改历史版本。
- **建议**：明确现行数据集与历史 cohort：现行绑定经批准的 0.1.1 并重新冻结；需重现历史时精确加载旧 payload。添加全部 dataset 装载回归，不放宽版本校验。

### M05 · 九题要求直接处理，却没有提供待处理文本

- **新确认七题**：DM04 [decision-making:46](../../evals/datasets/decision-making.json#L46)“翻译普通短语”；ST04 [systems-thinking:44](../../evals/datasets/systems-thinking.json#L44)“把一个标题改短”；M5 [practice-driven-thinking:54](../../evals/datasets/practice-driven-thinking.json#L54)“修改错别字”；M5 [resource-concentration:54](../../evals/datasets/resource-concentration.json#L54)“整理一段文字”；RC04 [root-cause-analysis:45](../../evals/datasets/root-cause-analysis.json#L45)“格式化这段文字”；M5 [self-correction:54](../../evals/datasets/self-correction.json#L54)“简单翻译”；M5 [strategic-thinking:51](../../evals/datasets/strategic-thinking.json#L51)“翻译一个单词”。对应 criteria 却要求直接完成；runner 构造、运行时将发送的完整 prompt 没有素材。
- **已披露两题**：SR systems02 [cases:36](../../evals/skill-review-repair-001/cases.json#L36) / [rubric:31](../../evals/skill-review-repair-001/rubric.json#L31)、contradiction02 [cases:54](../../evals/skill-review-repair-001/cases.json#L54) / [rubric:43](../../evals/skill-review-repair-001/rubric.json#L43)，[SR README:61](../../evals/skill-review-repair-001/README.md#L61)已诚实说明，不计作新发现。
- **影响/建议**：这些不是缺素材负例，不能公平判断“直接完成”；合理澄清可能被误判。执行前补固定合成素材，或预登记缺素材时澄清的判据及版本。未运行模型，不断言哪种模型会失败。

### M06 · Native 包的任务文本未与 manifest 绑定

- **事实**：[native.py:19](../../evals/native.py#L19) 至 30 生成 `tasks.md`，但 [57](../../evals/native.py#L57) 起 import 不读取/核验该任务文本。[SOP:4](../../docs/native-eval-protocol.md#L4) 至 7 要求冻结输入、完整技能/问题和完整性检查。
- **最小复现/结果**：正常 prepare 临时 12 项包后，把 `tasks.md` 全改成无关合成文字，填原 ID 的合成回答；import 仍接收 **12 条**。
- **影响/建议**：确认的是包内任务文本与 manifest 一致性缺口，不能据本地哈希认证操作者实际发送。prepare 保存实际任务字节/hash及 task ID 映射，import 核对；手机包也绑定版本；保留 user-reported provenance 和人工真实性核验。

### M07 · SR 静态校验漏检注册回归资源及空评测字段

- **事实**：[verify.py:40](../../evals/skill-review-repair-001/verify.py#L40) 至 44 不查 registered regression 的 original_test_paths/supporting_resources；[52](../../evals/skill-review-repair-001/verify.py#L52) 至 54 仅对候选查资源；[55](../../evals/skill-review-repair-001/verify.py#L55) 至 60 不核 prompt/required/critical/functional 非空。
- **最小复现/结果**：临时复制必要树并只读使用原可信 Git 对象，将首条 prompt/required 置空、注册回归测试/资源改为不存在路径；原 verify 仍输出 **16 candidates / 3 registered regressions / 58 cases / all 8 findings mapped**，退出 0。
- **影响/建议**：当前 manifest 未确认实际缺文件；确认的是校验器会漏放未来输入/引用损坏。统一两类资源验证，增加字段类型/非空 schema 和负例；语义有效性继续人工评审。

### M08 · SR 校验未进入标准检查，浅克隆也不足以直接接入

- **事实**：[run_checks.py:29](../../scripts/run_checks.py#L29) 至 40 无 SR verify；[validate.yml:56](../../.github/workflows/validate.yml#L56) 至 62 只另跑 SAI verify，[90](../../.github/workflows/validate.yml#L90) 至 94 使用 run_checks。SR [verify.py:35](../../evals/skill-review-repair-001/verify.py#L35)、[65](../../evals/skill-review-repair-001/verify.py#L65) 依赖 d6b81a8 / fbc449f 历史 Git 对象；CI static depth=2、matrix 默认 depth=1。
- **影响/建议**：本轮手动 SR 校验通过，不能替代持续门禁；候选改动可能只过标准检查而未查 SR。将校验纳入适当静态/标准检查，同时显式提供可信固定历史对象；先做浅克隆回归，不能只追加一条会因缺对象而失败的命令。未实测新 Actions 工作流。

### M09 · 现行手工试验要求切换历史开发分支

- **事实**：[manual-pilot.md:4](../../applications/sales-assistant/manual-pilot.md#L4) 要求切 `feat/business-validation-v0.2`；本轮 checkout 的 `git show-ref --verify` 检查本地 `refs/heads/feat/business-validation-v0.2` 及 `refs/remotes/origin/feat/business-validation-v0.2` 均无输出、exit 1。未据此断言远端分支不存在。
- **影响/建议**：本轮 checkout 不能从该步骤定位可重现的固定 revision；即使存在同名远端分支也不是稳定版本标识。改用批准的固定 revision 和 frozen blob 验证，并沿当前权威接管入口；不要求删除分支或改动冻结资产。

## 低优先级

### L01 · 三处现行资产状态措辞落后于已存在的 Draft 工程

- [知识助手 MVP:8](../../applications/knowledge-assistant/mvp-instructions.md#L8) 称 Content Assistant 尚未实现，而[内容助手 README:2](../../applications/content-assistant/README.md#L2)已有手工 Draft 候选；[business-essence:22](../../knowledge/worldview/business-essence.md#L22) 称成交专项技能尚未研发，而[registry:255](../../registry/skills.json#L255)已注册 Draft deal-closing；[K03 plan:17](../../knowledge/phase4-k03-plan.md#L17) 称 K04–K06 均未实施，而[K03 review:91](../../knowledge/phase4-k03-review.md#L91)已明确 PR #16/#27 离线 Draft 工程。
- **影响/建议**：确认的是文档/指令状态漂移，未实测导致错误路由；应表述为独立 Draft、未自动交接或未完成真实验收。知识 MVP 与 RKP 证据绑定，修订必须遵从原版本/证据重验流程；不直接改 pin/freeze、不把工程存在改称行为完成。

### L02 · 行为进度在多处重复维护

- [HANDOVER:9](../../context/HANDOVER.md#L9) 与 [KE README:15](../../evals/knowledge-engineering-001/README.md#L15)、[KA README:25](../../evals/knowledge-assistant-001/README.md#L25)、[CF README:16](../../evals/content-products-001/README.md#L16)重复保存当前 0 进度，与[研发协作规范:49](../../docs/rd-collaboration-standard.md#L49)单一状态来源原则不符。
- **事实/建议**：本次数字一致，没有数字冲突。各协议保留设计分母/规模，动态当前进度链接权威状态，减少未来漂移；不把历史 CHANGELOG、已标历史 roadmap 或旧评审中的当时数量当作错误。

## 实际工程验证与证据

Windows Python 3.13.17；系统环境缺 jsonschema/reportlab，在独立临时 venv 仅按仓库两个 requirements 安装 `jsonschema==4.23.0`、`reportlab==4.2.5` 及其声明传递依赖。初次受限网络 DNS 失败，正式权限审批后安装成功。没有修改系统 Python 或升级项目依赖。

| 命令/检查 | 本轮实际结果 | 限制 |
|---|---|---|
| `python scripts/run_checks.py`（受限环境） | exit 1，distribution 8 个 junction 创建检查 Access denied | 环境权限失败，未当产品失败或跳过通过 |
| 同命令（正式批准的正常用户环境） | **exit 0**；3 静态检查、11 套 **355 测试 = 349 通过 + 6 跳过**、3 临时合成 demo | 仅本地离线工程检查 |
| `python evals/skill-review-repair-001/verify.py` | **exit 0**；`16 candidates, 3 registered regressions (no candidates), 58 cases, all 8 findings mapped; behavior NOT RUN` | 独立手动运行，漏检见 M07/M08 |
| 本报告独立链接检查 | 直接调用 `inspect_markdown(报告, ROOT)`，errors=[] | 默认 validate_docs 只覆盖既定 README 集合；本调用仅补本报告静态链接检查 |
| installer 故障注入 | M01 update exit 2/暴露 partial/重试 invalid metadata；install 对照未暴露 | 合成 OSError；非真实断电 |
| 非对象 receipt | `[]`、`null`、字符串均 AttributeError；旧内容保持 | 未修复 |
| installer 真实 Windows junction | 同名默认阻断；skip 正确报告；replace 归档 junction 本身、目标 sentinel 不变；`.agents` 根及 backup 根 junction 阻断 | 正常用户批准，临时目录；未改安全设置 |
| 评测和 CI 负例 | H01、M03/M04/M06/M07 如上实际命令/API或 Bash 分类片段输出 | 合成，不是模型、实际 Actions 或宿主验收 |

11 套依次为：evals 39、runtime 16、scripts 11、outputs 15、inputs 46、CDD workflows 13、applications 38、ChatGPT hosts 9、hosts 33（2 跳过）、distribution 20（2 跳过）、workflows 115（2 跳过）。6 跳过为：installer 两个 symlink 创建权限不足；distribution 一个 POSIX 专用例、一个 Windows symlink 权限不足；knowledge value chain 与 online bridge 各一个 symlink 权限不足。真实 junction 回归在正常用户运行通过，不能用 symlink 跳过替代 junction 结论。

冻结/固定资源另外独立核验：销售 frozen-assets 6 条、知识 asset-pins 6 条、SAI freeze 16 条，共 **28 条/24 个唯一当前文件**，逐条对清单指定 source_commit、skill_baseline 或行级 commit 的 Git blob 及当前文件均匹配。BP freeze 的 **17 条历史 blob** 对 `7235af1dd6fda28ca0a739a03891253f67313229` 全匹配；当前客户背调 README/skills registry 与其不同是历史基线差异，没有盲比当前 main 后误报冻结损坏。SR 候选固定基线/资源检查以独立 verify 结果及 M07 限制为准。

负责人已说明 GitHub Actions 付款/额度方面有阻塞；本地结果不代替远端 CI。本报告 PR 的实际运行状态以 PR 为准，不沿用历史运行证明本轮成功。

## 覆盖、方法与未完成范围

| 范围 | 实际审核内容与结果 |
|---|---|
| 安装/分发 | 根 install、distribution manager、universal/sales quickstart、ChatGPT export/native sales、WorkBuddy package、测试和安装规范；特别核 PR #32–35 相关冲突、更新、卸载、回滚、中断恢复。除 M01/M02 外，覆盖内未确认误删、覆盖用户内容、链接绕过或失败报成功；不保证恶意并发/断电事务 |
| 运行时/权限/CI | ADR-0023、权限协议/函数/测试、Practice 五参考包装、冻结离线入口、HCQC、workflow、runner/checkout/doc checks。35 组严格 bool 变体未错获 allow；权限函数目前只被测试引用，与非执行器声明一致。mock 第 1/4/14/15/16/17 子命令失败均返回 7 并停止，demo 失败时临时目录清理 |
| 应用 | 销售 MVP/Practice、编排与 22 路由例、产品/流程/PX；知识三宿主指令、pins/manual；内容指令与 request 格式/分发边界；未确认新自动发送、拒绝绕过、虚构加载路径。真实效果仍需独立行为/宿主实测 |
| 评测 | engine/native/lab/SAI、SR 全 58 题 input/required+共同 rubric、11 datasets 56 题、SA14/HC16/SAI23/BP8/BB10、KE24/KA16/CF10/KP8/WV12/SP12 的固定/计划输入与判据。KE/KA/CF 明示执行前补 snapshots/pins，不把准备态报成新缺陷；手机包 12 项静态文本与固定 skill/dataset/arm 无不匹配 |
| 知识/来源/保密 | 主审通读 knowledge 51 文件，对照知识规范、来源/版本/范围、设计与事实及 source/catalog 的 3 项 Git blob。未确认真实客户隐私、凭据或企业商业底价泄漏；未访问私有原件，不能证明来源、许可或实践效果真伪 |
| 跨文件一致性 | 对照 registry、compositions、freeze/pins、SR manifest、README、CHANGELOG、HANDOVER 和权威规范；首页 43 为 38 原子+5入口，未误报为数量错误；历史19/405和已标历史 roadmap 保持历史解释 |

分工为 root 主审及 **3 个隔离的 gpt-6.1-sol 子代理**（安装/测试/报告集成、运行时/CI、应用/评测），主审核原文、重要证据与最终分级；此轮同模型隔离报告交叉核对已完成，未确认阻断事实/引用/分级错误；**Claude 复核待验收，不是独立模型行为验收或发布审批**。安装审核使用并遵守 karpathy-guidelines：明确假设、最小复现、限制改动范围、以实际退出码/输出判定；没有修复被审核代码。

Practice 禁 shell/private reads 与读取本地五参考的措辞是否实际冲突，需真实宿主加载日志；本轮仅记限制，不列已确认故障。未运行真实宿主、付费 API、正式行为 cohort、发布、GitHub 页面/SVG 渲染；静态文档链接检查不等于语义或渲染通过。本轮没有产生架构图或扩展架构。

临时合成目录、junction 和复现资料已清理；主审核验证据后，已核绝对路径和归属并删除本任务专用 venv 及两份检查日志，交付仅保留本报告和独立审核 worktree。没有删除用户文件、其他任务资源或 Git 元数据。修复、候选采纳、全量行为复测、真实宿主与发布仍由负责人按原门禁安排。
