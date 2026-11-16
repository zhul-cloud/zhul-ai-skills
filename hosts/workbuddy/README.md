# WorkBuddy Host Adapter v0.1.0 (draft)
腾讯 WorkBuddy 为第四个宿主，面向国内业务人员。依据 [官方技能上传说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) 与 [企业版 Skills 结构](https://cloud.tencent.com/document/product/1831/137452)，优先采用客户端手工上传 ZIP；[腾讯云社区 ZIP 示例](https://developer.cloud.tencent.com/article/2721267) 提供操作参考。具体 ZIP 目录兼容性须实际导入验证，不假定个人版与企业版内部目录相同。
从仓库根目录：
```sh
python3 hosts/universal.py export --host workbuddy --app "客户背调" --out /tmp/zhul-wb --allow-draft
python3 hosts/universal.py verify --bundle /tmp/zhul-wb
python3 hosts/workbuddy/package.py pack --bundle /tmp/zhul-wb --out /tmp/zhul-customer-due-diligence.zip --allow-draft
python3 hosts/workbuddy/package.py verify --bundle /tmp/zhul-wb --zip /tmp/zhul-customer-due-diligence.zip
```
ZIP 含单独技能根目录、SKILL.md 和 references；ZHUL manifest 保留在导出目录中，不作为 WorkBuddy 专有元数据上传。审查来源后，在客户端「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」选择 ZIP，检查已安装列表，显式请求烛龙客户背调并确认 Draft 试验。用虚构案例先验证；未授权不上传真实客户资料。旧包保留用于手工恢复；升级前关闭旧技能，依客户端实际功能操作，避免覆盖用户自有技能。
当前无真实安装、宿主调用、目录兼容或模型效果证据。仅导出/校验代码，不自动上传、不改客户端配置、不写 CRM、不调用模型。若无法导入，保留错误信息，不猜测平台私有结构。[四平台验收](../../docs/cross-platform-evaluation.md)。

## Sales Assistant v0.1.0 Draft
[统一销售助手快速开始](../sales-quickstart.md)；复用 hosts/chatgpt/native_sales.py 的指令型单根 ZIP，实际导入兼容性待验，不修改原客户背调打包。

## OS-specific installation
[macOS / Windows / Linux 快速开始](../../README.md#quickstart) · [分系统与路径说明](../universal-installer.md)。macOS/Linux 使用 python3，Windows PowerShell 使用 py -3（或已核实版本的 python）；实际客户端与账号可用性需单独确认。WSL 与 Windows 原生环境不共用技能发现路径。
