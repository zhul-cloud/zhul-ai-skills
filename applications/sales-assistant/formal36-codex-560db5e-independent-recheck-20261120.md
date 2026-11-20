# Formal36 · Codex commit 560db5e 独立复核及新增 SHA 不一致（2026-11-20）

**审阅方**：ChatGPT 业务/产品审核，不代替 Codex 本机原始证据核验，不代替负责人签署。此文是 [PR #56](https://github.com/zhul-cloud/zhul-ai-skills/pull/56) 的后续独立补充，未修改 PR #52 的任何 participant cases / protocol / overlay、Skill、已安装 v0.2、冻结资产、main 或原有 Codex 报告。

## 1. 直接重新打开的准确资料

- Codex **commit** [`560db5e156a4494b3f4ea077faaca45037d26cd4`](https://github.com/zhul-cloud/zhul-ai-skills/commit/560db5e156a4494b3f4ea077faaca45037d26cd4)，恰好只新增两份脱敏审计资产；
- [Formal36 审计报告](https://github.com/zhul-cloud/zhul-ai-skills/blob/560db5e/applications/sales-assistant/formal36-go-no-go-independent-audit-codex-20261120.md)；
- [Formal36 证据索引](https://github.com/zhul-cloud/zhul-ai-skills/blob/560db5e/applications/sales-assistant/formal36-evidence-index-20261120.md)；
- [PR #52](https://github.com/zhul-cloud/zhul-ai-skills/pull/52) HEAD `024f7707ca3cf17b5a47589fc93acf9c07f8f5f6` 的原 `evals/sales-assistant-vnext/{participant-cases.json,comparison-protocol.md,trial-overlay.md}` 文件**全文**；以及 PR #52 / #55 的 Codex 最新公开评论（#7030028990、#7030161083）。
- 原固定实验协议 [VNX-CMP-001](../../evals/sales-assistant-vnext/comparison-protocol.md) 与 [PR #55 既有十三项门禁审查](https://github.com/zhul-cloud/zhul-ai-skills/pull/55)。

**说明**：实际读取的是 GitHub 文件 UTF-8 内容；独立计算了文本字节的 SHA-256（算法以标准 `abc` 测试向量核对，Protocol/Overlay 与 Codex 报告值也完全一致）。此处**没有**取得 Codex Mac 上“实际加载”文件的字节，也没有核算本地 candidate manifest 9/9；这些仍是 Codex 有记录的工程报告。

## 2. 明确的新证据异常（对 Gate #03 有影响）

| 资源 | 本次从 PR #52 原文件内容独立计算 SHA-256 | Codex `560db5e` 报告/证据索引 | 判断 |
|---|---|---|---|
| `participant-cases.json` | **`e1124a35b7ef3959fef7ba97d0a96d2cdf556a77a1a4b4ae02cc0809b0dd3073`** | **`e1124a35b7ef3959fef94f9c15d89058f4d2c63786b07e18af1c2245c71da823`** | **MISMATCH；Gate #03 不能标“已完成双端一致性核验”** |
| `comparison-protocol.md` | `553be8cfa8043b5f77c2f7892822fa4c184b09133910cc774dd51b4d93eeb019` | 同值 | MATCH |
| `trial-overlay.md` | `479053d756e2a402d9874a1750a1ca804ecf09d7d699ea40e26e91376025fe46` | 同值 | MATCH |

参与者输入 `participant-cases.json` 的 Git blob SHA 在 PR #52 为 `75dcf8c4158f171c28c54de2763f87ec6f2fac8e`；Git blob SHA (SHA-1) 不能与 SHA-256 数值直接比较。这不是指控 Codex 跑了不同题目：**只证明 GitHub 冻结文件内容与新报告显示的 SHA-256 不一致。** 可能是复制/文档录入错误，也可能是实际检查文件不是 PR #52 的那份；在确认前原因标 `unknown`。

**下一动作**：Codex 只需对固定已知绝对路径（不可宽范围 `find`）执行 `shasum -a 256`，同时核对 GitHub PR #52 精确 blob/commit 的 participant cases 与本地准备加载的文件。生成脱敏的 `path+actual sha+expected sha+match/mismatch+commit/blob id` 收据；若是审计文本错字，按来源事实做单独勘误，**不要修改冻结 cases 来迎合错误哈希**。若实际加载文件的内容确实不同，必须暂停并先明确整个对照的真实性/基线同源问题，不得静默继续。

## 3. 审计报告的第二个小不一致

Codex 文件开头写 `evidence-sha256.txt` 为“79个持久证据条目”，但 Gate #11 行写“78条hash已存在”；索引没有解释 79/78 的口径。这属于**文档统计/证据完整性待澄清**，可能涉及是否把清单文件本身计入。Codex 应明确各自计数口径，并提供可核验计数的最小收据；**不必因此上传私有原始日志或公开企业信息**。未明前不宣称已经完成 79/79 逐条独立校验。

## 4. 十三项 Gate 最新判断及启动阶段逻辑

[PR #55](https://github.com/zhul-cloud/zhul-ai-skills/pull/55) 的13项状态仍有效，新增变化：
- **#03 从“仅有 Codex 口述需要独立核验”转为“当前 GitHub 文件 SHA 与 Codex 审计索引存在直接可复现不一致”**。这是一项实际 preflight 阻断，必须排查。
- **#02** 9/9 candidate SHA 在 Codex 端有现场自述与审计记录，但 ChatGPT 仍未取得 Mac 原始字节，核验级别不得写成“双端独立重算”。
- **#11** 79/78 统计差异待说明；原始文件仍在授权本地，无须把全部日志复制到 GitHub。
- **#09** A/B 的 Critical100% 规则范围仍为“候选测试前解释，负责人未确认”；
- **#10** VNX-05 A **建议** Critical Fail，正式历史 `not-assessed`，负责人未签署且两 Reviewer 原分歧应保留；
- **#12** Formal36 运行仍未获负责人单独授权。

**重要避免循环依赖**：Gate #01 的36条完整首答、#02/#03/#04 正式每格实际加载回执、#06 正式批次健康探针、#08 正式运行后的盲评输出、#11 Formal36 执行日志，本来只有在**授权启动及其相应执行步骤**后才可能产生。它们应作为“必须事先具备的可执行设计/锁定计划”和“获批后、相应步骤中的运行时必检”，**不应错误地要求在启动授权前就交付36条运行结果**。启动前真正必须证明的是固定原文件一致、配置/权限与评审方案可运行、负责人裁决/解释和明确授权；启动后一旦健康门禁失败须中止记录，不准用预热门禁自动放行。

## 5. 正式业务建议

**Formal36 execution: NO-GO。** 与 Codex 一致，但又新增 Gate #03 的**可复现 SHA 差异**；先由 Codex 核对冻结 participant cases 的精确字节/哈希和 79/78 数量口径，然后由负责人批准或拒绝以下三项（均不得代签）：

1. VNX-05 A 人工 Critical 裁决；
2. 在不事后修改预登记 rubric 的前提下，事前确认 Critical100% 适用 A/B 的解释；
3. 固定证据/运行成本/权限范围下，明确授权或拒绝 Formal36 6×2×3 正式测试。

授权前**不跑36次**。就算正式试验 Go，也**不等于 Phase3 Go**，更不等于通过全部真实 ERP/CRM/多渠道能力验收。不修改 PR #48/#50/#51/#52/#53/#54/#55、v0.2 或冻结资产；不合并 main。

## 6. 给下一轮 Codex 与 ChatGPT 的分工

- **Codex**：基于已知固定绝对路径独立重算 Participant Cases；出具双方 SHA 是否一致及统计口径勘误；报告仍保持负责人未签的原貌，不主动运行36次。
- **ChatGPT**：在看到新勘误的 GitHub 报告后复核 Gate #03，继续做三大能力业务评审与负责人决策建议。真正得到负责人书面批准后再按原版本对 Formal36 启动复核，不参与 Codex 模型运行或篡改评分。
