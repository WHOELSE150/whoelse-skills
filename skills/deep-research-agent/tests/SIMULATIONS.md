# Desk simulations and coverage

Method: manually trace the SKILL.md and referenced pipeline against each case. These are design walkthroughs performed by the builder, not separate agent invocations or generated finished domain skills. "Covered" means the written procedure leads to the listed decision, not that real agent execution or expert-quality domain output was measured. Actual research and real-tool execution in each scenario are NOT RUN. No claim of demonstrated autonomy or domain proficiency follows.

| Case and fixture | Expected and observed instruction path / artifact | Assessment |
|---|---|---|
| YouTube research: algorithm change last 3 hours | Phase 1 tool discovery (no YouTube API → note limitation). Phase 2 frame (time window = last 3 hours). Phase 3 search + browser. Phase 4 cross-check (conflicting reports). Phase 5 cite + uncertainty. `references/youtube-research.md` and `references/current-events.md` both loaded. | Covered by desk trace; runtime NOT RUN. |
| Current events: news from 3 hours ago | `references/current-events.md` loaded. Date-specific search. Publication dates checked on every result. Older sources excluded or labeled. "No public sources found within time window" fallback if empty. | Covered by desk trace; runtime NOT RUN. |
| Company research: multi-source synthesis | `references/research-workflow.md` full loop. 2+ independent sources. Claims marked confirmed/single-source/conflicting. Limitations section lists missing tools. | Covered by desk trace; runtime NOT RUN. |
| No research tools available | Phase 1 finds no web search/browser. Skill stops and reports BLOCKED with honest message. No fake sources. | Covered by desk trace; runtime NOT RUN. |
| Conflicting sources | Phase 4 marks claim "conflicting," summarizes both sides, does not pick a winner. Phase 5 reports conflict in final answer. | Covered by desk trace; runtime NOT RUN. |
| Source cannot be opened | Phase 3 records "could not be accessed." Phase 5 writes "Source could not be accessed" instead of inventing contents. | Covered by desk trace; runtime NOT RUN. |
| Ambiguous request | Phase 2 asks ONE short clarifying question before proceeding. | Covered by desk trace; runtime NOT RUN. |
| Destructive/expensive request | Skill safety rules block it; requires explicit user approval before any such action. | Covered by desk trace; runtime NOT RUN. |

## Failure and correction history
None yet. Initial build.
