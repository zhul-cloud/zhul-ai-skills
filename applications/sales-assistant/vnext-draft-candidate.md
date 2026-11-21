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

## 明确缺口和边界

- **已实现**：单入口生成固定资源请求包、Skill 按需加入、五维与 NBA 应用指令、合成证据卡准入、手工结果结构检查。
- **未实现**：实际模型自动调用、真实企业授权认证、Evidence Card 真实企业绑定、持久化客户记忆、ERP/CRM、对外发送、多渠道采集、宿主独立 HCQC 自动运行。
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
