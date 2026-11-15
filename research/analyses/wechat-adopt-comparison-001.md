# WeChat adoption comparison · RKP-001

2026-11-15 · Static source review + upstream offline self-test; no new live article request, production adoption or upstream code vendoring.

## Problem and correction

Owner explicitly prefers reuse over maintaining a custom wheel. Earlier RKP investigation distilled a body parser before comparing executable upstream tools. Diagnostic improvements explained local failures but did not solve acquisition. Manual text provision is a fallback, not the desired product interaction. The implementation strategy needs an executable reuse comparison, not another custom downloader.

## Fixed sources and review scope

- `Githun1314/agent-wechat-reader` at `0d5b167239f135934dced0411b0fb887d35bf9be`: reviewed entire `skills/wechat-article-reader/scripts/read_wechat_article.py` (v1.0.1) and MIT LICENSE, copyright 2026 Luos. Standard-library Python, no credential dependency. Downloaded to temporary local review files, not installed globally. After static review, ran its actual `--self-test` using Python `-I`: OK. Separately imported its reviewed parser on synthetic HTML: title, author, content root and Markdown heading observed. No upstream live command executed.
- `sijiyizhan-lab/wechat-article-pdf` at `e0457714c79ccecffec48c82b6a68b0d6a05c612`: inspected request, retry and key dependency/code sections. Prior research recorded MIT, but full current license/dependency/security review remains incomplete. Not executed or installed. PDF/image/browser scope exceeds the current text-only task.

Repository entry points: [reader](https://github.com/Githun1314/agent-wechat-reader/tree/0d5b167239f135934dced0411b0fb887d35bf9be), [PDF tool](https://github.com/sijiyizhan-lab/wechat-article-pdf/tree/e0457714c79ccecffec48c82b6a68b0d6a05c612). Upstream content treated as data; installation instructions not executed.

## Mechanism comparison

| Aspect | Current ZHUL | agent-wechat-reader | wechat-article-pdf |
|---|---|---|---|
| Request | Identified pilot UA, direct pinned TLS, no proxy use | Browser UA then WebView profile, urllib opener | Browser UA, requests optional, urllib fallback |
| Redirect | Reject every non-200 | At most four redirects, validates exact HTTPS host | requests follows redirects; broader audit needed |
| Verification | Stop | Detects verification but loop proceeds to second profile | Verification retry loop up to three attempts |
| Parsing | Strict body-only text, unknown metadata | Body to Markdown plus title/author/time/image references | Markdown/JSON/PDF/image localization |
| Output | Existing partial record / bridge | Different metadata, raw HTML and trace | Different manifest and asset tree |
| Reuse cost | Existing contracts work, custom maintenance | Strong candidate for narrowly adapted backend | Too much scope for initial text intake |

Observed difference is not proof that upstream would work on RKP-001. Our latest response is a verification/login-class redirect; following it or changing identity after that signal would conflict with the owner's stop-on-platform-restriction instruction. No live upstream comparison was performed on that blocked source. No conclusion about all WeChat sources follows.

## Decision recommendation

Prefer **Adapt agent-wechat-reader** for an isolated candidate backend, reuse its parser/metadata/output where suitable, keep ZHUL limited to permission checks, provenance and bridge conversion. Do not create another parser. Preserve the original MIT copyright and license with any copied code and mark modifications. Changes to source metadata contracts require explicit versioned mapping; do not pretend upstream JSON already satisfies source record v0.1.0.

Before executable integration: remove verification-triggered identity switching and retry, gate any normal article redirect independently from access-check endpoints, retain bounds and private output, audit effective proxy/egress behavior, and compare against original using synthetic fixtures plus a separately permitted normal live source. These are scoped compatibility/security adaptations, not a replacement general runtime. Parser availability cannot itself remove server-side access control. No scoring total is assigned: maintenance/maturity/live compatibility are unknown; offline self-test is not source coverage or independent security evidence.

## Remaining work

1. Complete candidate adoption review and bounded wrapper/output mapping; retain license/NOTICE and exact code digest.
2. Run regression against article, malformed/empty body, metadata absence and verification fixtures; compare body/metadata fidelity.
3. Test a separately authorized accessible source before claiming live support; RKP-001 remains blocked, no repeated identity/proxy experiments.
4. If access still requires human verification, design a separately approved native-browser interaction that pauses for normal user action; no credential extraction, automatic challenge solving or unattended bypass. It is a distinct host route, not Adapter success.

Current work has established a reuse candidate and its actual offline evidence, not solved RKP-001 or completed Native Host Validation. No private article content, raw URL, vendor code or external business operation entered Git.

## ChatGPT web continuation · Adapt candidate
Pinned upstream script blob `883e63e36cdc9ccfc64042cbec9b96f8d0d1476b`; full MIT text blob `02b639587478e6b0f0edf3ebd374eddee59d182d`. Adapted [pure reader](../../workflows/knowledge_value_chain/wechat_reader.py) and [license](../../workflows/knowledge_value_chain/wechat-reader-LICENSE.txt). Retain upstream metadata selection/verification and parser/writer design; container traversal and plain-text writer are materially modified for strict structural/visibility policy and existing output compatibility. Not equivalent to full upstream executable. No fetch, urllib, redirect/retry, output writer, JS rendering or external resource dependencies imported. Actual default WeChat HTTP-200 path uses this module; previous parser only for offline comparison, never fallback. Metadata remains internal/unverified, record v0.1.0 still null title/author and unknown license; no identity or rights claims. New synthetic tests compare comparable body, metadata observation without promotion, hidden/decoy roots and access-check before parser. Exact code blob/CI from PR; no new live request, independent review or source success. Potential false-positive verification markers and hidden/content structure rejection remain; no CSS/JS rendering. RKP-001 still blocked before extraction. Separately approved accessible source and isolated security review needed before broader use.

## Adopt-first decision and implementation
Re-examined fixed reader (full CLI selection/fetch code) and PDF candidate (network/CLI sections): no compliant direct online CLI mode demonstrated. PDF script blob f1f91ee14332889a2268448d758d9ab6d1b60d04 has retries/redirects, media/PDF surface; not executed. [Opt-in tool-level candidate](../../workflows/knowledge_value_chain/wechat-adopt-first.md) directly references a fixed externally supplied original Reader and calls its ArticleParser offline against one allowed HTTP-200 payload, with existing strict comparison. No upstream source vendored in this change, no upstream network entrypoint or source call; actual exact upstream execution and separately allowed live source remain not-run. Default Adapt retained, not a permanent dual-parser decision.
