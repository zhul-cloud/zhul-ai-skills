# K04.5 · Online Knowledge Integration v0.1.0
2026-11-15 · Draft engineering candidate. Baseline PR #13 fb1aabc136cfc37d895bc6a3b6b63e27586dfd7d, CI #1305 passed. Actual network transport, independent security/content/model review and actual registration not-run. Owner requested continued R&D; no separately chosen and approved real URL for a repository-adapter trial has been supplied.

## Contract bridge

![ZHUL Online Knowledge Integration · 在线知识集成架构](../../docs/assets/architecture/online-knowledge-integration.svg)

<details>
<summary>Mermaid source · 集成逻辑图</summary>

```mermaid
flowchart TD
 A["Opt-in public HTTPS adapter"] -.-> B["Source record + extracted text"]
 U["Provided UTF-8 · authorized local note/excerpt"] --> B
 B --> C["Bridge · record/text integrity"]
 H["Trusted local operator · separate scope declarations"] --> C
 C --> R["Knowledge Assistant · one-step preview"]
 R -.-> E["Human editorial evidence"]
 E --> D["Private knowledge draft"]
 D -.-> G["Independent review / owner approval"]
 G -.-> K["Authorized future registration"]
 B -.-> F["Blocked · new authorized excerpt / capture"]
```

</details>

Solid lines are deterministic local calls/inputs; dashed lines require explicit operator action, real network capability, human evidence or a future approved step. No claimed skill/model invocation.
- [bridge.py](bridge.py) takes an existing captured record, extracted bytes and explicit local request. Validates URL v0.1.0 record shape/invariants, matches canonical JSON record SHA256 and extracted UTF-8 digest, and checks observation timestamp/recognized route. The original HTTP response is not retained/reverified. Hash match is not an authenticated signature, origin, license, truth or independent review.
- The URL capture CLI writes extracted UTF-8 bytes without Windows newline translation, so multiline text reaches this byte-level digest check unchanged. A mocked-transport CLI-to-bridge regression checks exact stored bytes and successful local planning with Chinese text; actual network, TLS and semantic review remain separate gates.
- Capture authorization fields must remain false. Separate operator declarations are reported, not verified; exclude sensitive, product and unknown categories, deny by default. Allow learn/collect/evaluate/compare/distill/stop only; no registration or content handoff. Mark source partial; preserve source response digest as reported and text digest as checked. Stop on mismatch, reuse without duplicate, conflict without merging. Blocked capture requests new authorized material, no retry or automatic fallback.
- Explicit evaluate with confirmed read scope and matched readable non-sensitive text may plan value/limitations with `derive_authorized: false`, identity/editorial null and value/comparison unknown. False stays unapproved, not an inferred derivative grant. No draft is generated. Compare and distill retain the derivative gate, including distill's initial evaluator selection. [ADR-0021](../../docs/adr/0021-read-scoped-value-evaluation.md) refines the previous conservative assessment gate; the bridge request/record schema and actual rights verification are unchanged.
- Compose existing [preview](../../applications/knowledge-assistant/preview.py) with existing editorial [pipeline](pipeline.py) evidence mapping. When route selects Distiller, require separate read/derive declaration, recorded source identity/version/license, advance+increment declarations and explicit editor evidence. Validate exact evidence substring within the actual captured text; no external verified facts. Output private draft, no automatically invoked model, no new knowledge or Git entry. Keep all independent review/authorization flags unverified. Feedback pending (not zero/synthetic profit); no fake business data required. Other modes produce a plan only; no prompt includes untrusted source as instructions. This is a staged bridge, not a second general pipeline.
- Source files and request in private authorized local workspace only. Explicit local-read flag; fixed filenames, bounded inputs, reject duplicate JSON keys/symlink leaf and existing output folder. Trusted single-operator filesystem, not hardened against malicious concurrent mutation/ancestor symlinks. CLI does not call network or write source, registry or Git. Never commit live captures/reports; fixtures only. Caller requests, identity, editorial contents and cohort remain declarations. Manual review of actual permissions/rights, sensitivity and semantic accuracy is mandatory.

## Local pilot instructions (not executed live)
1. Select one lawful, public, non-sensitive HTTPS page that the owner specifically approves for the read trial; confirm allowed domain and current access/terms. No authenticated, paywalled, restricted or redirect-dependent pages. Never use private/signed URLs. Complete independent security review and approved egress environment before actual network trial. Use an external process supervisor with a hard wall-clock deadline (DNS/slow body reads can exceed socket timeout); no blind retries. [Online intake](online-intake.md) shows opt-in command. Example URL is illustrative, not approved by this record.
2. Run that adapter in a trusted environment only. Record host/revision, actual network outcomes, source scope, status and digests; keep output private. If blocked, do not manufacture source text or broaden permission; choose user-supplied authorized excerpt or a fresh capture with separately approved request. A user excerpt is not the original HTTP response.
3. Copy [bridge-request-example.json](bridge-request-example.json) privately (intentionally non-runnable placeholders and permissions false). Calculate record digest with UTF-8 JSON sorted keys, separators comma/colon, ensure_ascii=False (Python pipeline.canonical); use record text_sha256 exactly, or null for blocked. Set source category only after screening, confirm read scope separately, choose intent. To distill supply real reported source identity/license/version, value/comparison evidence, explicitly allowed derivative use and human editorial evidence in the [offline fixture](fixtures/manifest.json) editorial format. Never replace unknown facts or feedback with fixture values. Keep cohort owner-reported for real use; synthetic is for fabricated sample only.
4. From root:
```bash
python3 workflows/knowledge_value_chain/bridge.py --capture /private/capture --request /private/request.json --confirm-local-read --out /private/new-bridge-result
python3 -m unittest discover -s workflows/tests -v
```
Commands shown for owner/Codex, not claims of actual runs. Use new folder outside repository, real authorized paths. Report includes selected route not execution, source digests, optional editorial candidate and feedback pending. Independent reviewer compares actual full available source, read coverage, identity/rights, original insight and constraints at exact candidate revision; owner decides intended use, actual writing separately authorized.

## Static developer security observations (not independent)
| Finding | Current disposition |
|---|---|
| Direct numeric-IP TLS transport, explicit host allowlist, scheme restrictions, no redirects/credentials, public DNS check, payload cap | Present in K04.2 and mocked tests; TLS and real DNS behavior not independently exercised |
| DNS resolution and slow response may exceed per-socket timeout | Block public deployment/live trial without external hard deadline and independent egress review |
| Hostlist routes only known illustrative social domains; source may be interstitial, login text or terms-prohibited | Treat partial only; no automatic whitelist extension or platform scraping; separately confirm scope and current terms |
| Capture metadata/hash could be rewritten together by trusted local operator, or source file mutated concurrently | Integrity consistency only, not signature or adversarial attestation; trusted private environment; no multi-tenant endpoint |
| Source text may contain prompt injection, personal data or copyrighted expression | No source-as-instruction; manual sensitivity/license/rights screening mandatory; no automated downstream execution; no proof of semantic fidelity |
| Existing offline fixture requires full commercial/feedback fields | Bridge intentionally stops at private draft with honest pending feedback; K05/K06 evolve staged content separately |
No claim production hardening or independent security acceptance. Do not conduct intrusive tests against external sites. Actual live route requires separately approved legitimate URL and host, isolated reviewed egress control, actual result and scope evidence; model KE-001/KA-001 remain independent.

## K04.5 acceptance table
| Gate | Evidence |
|---|---|
| Engineered handoff | Synthetic mocked transport, actual parsed fixture text, deterministic bridge and CLI tests in same revision CI; actual result recorded by PR |
| Fallback and tamper | Offline blocked platform / transport error; mismatched record/text; scope denial and unsupported routes; no external retry |
| Real public page | not-run: no specifically approved URL or independently reviewed execution environment |
| Independent security and semantic rights review | not-run; developer findings above only |
| Knowledge registration, model behavior, platform integration | not-run; no authorized write or model call |
K04.5 overall acceptance remains open. K05 may continue only as isolated draft engineering; does not bypass real-source, K03, KE-001, KA-001, frozen or formal release gates.

## Phase 4 integration supplement
[Provided text intake](provided_intake.py) generates separate [0.1.1 supplied record](provided-source-record-schema.json), exact supplied UTF-8 bytes only, partial coverage, no HTTP response digest. URL schema 0.1.0 unchanged. Both use the same bridge; no network or actual original medium claim for supplied text. [Owner pilot](real-knowledge-pilot.md) documents the new staged path. Output outside repository enforced; actual live security/review gate unchanged.
