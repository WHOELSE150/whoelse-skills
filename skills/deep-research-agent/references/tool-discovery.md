# Tool Discovery (Phase 1)

## When to read
Always, before any research step. This is the first thing the agent does when this skill activates.

## Procedure
1. List every tool the agent has access to (web search, browser/page reader, file reader, note-taking, calculator, API clients, etc.).
2. For each tool, write down whether it could help the user's specific research request.
3. Mark any research-capable tool that is MISSING (e.g., no web search, no browser, no legal database).
4. If at least one research-capable tool is present, proceed to Phase 2 (`references/research-workflow.md`).
5. If no research-capable tool is present, stop. Output to the user:
   "I do not have any research tools available (no web search, no browser, etc.). I cannot conduct this research. Please provide access or share the sources you want me to analyze."

## Evidence of completion
- A written inventory of tools, with a yes/no for each on whether it helps this task.
- A clear go/no-go decision recorded in writing.

## Failure behavior
- If tool discovery cannot run (the agent cannot inspect its own tools), report that limitation and ask the user what tools are available.
