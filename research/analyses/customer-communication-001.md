# Customer Communication Migration 001
Date: 2026-11-15. Decision: Distill / independent rewrite; Draft only.
## Fixed sources
| Legacy source | Blob |
|---|---|
| [烛龙解读客户](https://github.com/zhul-cloud/zhul-skills/blob/85abb65440d19eb33ad396e00c36569f02ea5b99/03-%E6%B2%9F%E9%80%9A/%E7%83%9B%E9%BE%99%E8%A7%A3%E8%AF%BB%E5%AE%A2%E6%88%B7/SKILL.md) | a94acc4723985a13f6bd0c08863fd45e1b7886b6 |
| [烛龙英文回复](https://github.com/zhul-cloud/zhul-skills/blob/85abb65440d19eb33ad396e00c36569f02ea5b99/03-%E6%B2%9F%E9%80%9A/%E7%83%9B%E9%BE%99%E8%8B%B1%E6%96%87%E5%9B%9E%E5%A4%8D/SKILL.md) | 68952a092d3abf63e387e0cc5587faea2074e707 |
Upstream repository LICENSE at same revision: [Apache-2.0](https://github.com/zhul-cloud/zhul-skills/blob/85abb65440d19eb33ad396e00c36569f02ea5b99/LICENSE), blob 261eeb9e9f8b2b0d119366dda99c6fd7d35c64. Source text inspected; source repository unchanged. New skills independently restate functional methods, not copy legacy prose/examples or executable code. Upstream license does not set the new repository license. Final copyright/NOTICE and distribution clearance remain required before release.
## Observations and changes
Legacy customer interpretation had five stages: literal translation, intent/tone/business analysis, reply strategy, Chinese draft and English rewrite. English reply separately confirmed intent, produced English and optional alternatives. Their English-writing responsibilities overlap. Old role was industrial trade and users with limited English.
Keep original business value, split analysis/strategy from language writing; use general B2B Domain with industrial examples, not hard-coded enterprise policy. Replace certainty about hidden motives with evidence-backed hypotheses. Replace compulsory five-module output with four analysis modules and optional English handoff; allow direct translation. Replace automatic ambiguity resolution with material-condition clarification; preserve exact facts and conditional commitments; no manipulative urgency. Keep channel-specific professional writing.
## Naming and interaction
| Old | Recommended branded display | Engineering ID |
|---|---|---|
| 烛龙解读客户 | 烛龙客户解读 / ZHUL Customer Message Analysis | customer-message-analysis |
| 烛龙英文回复 | 烛龙英文回复 / ZHUL Business English Reply | business-english-reply |
Display names are documentation only; neither a new registered Application nor a host alias. No hard dependency; conceptual handoff is manually initiated. User who wants complete analysis plus English may request both; one who knows desired content may use writing alone.
## Evidence and gate
16 preregistered synthetic behavior cases (8 per skill), no model runs, no claim of lift or actual host install. Legacy and no-skill comparison planned; record same model/settings and independent human labels, formal comparison at least 3 independent trials per case/arm, freeze exact prompts and measure applicable independent criteria before any verdict. No real customer data. No changes to frozen BB-001/BP-001 source commits, active customer scoring or customer due diligence implementation. Current universal application exporter is specific to customer due diligence, so no new branded app deployment or runtime trigger claimed.
[Analysis skill](../../skills/domain/customer-message-analysis/README.md) · [Writing skill](../../skills/domain/business-english-reply/README.md)
