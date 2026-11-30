# whoelse-skills

> A curated, production-ready skill pack for OpenCode agents.

[![Skills](https://img.shields.io/badge/skills-27-0A7EA4?style=flat-square)](#skill-catalog)
[![OpenCode](https://img.shields.io/badge/built%20for-OpenCode-111111?style=flat-square)](https://opencode.ai)
[![License: MIT](https://img.shields.io/badge/license-MIT-2E7D32?style=flat-square)](./LICENSE)

`whoelse-skills` is a personal-but-public collection of reusable Agent Skills for real development work: planning, implementation, debugging, review, security, frontend design, browser automation, and skill authoring.

## Why this repo

- **Curated, not cluttered** — skills are organized by workflow, not dumped in one pile.
- **Ready to install** — drop them into your OpenCode/agent skills directory or install via the skills CLI.
- **Source-traceable** — inventory and provenance live in [`docs/inventory.md`](./docs/inventory.md).
- **Built for real work** — covers the full loop from idea to verified, reviewed, shipped code.

## Quick install

### Install with the Skills CLI

```bash
npx skills add WHOELSE150/whoelse-skills -g -a opencode
```

After install, verify:

```bash
npx skills list -g -a opencode
```

### Manual install

Copy the folders inside [`skills/`](./skills/) into your global skills directory:

```text
C:\Users\<you>\.agents\skills\
```

## Skill catalog

**27 skills** across **8 categories**.

### Workflow & Planning

| Skill | What it does |
|---|---|
| [`brainstorming`](./skills/brainstorming/) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning… |
| [`writing-plans`](./skills/writing-plans/) | Use when you have a spec or requirements for a multi-step task, before touching code --- # Writing Plans ## Overview Write implementation p… |
| [`executing-plans`](./skills/executing-plans/) | Use when executing an implementation plan in the current session as the implementer yourself â€” your human partner chose inline execution,… |
| [`verification-before-completion`](./skills/verification-before-completion/) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and… |
| [`grill-me`](./skills/grill-me/) | A relentless interview to sharpen a plan or design. |

### Development & Debugging

| Skill | What it does |
|---|---|
| [`test-driven-development`](./skills/test-driven-development/) | Use when implementing any feature or bugfix, before writing implementation code --- # Test-Driven Development (TDD) ## Overview Write the t… |
| [`systematic-debugging`](./skills/systematic-debugging/) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes --- # Systematic Debugging ## Overview **Core p… |
| [`code-simplifier`](./skills/code-simplifier/) | Simplifies and refines code for clarity, consistency, and maintainability while preserving all functionality. Use when asked to "simplify c… |
| [`dispatching-parallel-agents`](./skills/dispatching-parallel-agents/) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies --- # Dispatching Parallel Agent… |
| [`subagent-driven-development`](./skills/subagent-driven-development/) | Use when executing implementation plans with independent tasks in the current session --- # Subagent-Driven Development Execute plan by dis… |
| [`using-git-worktrees`](./skills/using-git-worktrees/) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated w… |
| [`finishing-a-development-branch`](./skills/finishing-a-development-branch/) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work --- # Finishing a Development Branch… |

### Code Review & Security

| Skill | What it does |
|---|---|
| [`code-review-and-quality`](./skills/code-review-and-quality/) | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a human. Use… |
| [`requesting-code-review`](./skills/requesting-code-review/) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements --- # Requesting Code Review Di… |
| [`receiving-code-review`](./skills/receiving-code-review/) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable… |
| [`security-audit`](./skills/security-audit/) | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security questions, fo… |
| [`security-and-hardening`](./skills/security-and-hardening/) | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, dat… |

### Design & Frontend

| Skill | What it does |
|---|---|
| [`design-taste-frontend`](./skills/design-taste-frontend/) | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a vo… |
| [`ui-review`](./skills/ui-review/) | Rigorous reference-based UI reconstruction and visual QA. Use when a user supplies a UI screenshot, image, or design and asks an agent to r… |
| [`church-carousel-creative`](./skills/church-carousel-creative/) | Turns short or poorly written requests into researched, original, visually compelling Instagram carousel campaigns. Covers creative strateg… |

### Browser & Automation

| Skill | What it does |
|---|---|
| [`agent-browser`](./skills/agent-browser/) | Browser automation CLI for AI agents. Use when the user needs to interact with websites, including navigating pages, filling forms, clickin… |

### Platform & Data

| Skill | What it does |
|---|---|
| [`supabase-auth`](./skills/supabase-auth/) | This skill should be used when configuring Supabase authentication, setting up auth providers, managing users, working with JWTs, or implem… |

### Skill Authoring & Meta

| Skill | What it does |
|---|---|
| [`create-me-skill`](./skills/create-me-skill/) | Research, design, build, test, update and package reusable Agent Skills. Use when a user says â€œcreate me a skillâ€, asks to make, engine… |
| [`writing-skills`](./skills/writing-skills/) | Use when creating new skills, editing existing skills, or verifying skills work before deployment --- # Writing Skills ## Overview **Writin… |
| [`using-superpowers`](./skills/using-superpowers/) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clari… |
| [`diagnosing-superpowers`](./skills/diagnosing-superpowers/) | Use when a superpowers session went wrong and your human partner wants to know why â€” repeated work, ignored plans, stumbles, poor results… |

### Communication & Style

| Skill | What it does |
|---|---|
| [`caveman`](./skills/caveman/) | Terse caveman voice: answer first, fluff gone, every technical fact kept. Use for /caveman, "caveman mode", "talk like caveman", "be brief"… |

## Repository structure

```text
whoelse-skills/
├── docs/
│   └── inventory.md          # Source/provenance notes
├── skills/
│   ├── agent-browser/
│   ├── brainstorming/
│   └── ...                   # One folder per skill
├── .gitignore
├── LICENSE
└── README.md
```

## How to use

Once installed, OpenCode/agent runtimes can load a skill when a task matches its description. You can also invoke skills explicitly depending on your client.

Typical flow:

1. **Plan** — `brainstorming` → `writing-plans`
2. **Build** — `executing-plans` / `test-driven-development`
3. **Debug** — `systematic-debugging`
4. **Review** — `code-review-and-quality` / `security-audit`
5. **Ship** — `verification-before-completion` / `finishing-a-development-branch`

## Inventory & provenance

See [`docs/inventory.md`](./docs/inventory.md) for where skills came from, install notes, and environment details.

## Contributing

Got an improvement to a skill? Open an issue or PR. Keep skills focused, well-documented, and easy to reuse.

## License

MIT — see [LICENSE](./LICENSE). Individual skills may originate from upstream sources noted in the inventory.
