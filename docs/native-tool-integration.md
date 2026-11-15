# Native Tool Integration v0.1.0 · 原生工具集成
Draft, owner approved native-first development; not release or live source permission. [ADR-0018](adr/0018-native-knowledge-tools.md).
![Native knowledge tool integration](assets/architecture/native-knowledge-tool-integration.svg)
<details>
<summary>Editable Mermaid source</summary>

```mermaid
flowchart TD
 U["User · URL + explicit choice"] --> H["Native host · Codex local shell"]
 H --> A["Knowledge Assistant + Collector · intent and scope"]
 A --> G{"Actual host/source permission + reviewed egress"}
 G -->|approved| N["native_intake.py · fixed invocation"]
 N --> W["WeChat Adapter · bounded HTTPS"]
 W --> V["Private URL record + text · digest validation"]
 V --> P["Learning plan · host reasoning separate"]
 G -->|denied| F["Stop / authorized supplied text"]
 W -->|blocked| F
 V -->|invalid| F
```

</details>

## Contract
[Tool manifest](../workflows/knowledge_value_chain/native-tools.json) is an exact allowlist, not dynamic dispatch or a second Skill registry. ID wechat.article.capture, version 0.1.0 Draft. [Native entrypoint](../workflows/knowledge_value_chain/native_intake.py) accepts a single approved short link, opaque source ID, new private capture folder outside Git, codex-local host declaration and separate Draft/network/public/non-sensitive/egress confirmations. It validates the fixed manifest, calls the existing Python script via fixed argv (no shell expansion), waits at most 30 seconds for that child, validates record identity/status/text digest and returns compact JSON with a learning plan if partial success. No model call, new registry entry, credential or persistent service. Existing DNS/TLS/size limits remain; host must enforce real sandbox/egress, and declarations do not authenticate approvals. No third-party executable dependency. Existing manual MVP and six candidate pins unchanged.

Output: blocked (preflight or valid blocked capture), execution-failed (timeout/invalid or missing output), partial (validated text record only). invocation_attempted indicates attempted process launch, not evidence of network success. capture_validated is structural integrity, not verification of original response, complete article, rights or source accuracy. A private directory may remain after failure: do not consume incomplete output, retry automatically, switch browser identity, use an alternate route to evade access limits or commit artifacts. No downstream inference or publishing is automatic. Other platforms and ChatGPT tool wiring unsupported in this candidate.
 
## Host usage and validation
Use [native instructions](../applications/knowledge-assistant/native-pilot-instructions.md) only with explicit pilot consent and trusted checkout. Run relevant tests: `python3 -m unittest discover -s workflows/tests -v`; `python3 scripts/validate_docs.py`; then use the runbook in actual Codex after independent security/egress approval. Record exact HEAD, host/model/settings, actual tool call/result, scopes, coverage, and no-retry evidence privately. Only reviewed non-sensitive summary enters Git. Synthetic mocked process and offline denied CLI are engineering tests, not a real host/model trial. K03, K04.5, KE/KA/CF/KP, frozen assets and release gates remain open.

## Cross-host extension (Draft)
[Host Capability Adapter](host-capability-adapter.md) extends the single tool's host declaration to codex-local, claude-code-local, workbuddy-local and chatgpt-work, with additional --confirm-native-capabilities required. Prior Codex-only text records the initial design. ChatGPT Chat remains manual browser/provided-text only; no general dispatcher, no verified host claims. See updated [native instructions](../applications/knowledge-assistant/native-pilot-instructions.md).

## Explicit WeChat implementation candidate (Draft)
The fixed manifest and wrapper permit the default zhul-adapt or opt-in upstream-tool-candidate; see [Adopt-first runbook](../workflows/knowledge_value_chain/wechat-adopt-first.md). This is not a general dispatcher; candidate requires a reviewed local pinned script, comparison checks and explicit selection before request. No upstream network CLI or fallback. Actual independent review and eligible live trial remain open.
