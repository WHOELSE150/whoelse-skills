<div align="center">

# whoelse-skills

**A curated collection of portable Agent Skills for real development work.**

[![Skills](https://img.shields.io/badge/skills-31-0b7285?style=for-the-badge)](#skill-catalog)
[![Categories](https://img.shields.io/badge/categories-9-343a40?style=for-the-badge)](#skill-catalog)
[![Platforms](https://img.shields.io/badge/platforms-Windows%20%7C%20macOS%20%7C%20Linux-1f6feb?style=for-the-badge)](#install)
[![License](https://img.shields.io/badge/license-MIT-2da44e?style=for-the-badge)](./LICENSE)

<br/>

*Planning • Building • Debugging • Review • Security • Design • Automation*

![whoelse-skills](assets/hero.svg)

</div>

---

## What is this?

`whoelse-skills` is a clean, ready-to-use library of **Agent Skills** — folders containing `SKILL.md` instructions that AI coding agents can load when a task matches.

No lock-in. No platform drama. If your agent can read skill files, you can use this repo.

## Install

### 1) Clone the repo

```bash
git clone https://github.com/WHOELSE150/whoelse-skills.git
cd whoelse-skills
```

### 2) Copy skills to your agent's skills directory

Pick the path your agent uses. Copy the contents of `skills/` there.

#### Linux / macOS

```bash
# Generic agent skills directory
mkdir -p ~/.agents/skills
cp -R skills/* ~/.agents/skills/
```

#### Windows (PowerShell)

```powershell
# Generic agent skills directory
$dest = Join-Path $HOME ".agents\skills"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item ".\skills\*" $dest -Recurse -Force
```

> **Tip:** Some tools use different folders (for example `~/.claude/skills`, `~/.codex/skills`, or project-local skill folders). Copy `skills/*` into whichever skill directory your tool reads.

## Quick start

After installing, ask your agent to use a skill by name or let it auto-pick based on the task.

```text
Use the brainstorming skill before we build this feature.
Run a security audit on this API.
Review this diff for quality and regressions.
```

## Skill catalog

| At a glance | |
|---|---|
| **Total skills** | 31 |
| **Categories** | 9 |
| **Format** | `SKILL.md` + optional references/scripts/assets |
| **Works on** | Windows, macOS, Linux |

### Workflow & Planning

*Shape ideas into clear, executable work.*

| Skill | Purpose |
|:------|:--------|
| [`focus-mode`](./skills/focus-mode/) | Sticky scope discipline. Questions get answers, not work. Execute only what was asked, then stop. No negotiation, scope creep, or unrequested edits. |
| [`brainstorming`](./skills/brainstorming/) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or… |
| [`writing-plans`](./skills/writing-plans/) | Use when you have a spec or requirements for a multi-step task, before touching code --- # Writing Plans ## Overview Write implem… |
| [`executing-plans`](./skills/executing-plans/) | Use when executing an implementation plan in the current session as the implementer yourself â€” your human partner chose inline… |
| [`verification-before-completion`](./skills/verification-before-completion/) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification co… |
| [`grill-me`](./skills/grill-me/) | A relentless interview to sharpen a plan or design. |

### Research & Investigation

*Find truth, check sources, track uncertainty.*

| Skill | Purpose |
|:------|:--------|
| [`deep-research-agent`](./skills/deep-research-agent/) | Discover available tools, research questions, cross-check sources, cite claims, and label uncertainty. No fabricated facts or citations. |

### Development & Debugging

*Build fast, debug deep, ship clean.*

| Skill | Purpose |
|:------|:--------|
| [`test-driven-development`](./skills/test-driven-development/) | Use when implementing any feature or bugfix, before writing implementation code --- # Test-Driven Development (TDD) ## Overview W… |
| [`systematic-debugging`](./skills/systematic-debugging/) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes --- # Systematic Debugging ## Overvie… |
| [`code-simplifier`](./skills/code-simplifier/) | Simplifies and refines code for clarity, consistency, and maintainability while preserving all functionality. Use when asked to "… |
| [`dispatching-parallel-agents`](./skills/dispatching-parallel-agents/) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies --- # Dispatching Para… |
| [`subagent-driven-development`](./skills/subagent-driven-development/) | Use when executing implementation plans with independent tasks in the current session --- # Subagent-Driven Development Execute p… |
| [`using-git-worktrees`](./skills/using-git-worktrees/) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an… |
| [`finishing-a-development-branch`](./skills/finishing-a-development-branch/) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work --- # Finishing a Developme… |

### Code Review & Security

*Catch issues before they reach production.*

| Skill | Purpose |
|:------|:--------|
| [`code-review-and-quality`](./skills/code-review-and-quality/) | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a… |
| [`requesting-code-review`](./skills/requesting-code-review/) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements --- # Requesting Code… |
| [`receiving-code-review`](./skills/receiving-code-review/) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically que… |
| [`security-audit`](./skills/security-audit/) | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security que… |
| [`security-and-hardening`](./skills/security-and-hardening/) | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentic… |

### Design & Frontend

*From rough idea to polished interface.*

| Skill | Purpose |
|:------|:--------|
| [`design-taste-frontend`](./skills/design-taste-frontend/) | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain co… |
| [`ui-review`](./skills/ui-review/) | Rigorous reference-based UI reconstruction and visual QA. Use when a user supplies a UI screenshot, image, or design and asks an… |
| [`reference-ui-reconstruction`](./skills/reference-ui-reconstruction/) | Recreate websites and UI from screenshots, URLs, archives, recordings, or designs. Editable Paper + runnable preview + fidelity checks. |
| [`church-carousel-creative`](./skills/church-carousel-creative/) | Turns short or poorly written requests into researched, original, visually compelling Instagram carousel campaigns. Covers creati… |

### Browser & Automation

*Drive real browsers and web workflows.*

| Skill | Purpose |
|:------|:--------|
| [`agent-browser`](./skills/agent-browser/) | Browser automation CLI for AI agents. Use when the user needs to interact with websites, including navigating pages, filling form… |

### Platform & Data

*Integrate and secure backend platforms.*

| Skill | Purpose |
|:------|:--------|
| [`supabase-auth`](./skills/supabase-auth/) | This skill should be used when configuring Supabase authentication, setting up auth providers, managing users, working with JWTs,… |

### Skill Authoring & Meta

*Build, improve, and debug skills themselves.*

| Skill | Purpose |
|:------|:--------|
| [`create-me-skill`](./skills/create-me-skill/) | Research, design, build, test, update and package reusable Agent Skills. Use when a user says â€œcreate me a skillâ€, asks to ma… |
| [`writing-skills`](./skills/writing-skills/) | Use when creating new skills, editing existing skills, or verifying skills work before deployment --- # Writing Skills ## Overvie… |
| [`using-superpowers`](./skills/using-superpowers/) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response inclu… |
| [`diagnosing-superpowers`](./skills/diagnosing-superpowers/) | Use when a superpowers session went wrong and your human partner wants to know why â€” repeated work, ignored plans, stumbles, po… |

### Communication & Style

*Change how the agent communicates.*

| Skill | Purpose |
|:------|:--------|
| [`caveman`](./skills/caveman/) | Terse caveman voice: answer first, fluff gone, every technical fact kept. Use for /caveman, "caveman mode", "talk like caveman",… |
| [`simple-easy`](./skills/simple-easy/) | Short, clear, natural, human-sounding answers in plain language. Answer first. No academic padding, stories, or filler. |

## Getting the best out of it

Want the real workflows, "when to use what", and prompt patterns?

→ **[Read the usage guide](./docs/getting-the-best-out-of-skills.md)**

## Repository layout

```text
whoelse-skills/
├── skills/                 # All installable skills
│   ├── agent-browser/
│   ├── brainstorming/
│   ├── systematic-debugging/
│   └── ...
├── docs/
│   └── inventory.md        # Source and provenance notes
├── .gitignore
├── LICENSE
└── README.md
```

## Compatibility

These skills are plain files — no compiled binaries, no vendor lock-in.

| Environment | Install method |
|---|---|
| **Windows** | Copy `skills/*` to your agent skills folder with PowerShell |
| **macOS** | Copy `skills/*` with `cp -R` |
| **Linux** | Copy `skills/*` with `cp -R` |
| **Any agent with skill support** | Point it at the `skills/` directory or copy skills in |

## Quality bar

Every skill in this repo is meant to be:

- **Focused** — one job, clear trigger
- **Reusable** — useful across projects
- **Readable** — humans can inspect and edit it
- **Portable** — works across environments

## Provenance

Sources and notes are documented in [`docs/inventory.md`](./docs/inventory.md). Some skills originated from upstream/open skill packs and were curated into this collection.

## Contributing

Improvements welcome.

1. Fork the repo
2. Create a branch
3. Improve a skill or add a new one
4. Open a PR with a clear description

Keep skills sharp: clear name, clear description, clear workflow.

## License

[MIT](./LICENSE) — unless a specific skill folder notes otherwise.
