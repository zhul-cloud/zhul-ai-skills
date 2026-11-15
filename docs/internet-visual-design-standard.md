# ZHUL Internet-native Visual Design Standard v1.0 · 烛龙互联网原生视觉规范
2026-11-16 · Draft · 负责人明确认可蓝紫互联网风格并要求统一 GitHub README 图像，实施已随 PR #27 归并。实际渲染、设备可读性及独立语义审查分别验收；非商标、发布、商业或架构变更授权。
[知识产品设计](knowledge-product-design-standard.md) · [应用标准](application-standard.md) · [文档规范](documentation-standard.md)

## 1. 设计语言
现代数字产品风格：白及极浅灰蓝背景、深色无衬线标题、蓝紫渐变品牌头部、卡片式信息层级、细边框和克制装饰。以可读性和真实工程语义优先，不以风格替代信息；可借鉴常见 SaaS 的排版原则，不复制第三方品牌标志或独特版式。优先使用既有图源原生可编辑 SVG；图生图仅用于视觉探索，不能用像素图替代工程源。

| Token | Value | Role |
|---|---|---|
| Canvas | #F6F8FF / #FFFFFF | 页面、浅背景 |
| Ink | #17233E | 正文 |
| Secondary | #475569 | 辅助信息 |
| Blue | #2455D6 | 应用及信息强调 |
| Violet | #6941C6 | 编排、次级强调 |
| Gradient | #1746C5 → #6434C4 | 品牌头部、标题区 |
| Line | #D5DDF5 | 卡片边框 |
| Connector | #6376C9 | 通用关系箭头 |
| Skill | #087D79 / #E8F8F5 | 技能/能力语义 |
| Governance | #975711 / #FFF3D9 | 人工、审查、风险门禁 |
| Neutral | #64748B / #F0F3FA | 基础设施、非激活或规划（仍加文字和线型） |
| Blue surface | #EAF0FF | 应用卡片 |
| Violet surface | #F1ECFF | 编排卡片 |

色值为初始版本规范，不宣称已经过完整对比度、设备及用户体验评估。目标正文对比度 4.5:1、大字 3:1；白字用深蓝紫底；色彩不是唯一载体。保留原有实际/规划、自动/人工、数据权威、失败/停止、外部业务系统等语义；色彩统一不得消除状态颜色差异、标签或线型。布局优先网格、圆角卡片、合理间距，渐变用于有限标题及浅背景，避免文字遮挡和过重阴影。双语标题及缩放可读，字体使用已授权的系统无衬线字体回退。

## 2. 工程图交付
所有已选应用、集成、系统及能力架构沿用既有稳定 SVG 文件路径；保留对应 Mermaid/可编辑源、文本、布局关系和箭头。SVG 自包含、不依赖外链脚本/字体/图片。新的图须有 title、desc、viewBox、状态和图例。工程语义以权威代码/规范为准，不能把概念参考图画成已验证调用链。图像升级不是功能升级。README 引用保持有效，整体图与模块细图按实际语义分别呈现；必要时由首页链接到对应文档。任何新增图同 PR 持久化，遵守既有冻结及发布门禁。

## 3. 首轮迁移清单
基线 PR #25 head 5db02f6c8cd3e3a078da9f4c701d9d3f078cb40b。已核根 README 的 12 个 Markdown SVG 引用，并补充相对于 main 的三张新增图。首轮直接改造以下 15 个 SVG；不更换文件名或重绘架构拓扑。
- [target-architecture](assets/architecture/target-architecture.svg)
- [system-architecture](assets/architecture/system-architecture.svg)
- [capability-architecture](assets/architecture/capability-architecture.svg)
- [knowledge-collaboration-architecture](assets/architecture/knowledge-collaboration-architecture.svg)
- [knowledge-value-chain](assets/architecture/knowledge-value-chain.svg)
- [distribution-architecture](assets/architecture/distribution-architecture.svg)
- [evolution-architecture](assets/architecture/evolution-architecture.svg)
- [online-knowledge-engineering](assets/architecture/online-knowledge-engineering.svg)
- [knowledge-assistant-architecture](assets/architecture/knowledge-assistant-architecture.svg)
- [online-knowledge-integration](assets/architecture/online-knowledge-integration.svg)
- [content-assistant-architecture](assets/architecture/content-assistant-architecture.svg)
- [knowledge-products-feedback-integration](assets/architecture/knowledge-products-feedback-integration.svg)
- [host-capability-integration](assets/architecture/host-capability-integration.svg)
- [native-knowledge-tool-integration](assets/architecture/native-knowledge-tool-integration.svg)
- [open-capability-implementation](assets/architecture/open-capability-implementation.svg)

首轮对既有矢量图执行样式重绘（渐变、浅色面板、边框和配色），**不是重新设计架构或全面重新布局**。逐图检查原文 title/desc/text、viewBox、path d、箭头及虚线属性签名与原版一致；未检查所有节点的可视裁切或对比度。当前 GitHub 连接器没有完整分支目录树枚举；默认分支代码搜索无返回，故清单不保证覆盖所有子 README、其他图像格式或内联图。下一步在可信完整 checkout 扫描全部 README（Markdown/HTML 引用与 Mermaid）、SVG 目录和生成脚本；检查未迁移项并在相同规范下补齐。实际 GitHub 渲染、手机缩放、字体及状态对比、独立语义审查和精确 CI 分别记录。两张会话中概念参考 PNG 不提交，未替代任何工程图。

## 4. 知识产品
后续内部知识海报、PDF、工具模板采用本品牌方向；不同载体按任务选择版式，保留内容证据、权利、版本、实际用户体验、独立评审及正式发布边界。旧暖白铜金作为历史视觉版本保留，不默默改旧产品文件；本次不重生产品、不提交真实来源或衍生原型。无需新运行服务/渲染器。

## 5. Visual acceptance inventory
PR #26 first style migration head bb0447f8 CI #1486 success. Added [read-only tracked visual audit](../scripts/audit_visual_assets.py) to existing Validate CI. It enumerates Git-tracked README.md, common Markdown/HTML image references, inline Mermaid indicators and architecture SVG XML/ID references; reports remaining legacy/other assets and incomplete reference forms. It is a static check, not a full Markdown parser, renderer or independent reviewer. The latest CI log is the inventory evidence; no claim of full coverage until read. Actual rendering and contrast checks remain separate.

## 6. Inline Mermaid presentation
Use the same base theme and role palette for inline README Mermaid diagrams: blue application, violet orchestration, teal skill, amber governance, neutral infrastructure/planning. Keep explicit dashed/planned distinctions and graph text/topology intact. All 24 README files identified in CI #1495 now have the theme applied to their existing Mermaid blocks; actual GitHub rendering and mobile readability remain unverified. These existing diagrams are source presentation updates, not newly designed architecture.

## 7. 2026-11-16 本地 SVG 独立视觉复核
以 main `1391210433a6839bf22ae18723d04767614383e6` 的15张现有 SVG 为基线，通过 BrowserOS 本地逐图实际渲染检查553处文本，未见可见裁切、互遮或缺字。发现 evolution-architecture.svg 的 Discover 编号01（14px）在 #F0F3FA 底上用 #64748B，对比度4.284低于正文目标4.5；本轮仅将该文字 fill 改为既有 Secondary #475569，复算为6.822。修后25处文本再次实际渲染并经主评审检查，未见视觉问题；路径、文字、尺寸和拓扑未变。

其余实色文本的本轮色值检查未低于适用目标；三个 header 浅色对两个渐变端点的最小对比度分别7.420、6.800、6.022。此为色值模型和所见本地渲染，不是逐像素或全站可访问性认证。精确 revision 的 GitHub 页面返回404/Sign in，现有浏览器无可用访问会话，未更改登录；GitHub 首页嵌入、24个 README 的 Mermaid 及手机可读性仍未核。临时截图与本轮标签已清理，无新增服务/安装。实际资产及定点修订以本轮 Git 提交为准。
