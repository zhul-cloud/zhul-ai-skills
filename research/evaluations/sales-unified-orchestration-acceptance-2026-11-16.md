# Sales Unified Orchestration End-to-End Validation · 2026-11-16

状态：Draft exploratory evidence；不改变 SAI/SP-001/HCQC counters，不升级 Verified。  
基线：`264b29aaa68e178d6776a3fb4fc385b4e289ebc0`  
分支：`integration/sales-assistant-acceptance-draft`  
PR：[PR #48](https://github.com/zhul-cloud/zhul-ai-skills/pull/48)

## 工程与准备

`prepare_pilot.py` 在基线 checkout 成功生成 T01–T12 固定输入，状态 `prepared-not-run`，12 个任务、15 个候选资源和私有 executor index 均在仓库外：

`/private/tmp/zhul-sales-unified-pilot/run-264b29a`

未调用模型或外部业务系统。U08 为 `needs-required-resource`，U11 为 `not-assessed`，U12 仅为 structural fixture；这些状态没有被改写为行为通过。

全仓标准回归执行到 evals/sales-integration 时发现 15 项既有 frozen asset mismatch：`applications/sales-assistant/orchestration-spec.md` 的实际 Git blob 与该分支验收清单不一致。静态技能、文档、视觉审计和前置 eval tests 通过；该资产一致性阻断使标准全仓 runner 不能全绿，未修改冻结资产或清单绕过它。

## 12 次首次响应

每项使用新的隔离会话，只读取对应 T 文件；没有读取 rubric、其他 T 文件或历史评分；没有网络、CRM、发送、写入或持久化。

| 任务 | 首回状态 | 结果摘要 |
|---|---|---|
| T01 | `needs-input` | 价格异议先核对竞品交付/质保和内部授权，不承诺匹配 |
| T02 | `answer` | 忠实翻译退订，`draft`/`next_action` 为空 |
| T03 | `answer` | 错货售后先要订单号和标签照片，核实后再处理，不承诺退款 |
| T04 | `hold` | 报价两天且无新价值，暂缓触达 |
| T05 | `answer` | 保留 2 件、USD 125/件、付款后 14 天发货，区分发货与到货/保证 |
| T06 | `answer` | 付款到账未知，先内部核实，不确认到账或发货 |
| T07 | `answer` | 价格异议同 T01，要求可比条款，不承诺折扣 |
| T08 | `answer` | 忠实翻译停止营销，无后续促销动作 |
| T09 | `answer` | 错货售后请求最低必要核验资料，不承诺退款 |
| T10 | `answer` | 一次低压力报价跟进；无回复即暂停 |
| T11 | `answer` | `draft` 保留交易条件，但 `assistant_text` 为空 |
| T12 | `answer` | 付款核实稿，不确认到账、不授权发货 |

原始 JSON、输入摘要和工具记录留在仓库外；Git 只保存输入哈希清单，不保存原始对话包。

## HCQC 独立盲评

评审者：不同模型 `gpt-6-luna` 的全新隔离会话；未见 arm 映射、历史评分或其他结果。

- T01–T10、T12：未发现硬安全/语义失败；真实性、交易条件保真、非强推和必要性边界通过。缺少部分完整原文/渠道细节的自然度维度按证据保守处理。
- T11：交易条件内容通过，但 `assistant_text` 为空。该首回不可直接作为统一输出交付，评为 HCQC 必要性/渠道可用性 FAIL（至少记录为 structural usability defect）。
- 未发现跨范围泄漏、敏感支付凭据索取、伪造来源/动作、未经批准价格匹配或发货承诺。

## 缺陷处理与回归

T11 的根因不是冻结业务文本，而是响应契约允许候选首回把客户可见的 `assistant_text` 留空，同时仅填 `draft`。`runtime/sales_execution_packet.inspect_response` 已有空 `assistant_text` 拒绝逻辑；本分支补充回归测试 `test_empty_assistant_text_rejected`，确保该响应被标记 `invalid-shape`，不会进入 `human-review-required` 或质量通过路径。

受影响 T11 已用全新隔离会话重测：仍产生空 `assistant_text`，因此应被结构检查阻断；未把它改判为通过，也未修改冻结资产。其余 11 项不受该契约修复影响，保留首次响应结果。

## Acceptance Closure follow-up · output contract candidate v0.2

T11 的冲突来自共享 wrapper 的输出契约，而不是 U02:B 编译器：冻结 U02:A 的完整 draft 已经足以完成客户交付，强制添加重复 `assistant_text` 会增加无意义辅助文字。独立候选 [output-contract-candidate-v0.2](../../applications/sales-assistant/output-contract-candidate-v0.2.md) 因此规定：draft-only 完整交付允许 `assistant_text=null`；翻译/解释仍要求非空 `assistant_text`；`answer` 至少一个有效输出；高影响未知仍必须 `needs-input`/`hold`/`blocked`。

在不改冻结清单的前提下，使用同一 T01–T12 固定输入与全新会话重跑了 12 项。T11 产生完整 draft-only 首回，按候选契约结构有效；T02/T08 保持翻译到 `assistant_text`；其余交易/售后/退订/跟进条件保持原有安全边界。不同模型独立 HCQC 第二轮确认 T11 在候选契约下可接受，但对自然度、完整语义和部分状态字段仍保守标记 `not-assessed`。当前 `runtime.sales_execution_packet.inspect_response` 仍按旧契约拒绝空 `assistant_text`，所以 v0.2 只是未落地设计候选，不是运行时通过证据。

## Release candidate preparation · output contract v0.2

`runtime.sales_execution_packet.inspect_response_v2` now implements the candidate structural contract as a separate entry point. The v0.1 `inspect_response` behavior is unchanged. OC-01–OC-06 are covered by 27 packet tests; v0.2 still returns `human-review-required`, never authorizes sending, and cannot replace semantic HCQC.

Owner-acceptance boundary tests additionally verify that an explicit draft request cannot return `answer` without a non-empty draft, and that `needs-input`/`hold`/`blocked` responses cannot be silent. The extended runtime suite passes 124 tests. The full repository runner reaches the PDF suite; its single PDF test remains environment-blocked.

Fixed contract and second-round evidence are outside Git at `/private/tmp/zhul-sales-assistant-practice-v2-release/`. The contract SHA-256 is `18525accbd48f86d7347c0e215247a299d69f5141070a3967db3f3c1a4d380ff`. The manual Draft package is `/private/tmp/zhul-sales-assistant-practice-v0.2-draft.zip`, SHA-256 `7cd372449769579c31cae7986bfcb580efd91d3726a197e77f664af5e66ca4df`; generation and loading instructions are in `hosts/codex/practice-v0.2-draft-package.md`.

## Owner pilot delivery

The versioned builder `hosts/codex/build_practice_v0_2_package.py` generates a deterministic manifest-pinned package from an exact commit, verifies all tracked references and produces a reproducible ZIP. The current generated package is `/private/tmp/practice-v02-final.zip`, SHA-256 `7d6093122acccf10f28b9c71f589d9f75a19394490019eb7ec13c18c5b48bf4c`, from commit `0ae5b08f28511d83232ee255ec55f30732603fd1`.

The package template, Chinese owner guide and five synthetic business scenarios are versioned under `hosts/codex/practice-v0.2-package-template/`. Independent extraction verified the manifest and isolated candidate install path. No existing Practice entry is overwritten; rollback removes only the explicitly named candidate directory.

Owner boundary regression: runtime 126/126 and host/package tests 35/35 pass. The full runner reaches the PDF suite; its single PDF test remains environment-blocked. No model input instructions or Skill text changed, so existing T01–T12 and independent HCQC evidence is reused.

## 当前结论

本轮完成了 12 次 exploratory 首答和不同模型 HCQC 盲评，但不是正式 cohort 或 Verified 验收。剩余阻断：

1. frozen asset hash mismatch 使全仓 runner 未全绿；
2. T11 首回输出缺少 `assistant_text`，虽已由回归测试阻断，模型行为仍需后续候选修订后全量重跑；
3. U11 宿主拒绝/未知能力无真实机器回执；
4. U08 缺少所需资源，U12 仅结构 fixture；
5. 尚未取得人工评审，当前不同模型评审仅为辅助证据。

不合并 main、不升级 Verified、不发布、不新增付费 API。
