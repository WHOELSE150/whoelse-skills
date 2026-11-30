# Getting the Best Out of These Skills

This collection is most powerful when you use skills as **workflows**, not just prompts.

## The core rule

> Pick the skill for the phase you're in. Don't use a hammer for every phase.

## When to use what

| If you want to... | Use | Why |
|---|---|---|
| Explore an idea before building | `brainstorming` | Clarifies intent, constraints, and design before code |
| Turn a spec into steps | `writing-plans` | Makes execution concrete and reviewable |
| Build a feature with confidence | `test-driven-development` | Forces clear behavior and prevents regressions |
| Debug something weird | `systematic-debugging` | Root cause first, not guess-and-patch |
| Review code before merge | `code-review-and-quality` / `requesting-code-review` | Catches bugs, design issues, missing tests |
| Harden security | `security-audit` / `security-and-hardening` | Finds real risk, not checklist theater |
| Build polished UI | `design-taste-frontend` / `ui-review` | Better visual quality and QA |
| Automate browser work | `agent-browser` | Real interaction, screenshots, extraction, testing |
| Work in parallel safely | `dispatching-parallel-agents` / `using-git-worktrees` | Speed without stepping on branches |
| Finish cleanly | `verification-before-completion` / `finishing-a-development-branch` | Proof before "done" |

## High-leverage workflows

### 1) New feature, done right

1. `brainstorming` — define the goal, constraints, and approach
2. `writing-plans` — break into small tasks
3. `test-driven-development` — write failing test, implement, refactor
4. `code-review-and-quality` — review the diff
5. `verification-before-completion` — run tests/build/lint and prove it works

### 2) Bug that won't die

1. `systematic-debugging` — reproduce, isolate, root cause
2. `test-driven-development` — add regression test
3. `verification-before-completion` — confirm fix with evidence

### 3) UI from screenshot/reference

1. `ui-review` or `design-taste-frontend` — understand the target and constraints
2. Implement in small sections
3. `ui-review` — screenshot compare, fix mismatches, QA
4. `verification-before-completion` — final checks

### 4) Security pass

1. `security-audit` — identify risks and threat surface
2. `security-and-hardening` — apply fixes
3. `verification-before-completion` — tests and validation

## Prompt patterns that work

### Be specific
Bad: *"Use brainstorming."*
Good: *"Use brainstorming to design a CLI for syncing notes between two folders. Constraints: no cloud, Windows/macOS/Linux, conflict-safe."*

### Name the phase
```text
We're in debugging phase. Use systematic-debugging. Don't propose fixes until you identify root cause.
```

### Ask for evidence
```text
Use verification-before-completion. Run the relevant tests and show the output before claiming it's fixed.
```

### Combine skills intentionally
```text
Use writing-plans to plan this, then executing-plans to implement it task by task. After each task, verify.
```

## Common mistakes

- **Skipping brainstorming** — you build the wrong thing faster.
- **Skipping verification** — "should work" is not evidence.
- **Using one mega-skill for everything** — pick the right tool for the phase.
- **No constraints** — tell the agent platform, scope, and non-goals.
- **No review** — bugs love unreviewed "done" work.

## Best environments

These skills are plain file packages. They work anywhere your agent can read `SKILL.md` files — Windows, macOS, Linux, local projects, or global skill directories.