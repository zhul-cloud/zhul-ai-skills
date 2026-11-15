# README Homepage Redesign — reference review 001
2026-11-15 · Documentation-only design study. Sources reviewed as public repository README pages on this date; exact upstream commits were not captured, so this is a presentation reference, not pinned code/license adoption. No upstream source text, diagrams, scripts or assets imported. 
| Reference | Observed organization | ZHUL adaptation |
|---|---|---|
| [Anthropic Skills](https://github.com/anthropics/skills) | explains reusable skill folders, usage and examples | define Skill and explain actual manual trial before engineering detail |
| [Agent Skills](https://github.com/agentskills/agentskills) | standard and focused introductory description | separate skill format and catalog from application semantics |
| [OpenAI Plugins](https://github.com/openai/plugins) | plugin layout and example catalog | separate package distribution from platform installation |
| [LangGraph](https://github.com/langchain-ai/langgraph/blob/main/README.md) | concise positioning, quickstart, features and ecosystem navigation | short overview, real entry commands, capability map and navigable modules |
No new dependency or architecture decision. Keep existing vision, mission, nine principles and registry; diagrams independently authored as logical architecture, allowed dependency, distribution and evolution views. Existing chronological history persists in Git and detailed module records. Root README replaces repeated chronological lists with task-oriented navigation. Current counts from registry (32 Draft: Core 12, Domain 11, Meta 9); app and evaluation states from project evidence. No new release or installation claim. Actual GitHub Mermaid rendering remains to be inspected separately from CI.
