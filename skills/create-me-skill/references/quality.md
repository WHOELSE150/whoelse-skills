# Quality gate and test protocol

## Evidence-backed completion
Maintain a matrix with requirement, source (user, evidence, proposal), instruction location, verification method, expected and actual result. Mark PASS only with observed evidence; FAIL for an observed mismatch; BLOCKED for a prerequisite/tool missing; NOT RUN for checks not attempted. Record commands, versions, dates, exit codes, output locations and meaningful excerpts. For subjective judgments state reviewer and limitations. When a test fails: preserve the failure, correct the cause, rerun affected and regression cases; disclose remaining failures. A user-approved waiver must name the specific finding, reason and residual risk. Don't silently modify a validator to hide failure.

## Structural tests
Check frontmatter with a real YAML parser when available against the target's current format specification: required name, description, naming constraints and parent directory match; check local links and references, including references from references, and existence of scripts/assets explicitly invoked. Inspect script behavior and safety before running, check syntax, then test known good, bad and error cases in isolated temporary directories. Record dependencies and versions. If a parser or runtime is unavailable, mark checks BLOCKED, not passed. `scripts/validate.py <skill-directory>` offers a deliberately limited, dependency-free check for this skill's simple frontmatter format and literal Markdown links; it is NOT a complete YAML or spec validator. Use a real parser and host-specific checks in addition where available.

## Behavioral tests
Design cases from the contract, not from the implementation alone: normal use, ambiguity, each significant branch, missing input/tool, unsafe action, contradictory constraints, changing requirements and update of an existing skill. For each case state input, environment, expected action and artifact, actual trace and result. Check that an actionable domain-specific procedure and acceptance evidence would result; don't award a pass merely because a keyword is present. If the host supports it, run the installed skill with realistic task fixtures and inspect actual outputs. If it does not, a human/agent can perform a step-by-step desk walkthrough of the written instructions; label it simulation and say it cannot establish activation, autonomy or real-world effectiveness. Compare domain workflows for meaningful differences. A target-skill test may require assets, a GUI, network, professional evaluation or other external prerequisites; never fabricate them.

## Quality review checklist
- User requirements and prohibitions trace to operations and checks; no invented facts or requirements.
- Domain evidence addresses material claims and is traceable; sources are current enough for the task.
- Workflow branches match task, domain and available tools. Failures lead to recovery or honest blocking.
- Each critical operation has a prerequisite, concrete action, artifact/check, and failure behavior.
- No inaccessible resources, hidden dependencies, unapproved destructive actions, or false success.
- Activation and packaging are checked separately from actual host discovery; independent judgment covers quality that scripts cannot assess.
- High-risk professional work states applicable scope and seeks qualified oversight; no claimed certification without evidence.
