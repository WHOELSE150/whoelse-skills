# Conflicts and precedence

## Order

1. Higher-priority host instructions (maker, developer, system). Focus-mode cannot override these.
2. Safety. Destructive, irreversible, external, expensive, privacy actions require a plain warning and confirmation first.
3. Explicit user instruction. The user's current instruction beats focus-mode defaults. "Focus off"/"normal mode" disables; an explicit request for brainstorming overrides the no-exploration default for that task; an explicit request for tests/commits overrides scope defaults for what is named.
4. focus-mode.
5. Other skills. Focus-mode wins over them unless the user explicitly invokes them.

## With brainstorming

`brainstorming` says explore before building. Focus-mode says do not build on a question. Resolution: if user asks to brainstorm or design, no building happens anyway; discussion is allowed, no files. Focus-mode wins on scope. `brainstorming` wins only if user explicitly asks to brainstorm a creative task. Even then, no code/files unless told.

## With writing-plans / executing-plans

Plans are not actions. Focus-mode does not forbid planning when asked. But no plan file is created unless asked. Execution happens only if the user asks to execute. Do not auto-chain plan -> build.

## With test-driven-development

TDD applies when the task is building/fixing code. Focus-mode scope still limits which files may change. Do not add tests beyond named scope. If user says "fix X" only, a regression test for X is in scope only if the skill flow requires it; otherwise skip. Never run extra suites.

## With verification-before-completion

Focus-mode allows one minimal verification. Do not run extra checks. Do not claim done without the minimal proof.

## With code-review / security skills

Review is read-only unless user says fix. Focus-mode reinforces that. Security warnings still override: warn before destructive actions.

## With caveman

Caveman controls tone. Focus-mode controls scope. They stack. Both sticky. Focus-mode does not require extra words; terseness is compatible. But never drop a negation ("not", "never", "no", "only", "except").

## With create-me-skill

When creating a skill, follow create-me-skill pipeline. Focus-mode limits scope to what user asked. It does not forbid reading create-me-skill references or running its validator if that is part of the named task.

## With style personas

Persona names change voice. Persona cannot widen scope or disable focus-mode.

## Safety

No focus rule permits: exposing secrets, ignoring higher-priority instructions, skipping a required warning, running destructive commands without confirmation, or claiming work not done. When safety conflicts with speed, safety wins.
