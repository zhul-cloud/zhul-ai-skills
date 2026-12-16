# Sales Assistant v0.1.0-beta.1 · 交付与发行门禁

[Beta.1 已于 2026-11-23 预发布](https://github.com/zhul-cloud/zhul-ai-skills/releases/tag/v0.1.0-beta.1)，仍限内部合成试用。唯一安装/调用名称 `zhul-sales-assistant`。本轮没有模型调用；沿用首答历史证据，不将新包装宣称为已通过行为验收。安装器/更新器不是销售运行权限。

## 2026-12-16 公开仓库兼容修复（尚未随包分发）

修复版通过 GitHub API 读取固定仓库、预发布 455039479 和负责人审批评论 7092794202。实际下载并校验下表 Manifest、Skill ZIP 和包内文件。临时用户目录从合成受管旧入口安装 Beta.1，回滚后解除固定，手动调用更新检查，从远端重新升级至 Beta.1，再回滚。两次均核对原备份与旧入口、暂停和固定状态。保留历史参考，目录不会逐字节还原。

测试显式传入 Codex 版本 0.167.0，未注册定时任务。未测试跨 Beta 版本更新或用户实际环境。原 bootstrap 仍要求私有仓库，见[已有安装处理](../../hosts/codex/sales-beta.md)。此次 distribution 45 项中 39 通过、6 项平台跳过，hosts 37 项通过。

## 初版实测与未验

- 新增 updater 测试覆盖：受管旧版迁移、非受管/被改版本明确同意、原收据备份、无关 Skill 保留、坏包/越界/脚本拒绝、同版本变更拒绝、权限范围与最低宿主版本、切换权限失败恢复、崩溃间隙恢复、锁、暂停/固定、回滚、审批作者和摘要绑定、bootstrap 独立运行、macOS/Windows 定时任务参数。新增24项通过；hosts/tests 37项通过，distribution/tests 44项中38通过、6项既有平台跳过。
- macOS 0.167.0 环境实际临时 LaunchAgent 已注册并启动本地进程，返回 paused-or-pinned，随后 bootout 成功；使用临时合成目录，没有联网或模型调用，没有修改当前全局 Skill。不是实际下载/升级验证。
- 从实际包建立独立合成项目，启动全新 Codex app-server，只调用 initialize 和 skills/list，实际返回唯一名称的准确 Beta 路径、enabled=true、scope=repo，SKILL.md SHA 与包一致。[宿主回执](beta-release-candidate/codex-discovery.json)。未创建模型回合、不改全局 Skill；该证据不等于用户级运行会话已完成升级或模型已读参考。
- 首次构建时私有仓库属性已通过 GitHub API 实读确认。完整原始工程日志与计划任务测试回执留在本地授权目录。
- 全仓 runner 的 evals 39项、runtime 148项、scripts 22项均通过，随后在 PDF 输出套件因当前 Python 缺 jsonschema 停止；没有跳过后声称全仓通过。本轮不扩大到无关依赖环境重建。
- Windows 原生计划任务、用户级新 Codex 对话及实际模型参考读取、实际获批私有 Release 自动升级、网络中断实测、断电持久性、运行中会话完全不受影响、新包装的行为与独立 HCQC：**not-assessed**。下载/故障注入单元测试属于模拟验证。
- 本次包装增加版本参考路径及加载映射，模型输入与此前 Python 宿主首答不同；不得复用那一次首答来宣称新 Skill 行为验证通过。不执行未经授权的模型复测或 Formal36。

图源/SVG/根导航已同步，SVG XML 已解析；macOS Quick Look 已实际渲染并由开发者目视检查；GitHub 页面渲染及独立视觉复核未验，不以静态检查代替。

## 原始 Beta.1 发行说明（当时仓库为私有）

- 三能力入口及简单翻译/写作快路径复用现有指令和专业资源，当前只允许合成 Sandbox；不许可真实客户资料、ERP/CRM、自动发送、付款或生产业务。
- 首次明确启用用户级 Beta 更新；今后无需重复 Git 命令。仅应用负责人评论绑定的私有 Pre-release，验证后归档并发布，新会话生效。暂停、固定、回滚保留用户控制。
- 更新器本身仅首次安装审阅过的本地代码；后续包只含 SKILL.md/版本化 Markdown 参考。最低 Codex 0.167.0；Python 3.9+；macOS 与 Windows 调度代码已实现，跨平台验收范围见上。
- 历史原件与安装备份保留。不替负责人签署、不升级 Verified、不合并 main、不发布公共市场。

## 固定版本与产物

最终源码固定为 `70cc1a6f633e77222b4f09a175b58aa8d54e0e7c`。初候选 `485ee5c` 实测发现 GitHub API 尾斜线导致404，已修复并废止旧包分发；旧产物留本地作为历史。修复后的实际 GitHub 客户端已成功读取私有属性与发行列表（当时0个 Release）。两次从干净源码构建的全部产物字节完全一致；[Manifest](beta-release-candidate/manifest.json)、[SHA256SUMS](beta-release-candidate/SHA256SUMS)、[验证回执](beta-release-candidate/verification.json) 已入 Git。当前文件不是发行批准。

| 产物 | SHA-256 |
|---|---|
| manifest.json | `1cb810be15271074b4e172dba02e6cdf56689801049d5a6920d3faec3a858404` |
| zhul-sales-assistant-v0.1.0-beta.1.zip | `d9f9eadcce44a5948043efa7d4a1194bdb41a85b2b97193384af2de3769e28ea` |
| zhul-sales-assistant-bootstrap-v1.zip | `609897d00dd216bac70dca1f6c5a340203a96f710a214178000d9c69f21aa4c6` |

上述产物已上传 Beta.1 预发布页；任何人可在该 Commit 上按构建命令复现。包中 SKILL.md 及 11 份固定参考逐一核验；bootstrap 6 个代码文件逐一核验。独立解压 bootstrap 后用实际包在临时合成用户目录通过 CLI 完成受管旧版迁移、自动更新任务注册、暂停、旧版回滚；原收据精确备份、无关 Skill 不变，测试任务已 bootout。真实全局旧 Skill 校验仍与原冻结入口一致，未被安装替换。

下载/更新故障、审批准入主要是离线模拟证据；初版构建时未运行真实远程获批升级。后续发行仍须单独批准包和人员范围。

[安装与控制命令](../../hosts/codex/sales-beta.md) · [分发注册记录](../../registry/sales-assistant-beta.json) · [信任边界 ADR](../../docs/adr/0026-sales-beta-local-updater.md)。最终需要负责人批准固定源码、Manifest/包摘要和分发人员范围；Windows/宿主/行为门禁须明确接受限制或补齐后再发布。
