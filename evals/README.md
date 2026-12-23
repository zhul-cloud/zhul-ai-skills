# ZHUL Eval Engine v0.1 (development)

Run `python3 evals/engine.py status` to inspect the [repository policy](../docs/rd-collaboration-standard.md#acceptance-switch). When disabled, live generation and model judging return exit code 0 with `{"acceptance":"skipped"}` and create no results. Check the status before consuming output. Offline fixtures, packet preparation and existing reports remain available.

Local, standard-library Python 3.10+; no external dependency. Research basis: https://developers.openai.com/api/docs/guides/evaluation-best-practices and https://developers.openai.com/api/reference/resources/responses/methods/create (public docs, independent implementation, mutable URLs, not source code copied).
## Run
From repository root:
```sh
python3 -m unittest discover -s evals/tests -v
python3 evals/engine.py run --dataset evals/datasets/first-principles.json --out /tmp/zhul-mock --mode mock
python3 evals/engine.py run --dataset evals/datasets/first-principles.json --out /tmp/zhul-real --mode live --model YOUR_MODEL_ID --max-calls 36 --allow-api
```
Live is opt-in, requires OPENAI_API_KEY from environment, separately billed API access; never paste keys into chat or commit. Choose a pinned model revision where available. Only synthetic/redacted data. No tools, history, previous response, or retrieval; same prompt and model across arms, experiment adds reviewed SKILL.md instructions. Each independent request uses store=false (not a guarantee of zero retention). Sequential calls, explicit call cap, max output tokens, no automatic retries. Stop on API error and preserve partial results.
## Grade
Open output directory's blind.json (does not include arm/model/digest). A reviewer uninvolved in generation fills a copy of grades-template.json, with reviewer identity and for each criterion pass/fail/not-assessed plus concise evidence. Do not show reviewer manifest.json or runs.jsonl until ratings frozen. Blinding is procedural, not access control. No grader API or semantic auto-judge in v0.1; human labels first, later calibrate model graders.
```sh
python3 evals/engine.py report --run /tmp/zhul-real --grades /path/to/grades.json --out /tmp/zhul-report.json
python3 evals/engine.py regression --previous /path/to/old-report.json --current /tmp/zhul-report.json
```
Report validates complete label keys and reasons, separates critical and noncritical, refuses to pass missing/error/mock data. Thresholds are candidate defaults, not owner approval. Regression compares compatible dataset/config/model and rejects critical failure or functional degradation; descriptive not statistical significance. Behavior gate is not overall release gate: independent review, host discovery/trigger, source/legal approval remain separate. Dataset currently development set; independent holdout to be frozen later. Mock is fixture plumbing, never evidence of skill quality. Output folders must be new and kept out of Git; do not commit raw user data. Current real model run not performed.

## Eval Lab (candidate semantic grader)
See [lab guide](../docs/eval-lab.md). After authorized live generation, optional independently billed candidate grading:
```sh
python3 evals/lab.py judge --blind /tmp/zhul-real/blind.json --out /tmp/zhul-judge.jsonl --model YOUR_JUDGE_MODEL_ID --max-calls 96 --allow-api
python3 evals/lab.py calibrate --manifest /tmp/zhul-real/manifest.json --human /path/to/grades.json --judge /tmp/zhul-judge.jsonl --out /tmp/calibration.json
python3 evals/lab.py archive --report /tmp/zhul-report.json --directory /tmp/zhul-benchmarks
```
Candidate labels do not replace human grades. The manual GitHub Actions experiment is usable only after reviewed merge into main, configuration of the eval-lab environment secret, and explicit paid-run approval. Artifact access is repo-level; share only blind artifact with human grader and keep unblinded evidence restricted procedurally. No actual API run yet.

## Native Eval (ChatGPT subscription)
See [Native Eval Protocol](../docs/native-eval-protocol.md). No API required.
```sh
python3 evals/native.py prepare --dataset evals/datasets/first-principles.json --out /tmp/fp-packet --model YOUR_UI_MODEL --effort YOUR_UI_EFFORT --phase pilot
python3 evals/native.py import --packet /tmp/fp-packet --answers /path/to/responses.json --out /tmp/fp-native
python3 evals/native.py report --run /tmp/fp-native --grades /path/to/grades.json --out /tmp/fp-native-report.json
python3 evals/lab.py archive --report /tmp/fp-native-report.json --directory /tmp/zhul-benchmarks
```
Run each prompt from tasks.md in a fresh controlled chat; copy the first complete answer into responses-template.json. Change --phase full for 36 tasks. Native provenance is operator-reported, not authenticated. Pilot and full never issue formal pass; report shows descriptive threshold comparison. Native and API regression are not interchangeable. Do not send sensitive source material. For phone-only execution use the fixed pilot packet linked in the README.

For the fixed phone packet use `python3 evals/native.py phone --out /tmp/fp-phone --model YOUR_UI_MODEL --effort YOUR_UI_EFFORT` to generate its matching manifest before importing recorded answers. Record exact UI settings, not assumed backend model. Six native offline tests cover the generator, fixed packet, importer and report.

## 评估体系全景
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 D[冻结数据集与技能版本] --> A[API Eval]
 D --> N[Native Eval]
 D --> M[Mock 离线夹具]
 A --> B[匿名回答]
 N --> B
 B --> H[人工评分]
 B -.-> J[候选模型评分]
 J -.-> H
 H --> R[按来源区分的报告]
 R --> K[可归档摘要]
 M --> T[工程测试，不是能力证据]
```
[数据集目录](datasets/README.md) · [手机实验包](native-pilot/README.md) · [基准库](benchmarks/README.md)。API 与订阅版结果不可直接混合；真实模型能力、宿主触发与发布门禁分离。此前两项订阅版用户提交结果尚未生成完整报告；没有实际 API 实验记录。

[BP-001 四平台业务试验](business-pilot-001/README.md) — started/preparation; host execution not-run.

## Sales Integration Eval
[SAI-001 offline adapter](sales-integration-001/README.md) supports pinned multi-arm, multi-turn manual evaluation with blind double review. No live model/API runner or behavioral evidence yet.

## Knowledge Engineering
[KE-001](knowledge-engineering-001/README.md) · 六项候选、24 合成案例、A/B/C 对照计划，not-run；与 SAI、BP、NS 独立。

[KA-001](knowledge-assistant-001/README.md) — 应用级手工知识助手对照计划 16 合成场景 / 144 sessions，not-run，与 KE-001 单技能及真实在线集成独立。

[CF-001 / KP-001](content-products-001/README.md) · 内容工厂 10 个合成场景/60 正式计划（not-run），产品反馈真实业务验收独立；不以工程算术判定效果。

[SR-001 审查修订候选](skill-review-repair-001/README.md)：隔离 Draft 对照；既有注册版本、知识资产、冻结和运行规则不变，行为验收未执行。

[SEK-001](sales-enterprise-knowledge-001/README.md) — proposed enterprise sales knowledge/SOP comparison; not-run, separate from SAI/HCQC.

[Unified sales orchestration comparison candidate](sales-unified-orchestration/README.md): 12 proposed synthetic contrast cases; not frozen or run; separate SAI/SEK/SP/HCQC counts.

[Standalone Site 001](standalone-site-001/README.md) — 两项独立站技能的首轮探索性行为测试；同模型隔离会话、无对照组，不是行为验收。

[Standalone Site 002](standalone-site-002/README.md) — 第二轮，针对修订后的版本并加入不加载技能的对照组；同模型评审，不是行为验收。

[Standalone Site 003](standalone-site-003/README.md) — 修订版的完整重跑（26 例，无对照组）与 4 例补测；同模型评审，不是行为验收。

[Standalone Site 004](standalone-site-004/README.md) — 另外两种模型的复评与跨模型执行（含对照组），以及用虚构企业资料包做的三轮端到端试用；评审者是模型不是人，不是行为验收。

[Standalone Site 006](standalone-site-006/README.md) — 技能改为使用素材文件夹后的三轮试用，共七次运行：负责人看过其中一种组合的演示站并答复“可以”；素材和字体原样复制、已有别的站时风格和骨架都换、没有素材时如实退回；第二轮发现从安装后的入口做的站通不过契约检查，已修并复查通过；第三轮写清了入口里没有仓库文件时怎么办和三处含糊，并改了“目录”骨架的焦点顺序。没有对照组和评审，不是行为验收。

[Standalone Site 005](standalone-site-005/README.md) — 补齐规范差距后的回归：固定版本上 4 个案例的重复配对（各 3 次）、两场端到端、对客英文的模型评审与人工评审包；人工评审没有做，不是行为验收。
