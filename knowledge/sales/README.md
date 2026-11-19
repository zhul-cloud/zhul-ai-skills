# ZHUL Sales Knowledge Base | 烛龙销售知识库
v0.1.0，负责人授权建设，内容为初始知识沉淀，未经过独立业务效果验证。
## 知识地图
| 资产类别 | 入口 | 职责 |
|---|---|---|
| Philosophy | [销售核心思想](philosophy/sales-philosophy.md) | 为什么做 |
| Methodology | [主动销售方法论](methodology/proactive-sales.md) | 如何思考 |
| Framework | [模型索引](frameworks/README.md) | 如何结构化判断 |
| Playbook | [行动指南索引](playbooks/README.md) | 不同场景如何行动 |
| Case Library | [合成案例库](cases/README.md) | 学习与复盘 |
| Skill | [销售能力地图](../../skills/domain/README.md) | 执行规则，不复制到知识库 |
| Reuse | [HCQC](../../docs/human-communication-standard.md) / [既有等待与例外规则](../../skills/domain/sales-follow-up/SKILL.md) / [隔离修订候选](../../evals/skill-review-repair-001/README.md) | 复用现有质量与接触边界，无新增领域知识，避免重复维护规则 |
## 协作关系
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 P["Philosophy"] --> M["Methodology"]
 M --> F["Framework"]
 F --> B["Playbook"]
 B --> C["Case Library"]
 F -.-> S["Skill 执行规则"]
 B -.-> S
 S -.-> A["Sales Assistant 候选"]
 C -.-> E["独立评估与反馈"]
 E -.-> M
```
图为知识关系和候选复用路径，不是已实现的自动检索或技能编排。人可按图学习；AI 只有实际加载文件才可声称参考。企业批准政策与业务事实独立，冻结MVP不变。

[共享认知底座](../worldview/README.md) 提供跨领域设计参考；[商业本质](../worldview/business-essence.md) 与 [人性洞察](../worldview/human-nature.md) 可供培训和后续候选显式引用，不改变执行规则。

## 成交推进知识增量
[成交方法论](methodology/deal-closing.md) · [四维成交就绪模型](frameworks/closing-readiness.md) · [行动指南](../../skills/domain/deal-closing/references/closing-playbook.md) · [教学案例](cases/closing-cases-001.md)。Draft，独立评估未执行。

## 客户开发知识增量
[客户开发方法论](methodology/customer-development.md) · [四维客户价值匹配](frameworks/customer-value-match.md) · [行动指南](../../skills/domain/customer-development/references/development-playbook.md) · [教学案例](cases/development-cases-001.md)。Draft，独立评估未执行。

## 销售教练知识增量
[销售教练方法论](methodology/sales-coaching.md) · [六维行为成长模型](frameworks/sales-coaching-loop.md) · [陪练指南](../../skills/domain/sales-coaching/references/coaching-playbook.md) · [教学案例](cases/coaching-cases-001.md)。Draft，独立评估未执行。

## vNext 销售决策与证据方法（Draft）
[Evidence-Based Value Selling](methodology/evidence-based-value-selling.md) · [Next Best Action](frameworks/next-best-action.md) · [Evidence Card](playbooks/evidence-card.md) · [六类合成验收](../../evals/sales-assistant-vnext/README.md)。复用现有销售哲学、主动销售、价值谈判、客户价值匹配与 HCQC；本增量未启用运行时，模型行为 `not-assessed`。

## 交互陪练知识增量 RP-001
[客户利益协同模型](frameworks/customer-interest-alignment.md) · [长期合作价值谈判法](methodology/value-negotiation.md) · [探索性陪练案例](cases/roleplay-001-price-to-value.md)。由负责人参与的虚构陪练蒸馏；待独立验证，不代表真实经营成果或执行权限变更。

## 主动询盘成交旅程知识增量
[Proactive Inquiry Journey](methodology/proactive-inquiry-journey.md)：负责人提供的 Fouwell 通用实践蒸馏，双轨旅程与四类价值跟进；未独立验证，不代表普遍价格授权或固定触达节奏。

## Phase 4-K02 · 企业与销售知识建设
[销售全旅程知识地图](lifecycle-map.md) · [企业知识源盘点](enterprise-source-inventory.md)。九个场景的通用知识导航与十类企业知识采集要求，非已批准 SOP；以现有 Git 资产为源，独立内容审查和效果验证待执行。

## 话术库候选审计
[销售话术库候选审计](phrase-library-audit.md)：福唯版业务365工作簿作为候选主版本，通用版作对照，聊天记录只作脱敏实践反馈；未批量迁移原文。

[自动候选复核包](phrase-candidate-review-pack.md)：34 个去重后的主题场景索引，等待逐项人工复核。

[话术蒸馏候选](phrase-distillation-candidates.md)：第一批 16 个安全方法候选，已去除高风险施压模式，待独立内容评审。

[话术复用映射](phrase-reuse-map.md)：与现有 Sales Skill/知识资产的 reuse、increment 和 policy gate 判断。

[首批五类合成话术示例](playbooks/phrase-examples-001.md) v0.1.1：Draft，含中英示例与适用边界；PH-02 区分附件缺失和仍待核实，避免凭附件状态增添事实。独立内容评审范围见 [K03-R05](../phase4-k03-review.md#r05--话术索引与-hcqcpartial)，模型效果及来源权利仍未验收。

[SR-001 审查修订候选](../../evals/skill-review-repair-001/README.md)：隔离 Draft 对照；既有注册版本、知识资产、冻结和运行规则不变，行为验收未执行。

## 销售场景知识库 · 365 来源候选
[场景知识复用索引](scenario-knowledge-365.md) · [来源审计](../../research/analyses/sales-scenario-365-audit.md)。365 文本场景扫描、12 候选分类、365 张本地 Draft 知识卡（保留原27、新增338）。新增338待完整源级语义审查，全部待独立审查，66张含绘图场景未审图像；39条英文参考表达，未批准运行，不替换既有 PH 或 Skill。

## Practice.2 后续集成候选
销售 Practice.2 的 Necessity First、Minimum Friction、Channel Adaptation、Context Isolation 仅作为后续企业知识与客户记忆验收候选。企业知识必须保留版本、来源、适用范围和批准状态；客户记忆必须限定当前客户/商机、可追溯、可清理，不默认持久化付款凭据或跨客户事实。候选验收见 [PX-03](../../applications/sales-assistant/personalization-spec.md#81-practice2-principles-for-future-enterprisememory-acceptance)，未启用运行时集成。
