# ZHUL Sales Assistant · 四平台快速开始
v0.1.0 Draft · frozen manual MVP · [首页命令](../README.md#quickstart)。
仅获得显式许可的试用；不改变现有冻结文件，不发布，不读取真实客户或自动发送。此增量仅解决本地分发入口缺口，无新运行时。安装在独立现有项目，而不是 ZHUL 研发目录，避免 AGENTS.md 等项目指令污染试验。
## 安装与校验
Codex 和 Claude Code 使用 hosts/sales_quickstart.py install/verify（分别 --host codex / --host claude-code，--project 为现有项目路径）。安装同时要求 --confirm --allow-draft。复用 manager.checked_path 对项目及目标路径的检查、native_sales.payload 的六项冻结 blob 核对；写入仅四个固定指令文件，目标已存在即停止，不覆盖或自动删除。仅可信单操作者，不承诺恶意并发安全。路径异常/部分写入保留现场，人工检查后处理。此独立入口不属于 Distribution Manager 已管理资产，不支持自动升级/回滚；卸载时关闭宿主会话，仅删除经核实的项目内 zhul-sales-assistant 目录，不删除其他技能。参考 GitHub 官方 OpenAI CLI [安装路径](https://developers.openai.com/api/reference/cli)（.agents/skills 与 .claude/skills）；本项目不需要 gh skill 或额外 CLI。
ChatGPT 和 WorkBuddy 共用现有 native_sales.py pack/verify：单技能根、SKILL.md 和三个 references；无脚本或账号配置。ChatGPT 资格及扫描见 [官方说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)；WorkBuddy [上传技能说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) 和 [技能结构](https://open.workbuddy.cn/docs/skill)。实际导入、账户支持、引用访问未验证，遇到阻断停止，不绕过。ChatGPT 不提供 Skills 时可在私有 Project 指令中粘贴冻结 MVP 指令，上传两项实际 SKILL.md 文本（使用不同文件名）或在会话提供三份实际文本并明确 Draft 同意，不能声称安装成功。参见 [手工试验](../applications/sales-assistant/manual-pilot.md)。
## 首次体验与证据
先检查文件校验输出 files-verified，再在新宿主会话中明确选择入口、确认 Draft 并使用首页虚构场景。记录实际宿主版本/可见入口、是否读取三份文件、首答、不授权外部动作的证据。不将模型自报加载当作证据。另试没有 Draft 同意及无关请求；缺资源应停止。正式验收另按 SA/SAI/HCQC 协议，不将体验计入正式分母。现有冻结 v0.1.0 和候选 v0.2 的门禁不变。
