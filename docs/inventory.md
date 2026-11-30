# Skills inventory

This document tracks the skills in `whoelse-skills`, their sources, and install notes.

Last updated: 2026-11-30

## Install

```bash
npx skills add WHOELSE150/whoelse-skills -g -a opencode
npx skills list -g -a opencode
```

## Skills by source

### `vercel-labs/agent-browser`
- `agent-browser`

### `JuliusBrussee/caveman`
- `caveman`

### `obra/superpowers`
- `using-superpowers`
- `brainstorming`
- `writing-plans`
- `executing-plans`
- `test-driven-development`
- `systematic-debugging`
- `verification-before-completion`
- `diagnosing-superpowers`
- `dispatching-parallel-agents`
- `requesting-code-review`
- `receiving-code-review`
- `using-git-worktrees`
- `finishing-a-development-branch`
- `subagent-driven-development`
- `writing-skills`

### `cloudflare/security-audit-skill`
- `security-audit` (skill ID in repo: `security-audit`)

### `getsentry/skills`
- `code-simplifier`

### `addyosmani/agent-skills`
- `code-review-and-quality`
- `security-and-hardening`

### `mattpocock/skills`
- `grill-me`

### `aibot88/sec_skill_store`
- `supabase-auth`

### Local / custom packages
- `create-me-skill` — created from local ZIP package
- `church-carousel-creative` — created from local ZIP package

### Pre-existing / source unknown
- `design-taste-frontend`
- `ui-review`

## Notes

- `superpowers@claude-plugins-official` was not a valid `skills add` package; skills were installed from `obra/superpowers`.
- The Cloudflare repo skill ID is `security-audit`, not `security-audit-skill`.
- Some skills may have upstream licenses/terms; review source repos before commercial redistribution.
