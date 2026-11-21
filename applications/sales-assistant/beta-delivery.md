# Sales Assistant v0.1.0-beta.1 · 交付与发行门禁

候选、未发布。唯一安装/调用名称 `zhul-sales-assistant`。本轮没有模型调用；沿用首答历史证据，不将新包装宣称为已通过行为验收。安装器/更新器不是销售运行权限。

## 实测与未验

- 新增 updater 测试覆盖：受管旧版迁移、非受管/被改版本明确同意、原收据备份、无关 Skill 保留、坏包/越界/脚本拒绝、同版本变更拒绝、权限范围与最低宿主版本、切换权限失败恢复、崩溃间隙恢复、锁、暂停/固定、回滚、审批作者和摘要绑定、bootstrap 独立运行、macOS/Windows 定时任务参数。新增24项通过；hosts/tests 37项通过，distribution/tests 44项中38通过、6项既有平台跳过。
- macOS 0.167.0 环境实际临时 LaunchAgent 已注册并启动本地进程，返回 paused-or-pinned，随后 bootout 成功；使用临时合成目录，没有联网或模型调用，没有修改当前全局 Skill。不是实际下载/升级验证。
- 私有仓库属性已通过 GitHub API 实读确认。完整原始工程日志与计划任务测试回执留在本地授权目录。
- 全仓 runner 的 evals 39项、runtime 148项、scripts 22项均通过，随后在 PDF 输出套件因当前 Python 缺 jsonschema 停止；没有跳过后声称全仓通过。本轮不扩大到无关依赖环境重建。
- Windows 原生计划任务、新 Codex 会话发现/加载、实际获批私有 Release 自动升级、网络中断实测、断电持久性、运行中会话完全不受影响、新包装的行为与独立 HCQC：**not-assessed**。下载/故障注入单元测试属于模拟验证。
- 本次包装增加版本参考路径及加载映射，模型输入与此前 Python 宿主首答不同；不得复用那一次首答来宣称新 Skill 行为验证通过。不执行未经授权的模型复测或 Formal36。

图源/SVG/根导航已同步，SVG XML 已解析；macOS Quick Look 已实际渲染并由开发者目视检查；GitHub 页面渲染及独立视觉复核未验，不以静态检查代替。

## Release Notes · 待负责人最终批准

- 三能力入口及简单翻译/写作快路径复用现有指令和专业资源，当前只允许合成 Sandbox；不许可真实客户资料、ERP/CRM、自动发送、付款或生产业务。
- 首次明确启用用户级 Beta 更新；今后无需重复 Git 命令。仅应用负责人评论绑定的私有 Pre-release，验证后归档并发布，新会话生效。暂停、固定、回滚保留用户控制。
- 更新器本身仅首次安装审阅过的本地代码；后续包只含 SKILL.md/版本化 Markdown 参考。最低 Codex 0.167.0；Python 3.9+；macOS 与 Windows 调度代码已实现，跨平台验收范围见上。
- 历史原件与安装备份保留。不替负责人签署、不升级 Verified、不合并 main、不发布公共市场。

## 固定版本与产物

待本轮工程提交后，从干净源码固定完整 Commit 构建两次，记录 ZIP/Manifest SHA 并验证独立安装。产物与最终验证回执将在此补记；当前文件不是发行批准。

[安装与控制命令](../../hosts/codex/sales-beta.md) · [分发注册记录](../../registry/sales-assistant-beta.json) · [信任边界 ADR](../../docs/adr/0026-sales-beta-local-updater.md)。最终需要负责人批准固定源码、Manifest/包摘要和分发人员范围；Windows/宿主/行为门禁须明确接受限制或补齐后再发布。
