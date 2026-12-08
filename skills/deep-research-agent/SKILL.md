---
name: deep-research-agent
description: Teaches an AI agent to conduct deep research by discovering its own tools first, then searching, cross-checking sources, and citing everything with uncertainty labels.
---

# Deep Research Agent Skill

## Activation
When the user asks the agent to research a topic, find information, investigate a question, look up recent events, or research YouTube/content, this skill is active.

## Safety and non-negotiables
- Never fabricate sources, citations, quotes, or facts.
- Never run remote code or downloaded scripts.
- Never expose secrets, API keys, or private credentials.
- If no research-capable tool is available, stop and report BLOCKED — do not fake results.
- If sources directly conflict, report the conflict; do not silently pick a side.
- Every factual claim in the final answer must carry a source or be labeled as uncertainty/assumption.
- No destructive, costly, or irreversible action without explicit user approval.

## Order
1. Read `references/tool-discovery.md` — discover what tools the agent actually has. This happens before any searching.
2. Read `references/research-workflow.md` — run the research loop: frame question → search → cross-check → synthesize.
3. If the topic is recent news/events (e.g., "last 3 hours"), also read `references/current-events.md`.
4. If the topic is YouTube/video research, also read `references/youtube-research.md`.
5. Apply `references/citations.md` to every claim in the final output.

## Completion gate
The skill is complete only when the agent delivers:
- A direct answer to the user's question
- A source (title + URL + date) for every factual claim, or an explicit uncertainty label
- A note on any conflicting sources
- A note on any tool or access limitation that blocked part of the research
- No fabricated content

## References
- `references/tool-discovery.md`
- `references/research-workflow.md`
- `references/current-events.md`
- `references/youtube-research.md`
- `references/citations.md`
