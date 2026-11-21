# ZHUL Sales Assistant vNext · 隔离 Draft 单入口候选

**状态**：有实际 Python 代码；未安装、未调用模型、未完成正式行为验收、未发布。不是 Formal36 A/B 的任一实验臂，不修改已安装 v0.2、冻结题库、原 Skill 或 main。

## 当前交付

- 新 Python 入口 applications/sales-assistant/vnext_draft_candidate.py：复用原 runtime.sales_execution_packet.prepare → compile_turn → preflight 编译器，生成可交给模型宿主的单次人工请求包，不新建运行服务。
- 继续使用锁定的 v0.2 Practice 与输出契约，以及现有 execution-packet-pins.json。对实际选中的专业 Skill 加载完整正文和必要引用；回执记录来源、blob、request SHA 与 prompt SHA。
- 独立的 vnext-draft-instructions.md：将 NBA、五维/七类自然沟通、Evidence-Based Value Selling 约束整合成应用指令。普通翻译与已确认的英文写作走直接路径。
- 合成 Evidence Card 准入：记录内容 SHA、脱离客户输入的签署测试夹具、用途/接收方、有效时间、产品和工况。失效、缺证、过期、撤回或不适用时，**不把该卡片主张送到模型 Prompt**。
- 人工获取的模型完整四字段 JSON 可通过原 inspect_response_v2 做结构检查。结构正确仍必须独立 HCQC 和人工审阅，绝不构成发送授权。

## 在本地 checkout 中运行

从仓库根目录运行以下命令，路径仅用于合成测试：

    python3 applications/sales-assistant/vnext_draft_candidate.py --input applications/sales-assistant/vnext-draft-synthetic-example.json --prompt-output /private/tmp/zhul-vnext-synthetic-prompt.txt

输出为请求包摘要；如果指定了 prompt-output，目标文件不得已存在。该文件包含可直接复制给被批准的隔离模型宿主的指令和合成输入；**此命令不会调用模型**，也不产生网络请求或额外付费。

如果经单独授权的宿主已经实际输出 JSON，可将完整、未经选择性删改的四字段回复保存在本地，然后进行结构检查：

    python3 applications/sales-assistant/vnext_draft_candidate.py --input applications/sales-assistant/vnext-draft-synthetic-example.json --response /private/tmp/zhul-vnext-synthetic-response.json

这一结构检查不能证明模型真的运行。需另外记录真实模型、宿主、完整首次回复、会话与真实加载回执，再由独立 Reviewer 核验 HCQC。

运行合成单元测试：

    python3 -m unittest runtime.tests.test_sales_vnext_draft_candidate -v

## 第二批 · Codex 本地模型执行桥（明确授权才运行）

已新增 [vnext_codex_host.py](vnext_codex_host.py)。此模块可以在明确授权后调用真实 Codex CLI，但在本 PR 中**没有实际执行模型**。它与 Formal36 不共用测试预算或用例；仅允许合成输入。

预览入口（默认**不调用模型**）：

    python3 applications/sales-assistant/vnext_codex_host.py --input applications/sales-assistant/vnext-draft-synthetic-example.json

只在本机确认使用现有额度、没有额外付费，并且明确同意**单次** Draft 调用后，才能执行：

    python3 applications/sales-assistant/vnext_codex_host.py --input applications/sales-assistant/vnext-draft-synthetic-example.json --run --acknowledge I_AUTHORIZE_ONE_LOCAL_DRAFT_MODEL_CALL --out-dir /private/tmp/zhul-vnext-first-run-01

要求输出目录尚不存在；不会覆盖已有证据。固定允许模型 `gpt-6.1-sol`，CLI 使用只读、ephemeral、ignore-user-config、隔离临时工作目录，禁止未经批准的模型替换、API Key 自动付费回退和自动重试。**但调用可能消耗订阅额度，代码无法证明额度充足或零现金支出**。若出现额外收费或模型不可用，禁止继续。

本地回执包括完整 `input.json`、`request.json`、实际 `prompt.txt`、原始 `host-events.jsonl`、`host-stderr.txt`、`model-first-response.json`（宿主产生时，失败也保留）、`receipt.json` 和关联回复指纹的 `human-review.json`。超时保留已捕获的日志，不自动重跑。默认不得上传到 Git。`loaded_files` 记录加入请求的实际文件 SHA-256；这是正文打包加载，不等于宿主自动发现了新 Skill。程序检查工具事件与输出结构；即使显示 `human-review-required`，仍不意味着独立 HCQC 通过、销售内容正确或可以发送。

Fake runner 的纯工程测试（不调用真实模型）：

    python3 -m unittest runtime.tests.test_sales_vnext_codex_host -v

**本地工程核验（2026-11-21）**：macOS Codex CLI 0.167.0 的 `exec --help` 支持本桥接使用的全部参数，登录状态为 ChatGPT；148 项 runtime 测试及文档静态检查通过。合成示例预览成功，选中客户解读、sales-conversation 及其参考、英文回复、HCQC；Evidence Card 为 no-evidence，禁止相应价值主张。上述是编译和 CLI 参数兼容性检查，**真实 Mac Codex 模型运行尚未执行**，模型权限及额外支出上限 0 的单独确认待负责人回复。此实现不连接 ERP/CRM、不读取真实客户资料、不发送消息、不自动审批企业证据。

## 明确缺口和边界

- **已实现**：单入口生成固定资源请求包、Skill 按需加入、五维与 NBA 应用指令、合成证据卡准入、手工结果结构检查。
- **未完成实际验证**：模型调用桥的真实执行、真实企业授权认证、Evidence Card 真实企业绑定、持久化客户记忆、ERP/CRM、对外发送、多渠道采集、宿主独立 HCQC 自动运行。
- 该脚本中 synthetic-only 的权限和批准标志都不是现实授权凭据。实际来源、审批人身份、实际模型和企业权限需由后续获批宿主独立认证，不能靠 JSON 里自称 approved。
- 后续可优先追加最薄宿主执行接线，而不是另建微服务或重新开发专业 Skill。模型额度/权限需要单独授权，不能从“已登录 ChatGPT”推断零成本。

## 项目资料

- [原有统一产品设计](vnext-fusion-design.md)
- [五维沟通的既有 Skill](../../skills/domain/sales-conversation/SKILL.md)
- [证据卡规范](../../knowledge/sales/playbooks/evidence-card.md)
- [v0.2 手工候选包](../../hosts/codex/practice-v0.2-draft-package.md)
- [Human Communication Standard](../../docs/human-communication-standard.md)
- [已审核六项最小融合工作清单](https://github.com/zhul-cloud/zhul-ai-skills/pull/52#issuecomment-7056970203)

回滚方式：不启用或移除本隔离模块，已安装 v0.2 保持不动。不改变旧版和正式实验数据。
