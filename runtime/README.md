# ZHUL Runtime reference v0.1
Python standard library, deterministic intent-to-plan compiler. No API, execution, installation, secret access or tool calls. Run from repository root:
```sh
python3 runtime/planner.py --intent diagnose-and-redesign --allow-draft
python3 -m unittest discover -s runtime/tests -v
```
Default blocks unverified skills. --allow-draft is only for sandbox evaluation. direct emits no skill. Output includes status, ordered steps, exact version and SHA-256, stop policy; no model invocation. Caller must actually implement envelope validation, host loading, step state, privacy and authorization checks before production use. Schema v1 registry and dependency-free Core skills only. See docs/skill-runtime-protocol.md and docs/skill-composition-protocol.md.

## 运行架构
```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Arial, sans-serif","background":"#F6F8FF","primaryColor":"#EAF0FF","primaryTextColor":"#17233E","primaryBorderColor":"#2455D6","lineColor":"#6376C9","secondaryColor":"#F1ECFF","tertiaryColor":"#E8F8F5","clusterBkg":"#F6F8FF","clusterBorder":"#D5DDF5","edgeLabelBackground":"#FFFFFF"}}}%%
flowchart TD
 A[调用方已分类意图] --> R[确定性路由]
 R --> D[直接任务或单技能或组合]
 D --> V[注册表版本状态及路径检查]
 V --> P[有序计划与摘要]
 P -.-> H[宿主执行：未实现]
 H -.-> C[上下文交接与停止：协议]
```
[核心能力与路由](../skills/core/README.md) · [Runtime 协议](../docs/skill-runtime-protocol.md) · [Composition 协议](../docs/skill-composition-protocol.md) · [组合注册表](../registry/compositions.json)。Domain/Enterprise 执行、自然语言自动分类、工具授权、状态机均未实现；三步上限为计划编译约束。

## Sales knowledge selection reference (Draft)
[sales_knowledge_plan.py](sales_knowledge_plan.py) filters caller-supplied resource metadata only for the isolated [enterprise sales pilot](../applications/sales-assistant/enterprise-knowledge-integration.md); no authorization, file loading, routing execution or production binding.

[Context handoff reference](sales_context_handoff.py): synthetic-only supplied packet filtering, not authenticated host or production. See [contract](../applications/sales-assistant/customer-context-handoff.md).

[Sales integrated preflight](sales_integration_preflight.py): synthetic-only chain of context checker and planner with explicit requested kinds; no source retrieval, model, tool, or action. [Combined checkpoint](../applications/sales-assistant/integration-candidate-checkpoint.md).

[Unified sales orchestration](sales_unified_orchestration.py): synthetic plan and receipt-shape reference only, reuses existing preflight; no model classification, executed skills, persistence or semantic HCQC. [Candidate contract](../applications/sales-assistant/unified-orchestration-pilot.md).

[Sales execution packet](sales_execution_packet.py): caller-supplied synthetic-only exact asset bytes to a manual host packet; output shape and association, not execution or semantic/authorization proof. [Contract](../applications/sales-assistant/execution-packet-pilot.md).
