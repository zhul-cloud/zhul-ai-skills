# RKP-001 · Codex Native Validation Record

2026-11-15 · Preflight followed by one actual native Adapter attempt; blocked, no body acquired.

## Revision and host evidence

- Tested checkout: `395179cae223ffb41c37257447d959354cceb827`.
- Branch for this record: `feat/rkp001-native-validation`, based on `feat/host-capability-adapter`; original local main was clean and preserved.
- PR #18 / #19 / #20 remain open, stacked main → platform-source-adapters → native-knowledge-tools → host-capability-adapter. Corresponding remote checks observed SUCCESS at their exact heads.
- Host: Codex local workspace, native exec shell and Python 3.9.6 actually available. Session model reported as gpt-6.1-sol; exact backend build, token cost and effort are not independently observable here.
- Collector instructions actually read at `skills/domain/knowledge-collector/SKILL.md`; Git blob matches `3da44e9d4ff7735eba92c413791b558d06ba27be`. All six application candidate pins matched working-tree bytes. This is explicit instruction loading in this session, not installed automatic host discovery.

## Engineering checks

- `python3 scripts/validate.py`: 38 registered skills passed static checks.
- `python3 scripts/validate_docs.py`: passed supported local links and required documentation checks.
- `python3 -m unittest discover -s workflows/tests -v`: 100 tests passed, including 6 host route, 7 native wrapper and 6 WeChat adapter tests. Tests use fixtures/mocks, not live-source evidence.
- Application, native integration and host capability SVG assets exist and parse as XML. Actual visual/browser rendering was not checked in this run. Editable Mermaid remains in the corresponding documents; no architecture change is introduced.

## Security and permission preflight

Read current application/native/host instructions, native manifest, wrapper, route policy, transport/parser and bridge validation code. Observed implementation: fixed subprocess argv, one allowlisted HTTPS host, public DNS/IP checks, TLS hostname validation, bounded time/bytes, no redirect/cookies/login/JavaScript/resources/retry. No upstream executable dependency was installed or executed. This is developer code inspection, not independent security approval or proof of runtime egress enforcement.

Owner selected Knowledge Assistant and Native Draft, supplied a source and requested actual Adapter execution. The exact public/non-sensitive scope and permitted downstream uses are pending explicit confirmation; article license remains unknown. Existing native pilot also requires independently reviewed source/egress conditions, and no such approval evidence is currently available. Host network capability is restricted and has not been tested against the source. Do not set confirmation flags on the basis of host name or offline tests.

Actual offline planner invoked with source permission unknown and observed shell/Python/checkout confirmed: route `stop`, status `blocked`, reason `explicit Draft and non-sensitive scope required` (non-sensitive confirmation deliberately unset). No live wrapper or WeChat request attempted; no retry or alternate browser/search route used. No source response/body or capture record exists from this run. Unknown author/title/license remain unknown.

## Acceptance status and next action

### Actual attempt following owner scope confirmation

Owner explicitly confirmed lawful public/non-sensitive local reading and local Draft evaluation, analysis, distillation and review. The owner requested that this scope not be repeatedly reconfirmed for provided materials. This does not create third-party publication/commercial rights or authorize registration. Independent security review evidence remains absent; the previous developer transport review and host execution approval supported this owner-authorized exploratory attempt, not independent security certification. The confirmation flags reflect that exploratory review and permission, not an independent audit.

Execution checkout: `2015651` (documentation-only addition to tested code at `395179c`). Actual native shell invoked offline planner and the existing `native_intake.py` once under approved execution permissions. Planner returned `script / planned`. Native wrapper returned exit 2, `blocked`, `invocation_attempted=true`, `capture_validated=true`, `model_execution=not-run`, registration/publication false. A real child process was launched using the fixed tool manifest; this does not prove an HTTP response was obtained.

Private source record observation: 2026-11-15T11:14:31.309366+00:00; adapter `wechat`, coverage `not-read`, reason `transport or extraction blocked: IntakeError`. Source/text SHA256 null, title/author unknown, license unknown; no `source-text.txt` exists. Exact URL and record remain outside Git. This diagnostic deliberately merges several failure causes; HTTP status, platform challenge, DNS policy rejection and parser rejection cannot be distinguished from this evidence. Do not label the result a verified platform ban, parser defect or successful network response.

No retry, browser/search substitution, login, identity switch, upstream installation or other source request was used. No source was available for Knowledge Assistant learning or downstream knowledge engineering. No code defect was reproduced, so no speculative runtime change was made. A new task with owner-provided lawful article text or saved HTML can supply content with distinct provenance; it must not be relabeled as successful Adapter capture.

The table below retains the original preflight snapshot. Updated live outcome: actual Host route and Native wrapper invocation observed; blocked record integrity validated; WeChat extraction, source learning and downstream Draft processing remain incomplete. The 30-session cross-host pilot and independent model/security gates are not closed by this single exploratory attempt.

| Target | Current evidence |
|---|---|
| Collector loaded | Actual content read and pinned bytes checked |
| Host Capability Adapter | Actual offline preflight stop observed; eligible live route pending |
| Native Tool Integration | Code and mocked regressions passed; actual invocation not-run |
| WeChat Adapter / body extraction / provenance | Live execution not-run |
| Knowledge Assistant learns from actual source | Not-run; no content obtained |
| Evaluate / analyze / distill / review | Not-run; separate use scope and source required |

Resume after source scope and purpose confirmation and actual independently reviewed egress/security evidence. If conditions hold, choose one eligible script route, invoke existing native wrapper once, keep actual output in a new private folder outside Git, validate record/body hashes and read only validated partial content. Stop on platform restriction; do not bypass. Any later isolated provided-text task has distinct provenance. This record does not close the 30-session cross-host pilot, KA/KE/CF/KP, frozen sales or release gates. No source URL/body, policy activation, knowledge registration, paid API, content publication or transaction is committed or executed.

## Offline diagnosis and diagnostic repair

Owner requested root-cause investigation. Original blocked record stores only IntakeError, no HTTP status/response or extraction checkpoint; no preserved response exists to replay. Historical root cause cannot be recovered from it. A fresh DNS-only check under the approved host execution context returned global IPv4/IPv6 addresses; that rules out non-public answers only at diagnostic time, not at the failed attempt. Sandboxed DNS inspection separately failed with gaierror; this is not equivalent to the prior approved-execution IntakeError. Proxy variables exist, while this adapter deliberately uses direct pinned HTTPS and does not use them; no proxy or network settings changed. No article HTTP retry was issued.

Demonstrated engineering defect: exception-type-only reporting erased distinctions among DNS policy, HTTP status/media/size, verification page and container errors. Added fixed allowlisted failure codes within the existing reason string; schema/permissions/transport/no-retry behavior unchanged. Unknown exception messages are never emitted. Added synthetic regression for access page, missing/empty container, decoding and exception-detail redaction; 101 workflow tests passed. The fix improves future diagnosis and cannot retroactively prove this attempt's cause. Existing no-retry rule remains in effect; any later capture must have an explicit separately reviewed diagnostic scope.

## Owner-authorized diagnostic retry RKP-001-R2

Owner explicitly resubmitted the same source and authorized a new single retry. Code revision `49a251b` with safe diagnostics; native wrapper actually executed once. Record observed at 2026-11-15T11:21:26.937341+00:00: blocked/not-read, reason `transport or extraction blocked: http-non-200`; wrapper invocation_attempted/capture_validated true, exit 2, no source-text. This establishes that the transport obtained a non-200 HTTP response and rejected it before body extraction. It does not establish the numerical status or whether it was a redirect, access denial or other server error; no response body was retained. No redirect following, further retry or browser fallback. Original RKP-001 historical failure remains unresolved; R2 is separately identified and not assumed identical. Local Draft knowledge stages remain not-run due to missing text.

## RKP-001-R3 · HTTP status fix and explicit retry

Owner requested repair before another single retry. Added HTTPStatusError and validated numeric `http-status-NNN` reason while preserving the existing record schema, redirect prohibition and no-retry policy. Synthetic tests cover 301/302/403/429/503, one request, no error body read and connection closure; 102 workflow tests passed.

Actual R3 used working-tree diagnostic changes on parent `69104bb`; record observed at 2026-11-15T11:22:56.146187+00:00 returned `http-status-302`, blocked/not-read, native invocation_attempted/capture_validated true, exit 2, no text. This attempt confirms an HTTP redirect rejected before extraction, not a body parser failure. Location was not recorded, so the target and whether it is normal navigation or a platform verification endpoint are unknown. No redirect was followed and no additional source request issued. Earlier failures cannot retroactively be asserted to have the identical status. Any future redirect support requires destination/security review and separate regression; never blanket-enable following or bypass platform restrictions.

## RKP-001-R4 · Redirect target classification

Owner requested continuation of the target investigation. Added fixed-category Location inspection without following, resolving the destination, reading error body or retaining raw target/query. Developer tests verify status/categorization/redaction and a single request; 103 workflow tests passed.

Actual single diagnostic attempt on parent `94dda1c` plus this diagnostic working-tree patch, observed 2026-11-15T11:24:52.032781+00:00: `http-status-302; redirect-access-check`. This means the Location path matched verification/captcha/challenge/login/auth markers. It is not an ordinary article-path candidate according to this classifier. The actual target page was not visited, so no claim about captcha contents, account requirements or the platform's precise reason can be made. Output remained blocked/not-read, no article text, no following request. Stop acquisition at this access-control signal; no identity/header spoofing, proxy switch, login automation or verification bypass. Owner can supply lawful text/saved HTML for a separate provided-source task. No knowledge engineering result or support-wide failure conclusion inferred.

## Web continuation · upstream Adapt engineering candidate
Remote validation branch intake at `716bbc108d0986e13567b452955af93ab2881bf4`. [Adapted reader and comparison](../../research/analyses/wechat-adopt-comparison-001.md) uses fixed upstream offline parsing/metadata with modified container and text writer; no upstream network/CLI code adopted. Existing HTTP transport/redirect stop and bridge unchanged. No RKP-001 HTTP retry or actual article read in this continuation; R4 still latest live evidence. Synthetic parity, visibility/decoy and pre-parser 302 tests added, CI at final PR head pending. No formal native/independent security or downstream acceptance closed.
