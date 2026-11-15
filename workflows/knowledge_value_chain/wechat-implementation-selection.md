# WeChat implementation selection · 首个开放能力实践（Draft）
[统一工具契约](native-tools.json) · [开放能力策略](../../docs/open-capability-strategy.md) · [固定上游复用研究](../../research/analyses/wechat-adopt-comparison-001.md)
 
Capability ID: wechat.article.capture. Existing input: short public HTTPS URL, opaque source ID, explicit host/network/scope/egress, private output. Existing output: source record v0.1.0 and partial text or blocked; same coverage/integrity and rights rules. No general dispatcher is implemented here.
 
| Implementation candidate | Strategy / revision | Execution status / evidence |
|---|---|---|
| ZHUL legacy parser | Build/Distill; preserved baseline at RKP branch | offline comparison only; no live fallback |
| ZHUL adapted reader | Adapt, PR #21 head 2691bd3d2c87e7d1a43e66b24f223c2b32cd7d99; upstream fixed 0d5b167239f135934dced0411b0fb887d35bf9be | current HTTP-200 path on candidate branch only; CI #1399 success at exact head, live extraction not-run |
| agent-wechat-reader standalone | Adopt candidate, upstream fixed 0d5b167239f135934dced0411b0fb887d35bf9be; MIT | offline upstream self-test reported by Codex, no live execution; default identity retry and redirects conflict with current policy; not eligible until reviewed compliant configuration or minimal upstream fix exists |
| wechat-article-pdf | Adopt/Adapt research candidate, e0457714c79ccecffec48c82b6a68b0d6a05c612 | partial review; executable/dependency/license/egress assessment pending, not eligible |
| Host native browser | host-provided route, not same Adapter record | manual observation only; not automatic substitute, separate permission/evidence/contract |
 
Selection: current candidate binding retained. External Git URL is provenance, not execution endpoint. Before tool-level adoption inspect exact entrypoint/args, upstream license/NOTICE, dependency lock/digest, review ability to disable retries, redirects, identity switching, arbitrary egress and writes. Require actual host enforcement and review. If unsupported, reject direct Adopt; consider minimal compliant Adapt rather than copying a broad downloader. No automatic download, install or execution. All switches explicit under new reviewed revision, same public/permission constraints, comparable fixtures, real eligible source, rollback evidence. Metadata/format expansion requires separate versioned contract. Do not reuse blocked RKP-001 as a retry target; latest real R4 blocked before body extraction; new authorized normal source test separate. No actual provider switch or new network call in this strategy PR.

## Adopt-first execution candidate (Draft)
[Implementation and runbook](wechat-adopt-first.md). Full unmodified online CLI is not eligible at either examined revision (retry/redirect conflicts). A fixed opt-in original-parser candidate uses exact local upstream bytes, existing transport and strict text parity. Default Adapt unchanged; no live invocation, actual upstream byte execution or independent security review in this development turn. Candidate is tool-level Adapt/component Adopt, not a complete online upstream adoption.
