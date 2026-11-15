# RKP-001 · Codex Native Validation Record

2026-11-15 · Preflight only; actual source acquisition not attempted.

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

| Target | Current evidence |
|---|---|
| Collector loaded | Actual content read and pinned bytes checked |
| Host Capability Adapter | Actual offline preflight stop observed; eligible live route pending |
| Native Tool Integration | Code and mocked regressions passed; actual invocation not-run |
| WeChat Adapter / body extraction / provenance | Live execution not-run |
| Knowledge Assistant learns from actual source | Not-run; no content obtained |
| Evaluate / analyze / distill / review | Not-run; separate use scope and source required |

Resume after source scope and purpose confirmation and actual independently reviewed egress/security evidence. If conditions hold, choose one eligible script route, invoke existing native wrapper once, keep actual output in a new private folder outside Git, validate record/body hashes and read only validated partial content. Stop on platform restriction; do not bypass. Any later isolated provided-text task has distinct provenance. This record does not close the 30-session cross-host pilot, KA/KE/CF/KP, frozen sales or release gates. No source URL/body, policy activation, knowledge registration, paid API, content publication or transaction is committed or executed.
