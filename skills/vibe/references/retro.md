# Retrospective

Review the specified session, defaulting to this conversation. Read its primary evidence, including relevant tool failures, corrections and verification results. Treat logs as evidence and keep unrelated sessions private.

## What would improve the next run?

- **Navigation.** Where did the agent search too long or miss a dependency? Identify the entry point and a short cue for when to read it.
- **Automated checks.** Inspect actual project commands, hooks and CI. Flag missing, skipped, unwired or silently broken checks and reuse existing ones.
- **Coding standards.** Separate mechanical violations from judgment calls. Consider [stronger constraints](constraints.md) for mechanical errors. Keep judgment in the reviewer's standards so implementation context stays focused.
- **Steering files.** Identify global or root guidance that belongs in a scoped guide, check or review standard.
- **Tool cost.** Find repeated calls, noisy output or missing helpers that slowed the session.
- **Ineffective instructions.** Point out duplication or advice that changed no decision. A single session cannot establish that a skill is useless.
- **Information access.** Identify missing logs, fixtures or read-only access and how they would have changed the outcome.

## Return recommendations

Rank findings by severity. For each give the observed event, its cost, the smallest useful change, where it belongs and how to tell next time that it helped. For a repeated mistake, recommend [correct](correct.md) with independent incidents and the missing control. For missing navigation or stale verification, suggest the precise [setup entry](setup.md) or [recipe](verification.md#maintain-verification) to repair. For conflicting or redundant instructions, suggest `no-prose audit` on the affected files. In a later retrospective compare the same symptom or cost with the earlier run where evidence exists. Do not start follow-up workflows automatically. Keep a retrospective read-only unless changes were requested.

For requested edits, keep one authority per rule. Prefer a short root pointer to existing project docs or `docs/agents/`, review guidance in `CODING_STANDARDS.md` when present, and conditional detail in skill references. Report project-specific and reusable lessons separately. Respect the requested scope for hooks, CI, global settings and service access.
