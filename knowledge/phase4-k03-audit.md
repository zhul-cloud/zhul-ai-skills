# Phase 4-K03 · Personal Wiki Discovery Audit

状态：Draft audit · 初步只读统计 · 覆盖未对账 · 候选已另行编辑、未整体验收 · 2026-11-15

本报告只记录安全聚合结果和候选方向。个人 Wiki 原件保留在授权环境，详细文件清单、内容摘录和敏感标识不进入 Git。

## Baseline and method

- 审计基线：`main` / `513070743b36d503a4c84ef7d97c6149199d227e`
- 来源：负责人指定的个人本地 Wiki；仅只读访问
- 支持格式：本轮以 UTF-8 Markdown 作为可审计知识文档；其他格式仅计为未审计，不自动解析或迁移
- 处理：递归枚举 → 目录边界筛选 → Markdown 可读性检查 → 标题/长度/主题聚合 → 与现有 ZHUL 知识目录比对
- 原件状态：原审计报告称未写入、重命名、移动或删除；无审计前后完整哈希快照。审计前已观察到个人 Wiki 工作树存在大量预先变更，因而无法证明整个来源目录在更长时间窗口内未变化

## Preliminary inventory (not reconciled)

| Category | Count | Treatment |
|---|---:|---|
| Wiki files observed | 22,798 | 仅作总量背景，不代表知识覆盖量 |
| Eligible Markdown documents | 166 | 脚本读取与主题聚合，非逐文件语义审计 |
| Eligible documents unreadable | 0 observed | 仍需后续对非 UTF-8/二进制资料单独处理 |
| Eligible non-Markdown files | 26 | 未读取内容，保留为未审计（24 PNG、1 无扩展名、1 SQL） |
| Exact normalized duplicates | 0 clusters observed | 不代表没有语义重复 |
| Product/model/spec records | 158 个文件级条目及相关压缩包 | 跳过，未来归 ERP |
| Customer, supplier and pipeline records | 30 个文件级条目 | 跳过，业务事实和敏感资料 |
| Company, venture and marketing material | 约 3,000 个文件级条目 | 跳过，权限、隐私或内容授权未知 |

可审计 Markdown 按候选来源域分布：`体系` 58、`seo-geo` 32、`sources` 21、`concepts` 18、`analyses` 14、`scripts` 14、`procurement` 3、`ai-concepts` 3、`trade-notes` 2、`trade-subscription` 1。目录计数用于范围核对，不表示内容已批准或适合迁移。

## Candidate classification

| Candidate group | Evidence scope | Existing ZHUL comparison | Decision |
|---|---|---|---|
| Sales methods and communication | `sources`、`scripts`、部分 `concepts` 与 `trade-notes` | 与 `knowledge/sales/`、Sales Domain Draft 和 K02 销售旅程有明显主题重叠 | 优先做去重和来源权威审查；没有增量的内容只建立引用，不复制 |
| Procurement methods | `procurement` 与采购相关来源条目 | `knowledge/procurement/` 只有入口，暂无正文资产 | 高优先候选；先确认是否为个人笔记、公开资料或企业 SOP，再蒸馏通用方法 |
| SEO/GEO and content operations | `seo-geo`，部分分析类文档 | 当前 ZHUL 没有独立 Marketing 知识域；与 K05 Content Factory 有潜在关系 | 中优先候选；K03 只做知识筛选，内容草稿生产留给 K05，实际发布另行授权 |
| AI concepts and knowledge architecture | `ai-concepts` 与少量分析文档 | 与 Worldview、知识协作架构和价值链设计有交集 | 低量高价值候选；必须区分个人观点、外部事实和 ZHUL 已有决策 |
| General frameworks and personal development | `体系` 与部分 `concepts` | 与现有 Worldview/Core 方法有可能重叠，且个人属性较强 | 暂不迁移；只保留候选索引，等待范围和授权确认 |

## Duplicate and conflict findings

报告未观察到规范化全文重复簇；原始去重口径和逐文件台账待核。语义层面存在以下待核问题：

1. Sales 来源可能重复已有销售方法论、Playbook 和 Skill 指令；必须先判断新增证据、适用范围和授权，不得把话术原文批量复制到 `knowledge/sales/`。
2. Procurement 来源可能包含企业实际流程或供应商事实；在权威来源、负责人和授权不明时，只能保留“待核”状态。
3. SEO/GEO 与 AI 相关内容包含外部观点、个人判断和可能过时的平台规则；必须记录来源、日期和许可，不能直接标为事实。
4. `体系` 与分析文档的主题边界较宽，不能因为标题相近就判定为 Worldview 或 Core 知识增量。

当前没有足够证据判定任何候选为 `validated`、`approved` 或可直接转为 Skill。模型效果、宿主行为和业务效果均未评估。

## Prioritized distillation plan

### K03-A · Procurement method candidate

- 目标类型：`methodology` / `framework`
- 来源状态：来源、许可、企业授权待核
- 价值假设：补足采购知识域的寻源、询价、供应商评价和异常处理方法
- 约束：剔除供应商名称、实际价格、库存、订单和业务事实
- 验收建议：人工内容评审、来源回读、合成采购场景；通过后再考虑独立知识增益评估

### K03-B · Sales knowledge reuse map

- 目标类型：引用索引与去重报告，不默认新增正文
- 来源状态：个人 Wiki 原件，权限和公开/企业范围待核
- 价值假设：发现现有 Sales 资产的缺口、冲突和可复用来源
- 约束：不改冻结 MVP、不复制客户案例、不把个人话术当企业政策
- 验收建议：逐条对比现有 `knowledge/sales/` 和 K02 资产，标记 reuse / increment / conflict / reject

### K03-C · SEO/GEO knowledge candidates

- 目标类型：`methodology` / `playbook`，后续可供 K05 Content Factory 参考
- 来源状态：多来源混合，许可和时效待核
- 价值假设：形成可追溯的内容与搜索方法资产
- 约束：不直接发布、不承诺排名或流量、不复制第三方文章
- 验收建议：来源固定、事实/推断分离、平台规则时效审查、合成内容任务评审

### K03-D · AI and knowledge architecture notes

- 目标类型：Worldview 或架构研究候选
- 来源状态：个人观点和外部资料混合
- 价值假设：补充知识价值链和企业智能架构的研究输入
- 约束：不能覆盖已有 ADR；重大设计变更另立 ADR
- 验收建议：与现有 ADR-0010、0011、0014、0015 逐项比较，重复则引用，冲突则保留待核记录

## Gaps and blockers

- 尚未指定 K03 候选的知识负责人和内容评审人
- 尚未核实个人 Wiki 各来源的许可、企业授权和可公开范围
- 非 Markdown、扫描件、表格、音视频和压缩包未进入本轮内容审计
- 无法仅凭文件名判断权威性、时效性或业务真实性
- 不能从本次盘点推出模型增益、宿主可用性或商业价值
- 个人 Wiki 在审计时本身不是干净工作树，统计结果只能作为本次快照的聚合基线，不能作为稳定版本清单

## Owner review required

负责人需要先确认：

1. 允许进入下一轮人工复核的候选组（建议先 K03-A、K03-B）
2. 每组可使用的来源范围、授权状态和敏感信息处理规则
3. Product/Model/Spec 排除范围继续由 ERP 承担
4. 每组知识评审人和是否允许形成小规模非敏感衍生条目

在上述确认前，本报告不触发迁移、批量蒸馏、Skill 修改、运行时加载、K05 内容生产或任何发布动作。

## R01–R08 补充
[接管审计](phase4-k03-review.md) 确认十类 Markdown 计数和为166；22,798 总观察数、158/30 分类量及约3,000 排除量不能对账为互斥全量，未知不补数。原26个非 Markdown 未读，源覆盖、许可和独立评审继续开放。
