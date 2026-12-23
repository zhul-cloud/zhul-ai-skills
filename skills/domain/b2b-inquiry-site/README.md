# 烛龙 B2B 询盘站 | ZHUL B2B Inquiry Site
b2b-inquiry-site，Domain v0.8.0 Draft。把企业的真实资料生成为以获取询盘为目标的静态独立站，并在生成后给出 SEO 与 GEO 就绪评分。

## 定位
面向外贸工厂和 B2B 企业的产品展示与询盘网站。不做购物车、支付、订单和库存；B2C 店铺不在当前范围。

## 流程
确认范围 → 整理事实 → 规划页面 → 定风格 → 生成静态站 → 接通询盘路径 → 评分与修正 → 交付。

必需资料齐全且用户没有对规划提要求时，按默认方案直接生成草稿，再请用户确认路由清单。资料来自既有文档、彼此有冲突时，按保守口径出草稿并逐条列出处理方式请用户确认；缺必需资料或冲突没有安全的默认做法时才先问。明细写入产物目录旁的 `delivery-notes.md`，给用户的回复只保留结论、预览方法和待决定事项。

评分由 [站点 SEO/GEO 检查](../site-seo-geo-audit/README.md) 完成。两者没有注册的硬依赖，按概念手工交接：宿主中没有加载评分技能或不能运行脚本时，评分一步标为 not-run。页面文字遵守 [Human Communication Standard](../../../docs/human-communication-standard.md)。

## 素材
[assets/](assets/README.md) 里是建站时直接复制使用的公共素材：五份样式（字体、基础、十种风格、五种页面骨架与四种主视觉版式、特效）、一份特效脚本、风格卡模板，以及九种开源字体的 11 个文件和许可文本。技能从中选定风格、页面骨架、主视觉版式和抢眼特效各一种，把文件原样复制到产物的 `assets/` 目录，并填一份 `DESIGN.md`。设计依据是 [独立站 UI/UX 设计标准](../../../knowledge/marketing/standalone-site-design-standard.md)。字体只有拉丁字符，其他文字退回系统字体。素材随所有宿主的包分发，包括 ChatGPT、WorkBuddy 的上传包；上传宿主里能否复制字体文件没有实测。

## 边界与当前状态
- v0.7.0 起的素材用法做过[三轮共七次试用](../../../evals/standalone-site-006/README.md)，没有对照组，也没有评审；负责人看过其中“蓝图加目录”一种组合的演示站并答复“可以”；v0.8.0 的修订从安装后的入口试过两次，试用之后又补的几处说法没有再试；此前五轮测试针对的是没有素材的版本。
- 安装后的入口不带 Human Communication Standard、输入输出契约和结构检查器。v0.8.0 起技能写明这些是仓库里的文件，手边没有时以随包的四份参考为准，并在静态输出约定文末附了一份“结构自查”供手工核对。结构检查器在入口里仍然不能运行，这一步只能手工核对并如实写明没有运行。
- v0.8.0 另外写清了三处：占位按页面上出现的处数计；回复五项各自的条数上限；起订量、交期这类商业条款的冲突按保守口径出草稿，只有技术条件上的冲突才先问。“目录”骨架的文章页和询盘页不再用样式调换左右两栏。
- 只使用用户确认的业务事实，资料缺失处保留显式占位。
- 不部署、不注册域名、不提交搜索引擎、不发送真实询盘。
- 产物须满足 [静态输出约定](references/static-output-contract.md)。
- 模型行为做过五轮探索性测试，前三轮为同模型评审，后两轮改由另外几种模型评审和执行，见 [首轮记录](../../../evals/standalone-site-001/README.md)、含对照组的 [第二轮记录](../../../evals/standalone-site-002/README.md) 、修订后重跑的 [第三轮记录](../../../evals/standalone-site-003/README.md)、[第四轮记录](../../../evals/standalone-site-004/README.md) 与含重复配对的 [第五轮记录](../../../evals/standalone-site-005/README.md)；评审者都是模型，不构成行为验收。对客英文只有模型评审（“自然”3 到 4 分，满分 5），人工评审包见第五轮记录，尚无人评审；询盘转化和各宿主中的实际表现未验证。
- 定位正在调整：负责人确认独立站以现有 ERP 为后台，本技能将围绕 ERP 的站点发布流程重新定位，见 [ADR-0029](../../../docs/adr/0029-standalone-site-on-erp-backend.md)；调整落地前，下面描述的仍是现有做法。
- 交付物的组成与事实表的结构分别由 [输出契约](../../../outputs/b2b-inquiry-site/README.md) 和 [输入契约](../../../inputs/b2b-inquiry-site/README.md) 规定；能力边界与两项技能的关系见 [ADR-0028](../../../docs/adr/0028-standalone-site-capability.md)。

[执行规则](SKILL.md) · [静态输出约定](references/static-output-contract.md) · [测试计划](tests/cases.md) · [研究记录](../../../research/analyses/standalone-site-001.md)
