# K04.3 · Knowledge Engineering capability research and design
2026-11-15 · Internal design comparison, developer review only; no external code, license import or independent effect evidence. Baseline c4a114c95e5ee79c8afa718b1cad11314d7394dd, PR #11 CI #1297 passed. Scope: six distinct knowledge tasks, not six mandatory stages, no platform-specific Skill. The owner authorized starting online R&D; K03 source-level acceptance stays open.

## Evidence and decisions
Read actual registry (32 Draft) and these existing Skill source files at fixed baseline:
| Role | Reused design source (blob at baseline) | Candidate gap / decision |
|---|---|---|
| Collector | repo-researcher b7dc6e250721b4fa5f14dcd5833127a196763c73 | Source intake for user's knowledge, coverage and adapter fallback rather than open-source repo discovery; independent draft |
| Evaluator | critical-thinking 8f6033547878160c6a8e98301da88ca01b568529; decision-making afef31d6804bd1e752c4071e2837fc812cb09ed9; repo-evaluator 95554308aec277f146e719e93d4dfdd8aba3b3a4 | Knowledge-value and rights decisions not repo adoption score; reuse principles, no fabricated scoring |
| Analyzer | repo-analyzer acb9a09329692f275f05a670946f75a68f00305a; contradiction-analysis c66ca08eca3bea018d70fbe5e5c7805cd0521b63 | Compare actual knowledge claims/conditions, not component source decomposition |
| Distiller | skill-distiller 38ab8c81ea35856b3cac088c770313182bfe2a87 | Knowledge candidate with provenance and boundaries, not Skill Creator brief |
| Reviewer | skill-reviewer 4d80dffd58a2e34693569e084877a25a2e470328 | Source fidelity and content rights; not independent Skill release gate |
| Publisher | skill-publisher 631c05103312b4757d190cb7a3072b95a85a7b7b | Internal knowledge registration plan, not Skill distribution or social publication |
Read [online architecture](../../docs/online-knowledge-engineering.md) a1d767f588258ef6ceb75ee1db9029b1aec09378, [enterprise knowledge foundation](../../docs/enterprise-knowledge-standard.md) 7ebcc7487e1c36e4f47e72b3bbef21ed8cf42815, [asset template](../../templates/knowledge-asset-template.md) c7008c13ef6e44ad34a05154d21247974298ca2c, and [catalog](../../knowledge/catalog.md) 2f9995291efc54f4e2ea962be6dea47ee6878c57. All are internal design evidence, not runtime load or external rights. No upstream search/import necessary for this narrow instruction candidate: reuse existing explicit internal design mechanisms; external alternatives/research for platform adapters remain separate. No claim no external alternatives exist.

## Alternatives and scope
Use Core/Meta directly (baseline for comparison; gaps above); six Draft roles (candidate design, independent tests needed); one monolith (deferred because optional routing and distinct review/approval). Draft registry only; no hard dependencies, no programmatic invocation or role independence by registration. Existing knowledge standard, enterprise foundation, source input and template remain authorities, no duplicate knowledge domain or new asset content required. New increment is execution guidance for these roles; link existing knowledge rather than copying it. If independent evaluation finds no useful gain, retain baseline/merge or retire candidate by reviewed decision. No change to ERP ownership, actual source authorization, frozen assets or external actions.

## Candidate brief
- **knowledge-collector**: 在用户明确要求采集或登记知识来源时，判断授权范围、选择可用来源适配器、检查实际读取覆盖与来源记录，给出可追溯结果或最小回退；不自行绕过访问限制。 Output: 状态 collected-partial / collected-provided / needs-input / blocked / excluded；source ID、类型、适配器、真实返回和覆盖、固定版本/摘要（实际可得）、来源身份/时间/许可、授权范围及最小补充请求。不得制造记录或输出未获准原文。
- **knowledge-evaluator**: 评估已提供或已合法采集的知识候选是否值得验证、沉淀或复用；依据目标、证据、增量、适用性及成本选择继续、复用、待核或跳过。 Output: 结论、目标、五维证据与未知、硬门禁结果、理由和下一步；复用候选交 Analyzer 核对语义，不直接登记。
- **knowledge-analyzer**: 对知识候选与实际可访问的既有知识资产进行语义比较、分类、关联和冲突识别，给出 reuse、increment、conflict、reject 或 unknown，不自动合并。 Output: 逐项比较表（候选主张、已读资产版本与证据、关系、理由、适用边界、拟处置），未知与冲突单列；按需交 Distiller 或负责人。
- **knowledge-distiller**: 将获准且有证据的知识来源提炼为独立、可追溯的知识候选，区分来源主张、编辑推断和个人真实实践，保留边界；不复制原文或生成未经验证的事实。 Output: 知识候选正文或复用说明；证据映射、已知限制、待核与授权状态，不生成已批准/已发布标签，不自动制作公开内容。
- **knowledge-reviewer**: 审查固定版本知识候选的来源、语义保真、证据、原创增量、适用性、隐私/权利和风险，记录具体问题与复验条件；独立性与批准单独确认。 Output: 审查范围/版本/实际独立性、逐项判据、问题与依据、结论、复验要求、未审区域。保持四状态轴分离，未验证记 not-run。
- **knowledge-publisher**: 针对已经独立审阅且获得目标用途批准的知识候选，准备可追溯的登记、版本、变更与回滚方案；只产出计划，不执行 Git 写入、社交发布或商业操作。 Output: 登记清单、版本建议、最小变更/回滚与验证计划、证据和审批引用、状态及未执行项。永远不代表实际写入或公开发布。

Predefined synthetic dataset [KE-001](../../evals/knowledge-engineering-001/README.md) is designed before real runs; no baseline collected yet, not-run. Independent reviewers and owner decide actual adoption.
