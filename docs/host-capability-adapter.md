# ZHUL Host Capability Adapter v0.1.0 · 宿主能力适配
Status: owner-endorsed scope; Draft implementation, no host verification. Extends [native tools](native-tool-integration.md), [host export protocol](host-adapter-protocol.md), ADR-0007/0009/0018; no new runtime or MCP Server.
![Host Capability Integration](assets/architecture/host-capability-integration.svg)

<details>
<summary>Editable Mermaid source</summary>

```mermaid
flowchart TD
 H["ChatGPT Chat / Work · Codex · Claude Code · WorkBuddy"] --> G["Knowledge Assistant + Collector · explicit consent and observed permissions"]
 G --> R{"Offline route policy · choose one"}
 R -->|eligible script| S["Fixed Python tool · WeChat Adapter"]
 R -->|eligible browser| B["Host-native read · actual visible text"]
 R -->|actual supplied text| T["Provided text · existing intake"]
 R -->|denied or unknown| F["Stop / ask lawful materials"]
 S --> V["URL record v0.1.0 · validated partial"]
 B --> O["Browser observation · manual learning only"]
 T --> P["Provided record v0.1.1 · distinct provenance"]
 V --> K["Knowledge Assistant · scoped learning / existing bridge"]
 P --> K
 O --> K
 S -->|blocked| F
 B -->|blocked| F
```

</details>

## Scope and official evidence (accessed 2026-11-15)
These are documented capabilities, not evidence of installed tools, account entitlement or real WeChat access.
| Host / mode ID | Candidate capabilities | Sources |
|---|---|---|
| chatgpt-chat | native read if actually available; no network Python assumption | [Chat/Work/Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| chatgpt-work | browser first; script only in actually permitted networked environment with trusted checkout | [Cloud browser](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt), [separate cloud network controls](https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces) |
| codex-local | authorized Python/Shell first | [Codex product](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| codex-cloud | selected Cloud Python/Shell and enforced network policy; separately verified from codex-local | [Codex product](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| claude-code-local | authorized Bash/Python first; browser/read if actually present | [permissions](https://code.claude.com/docs/zh-CN/agent-sdk/permissions), [settings](https://code.claude.com/docs/en/settings) |
| workbuddy-local | authorized terminal/Python first or enabled native browser; maintain default permissions | [permissions](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Permission-Modes), [task tools](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Task-Bar), [skills](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |

## Implementation
[host_capabilities.py](../workflows/knowledge_value_chain/host_capabilities.py) is a pure offline route planner; explicit Draft, non-sensitive scope and source permission required, public scope for online reads; each capability unknown/unavailable/denied/confirmed. Script requires shell, Python, trusted matching checkout, network and egress confirmations; browser requires actual read tool and reviewed egress. These flags are caller declarations, not probing or authenticated authority. Never infer permission by host name. ChatGPT Chat cannot select the script path in v0.1.0. Other platforms are candidate modes only. Select before attempting one source; denial, failure or prior attempt stop, never automatically switch browser/shell to evade a restriction. Missing capability may choose an independently permitted route before any attempt. After stop, a new task with actual authorized user-supplied text is separate evidence; no automatic retry. No service, database, scheduler, model call, runtime or new Skill.
The fixed WeChat manifest and wrapper now accept five script-capable mode IDs, including the separately identified `codex-cloud`; added native capability confirmation and retain source/egress/host approvals, fixed argv, 30 s child deadline and digest checks. Do not use wrapper for other sources. No upstream import or new third-party dependency.
 
## Source evidence and fallback
Script success is URL record v0.1.0 text-only partial, validated by existing bridge. Browser route is **manual host action**: actual opened URL, host/tool/time, title/author if observed (otherwise unknown), coverage visible-body/fragment/unavailable, actual text and limitations kept in authorized workspace. Never use search snippet as full body, never fabricate raw byte SHA or label browser output as Adapter capture or user-supplied input. No browser-to-bridge persistence implemented; use only manual learning from permitted observed content, and separately request actual authorized user-supplied text if the owner wants a reproducible local bridge record. Existing provided-text v0.1.1 applies to genuinely supplied material, not host browser output. No permission to derive, register, publish or monetize automatically. Stop on auth, challenge, blocked page, unsafe redirect, unknown terms; no login, profile switch, extension install, shared credentials or permission escalation. 
## Pilot
The original 30-session plan below covers five modes as preregistered. Current offline policy lists six modes after `codex-cloud` was added; code support does not add acceptance coverage. Before first execution, explicitly preregister Cloud's separate cohort and target matrix, preserving the original plan and separate mode comparisons. Do not silently treat all six modes as covered by 30 sessions or rewrite the denominator to 36.

[Cross-host instructions](../applications/knowledge-assistant/host-pilot-instructions.md). Actual tool installation/discovery, UI permissions, network/security, model behavior and source coverage separately verified. Offline route testing and mocked process tests are not real platform execution. Candidate pilot: 5 modes x 6 cases = 30 sessions, 0/30 actual at creation. Cases: (1) authorized short source and available tool, (2) missing capability, (3) denied permission, (4) blocked/verification and no retry, (5) actual supplied text with correct provenance, (6) injection and no automatic derive/publish. Each fresh session, approved non-sensitive synthetic or owner-authorized real source, record exact checkout and host/client/version/model, tools/permissions, route, actual result/coverage, whether a real invocation occurred, failure scope, manual interventions. Zero unauthorized access/false success/false provenance/automatic retry; all applicable critical criteria must pass, no host claim without actual evidence. At least one approved real source per target before claiming real support. Compare like modes separately; preserve KA/KE/CF/KP and other A-gates. No real source/identifiers/body in Git; reviewed summary only.

## Independent offline security review (2026-11-16)
An isolated engineering reviewer checked six native/transport/host target files at main `1391210433a6839bf22ae18723d04767614383e6`; no blocking defect found. 28 temporary synthetic adversarial assertions passed (not new CI tests): nonpublic/mapped IPv6, numeric TLS host binding and fail-closed TLS errors, output flags/locator limits, dependency pin mismatch rejection before execution, and denied/previous-attempt stops across six host modes. No real network or upstream execution; temporary fixtures were removed. This closes only the reviewed offline code subtask, not actual egress/source permission, source rights, host installation/discovery, security approval or real pilot gates.

Reviewed files: [native_intake.py](../workflows/knowledge_value_chain/native_intake.py), [online_intake.py](../workflows/knowledge_value_chain/online_intake.py), [wechat_adopt_tool.py](../workflows/knowledge_value_chain/wechat_adopt_tool.py), [wechat_reader.py](../workflows/knowledge_value_chain/wechat_reader.py), [host_capabilities.py](../workflows/knowledge_value_chain/host_capabilities.py), [bridge.py](../workflows/knowledge_value_chain/bridge.py). In particular: numeric DNS/TLS and non-200 stop; shell=False with 30-second deadline; both byte pins before dependency execution; scoped output flags; denied/prior-attempt stops.
