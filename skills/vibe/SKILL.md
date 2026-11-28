---
name: vibe
description: "Use my coding workflow to prepare a repo, clarify or plan a change, implement a task, run or resume a whole staged plan, verify behavior, review a diff, write a PR, or polish prose. Accepts setup, repeat, grill, to-spec, to-plan, create-verification, maintain-verification, tdd, implement, pr, review, unslop, and auto."
---

# Vibe

Use a named command when the user requests it as the first argument, such as `$vibe setup`. Otherwise use `auto`. If the user explicitly requests an unknown command, show the supported names and ask what they meant.

| Command | Action |
| --- | --- |
| `setup` | [Discover project commands, conventions and existing configuration and prepare the root guide](references/setup.md). Run on explicit request. |
| `repeat` | [Restate the goal and wait for confirmation](references/development.md#repeat-and-grill). |
| `grill` | [Settle open behavior and interaction decisions](references/development.md#repeat-and-grill). |
| `to-spec` | [Write a local specification](references/planning.md#to-spec). |
| `to-plan` | [Write a staged local plan](references/planning.md#to-plan). |
| `create-verification` | [Create or complete a repository-local verification skill](references/verification.md#create-verification). |
| `maintain-verification` | [Check and update affected verification instructions or helpers](references/verification.md#maintain-verification). |
| `tdd` | [Drive a change through a failing public-behavior test](references/development.md#tdd-and-implement). |
| `implement` | [Implement one task or an agreed spec](references/development.md#tdd-and-implement). For a whole local plan, [run or resume it stage by stage](references/implement-plan.md). For an explicit “按 plan 执行到 PR”, [deliver the reviewed commit](references/plan-to-pr.md). |
| `pr` | [Draft a PR from the diff and verification evidence](references/development.md#review-pr-and-unslop). |
| `review` | [Review changed behavior against the spec and project standards](references/development.md#review-pr-and-unslop). |
| `unslop` | [Edit prose for clarity while preserving the author's claims](references/development.md#review-pr-and-unslop). |
| `auto` | Choose a route below. |

## Auto

- A clear local change goes straight to the smallest verifiable patch. For a hard bug, flake, or performance regression, [diagnose the failure](references/development.md#diagnose-a-bug) before implementing the fix. Add `tdd` when the user asks or a real regression or material risk needs a test.
- For an open behavior or interaction decision, [grill the feature](references/development.md#repeat-and-grill) before writing the spec.
- For an accepted spec, use `to-plan` if the work needs **either** stage acceptance **or** multiple sessions. Otherwise implement the spec directly. Execute or resume an existing whole plan (e.g. “按整个 plan 执行”) through the [whole-plan route](references/implement-plan.md).
- When asked to hand off the current plan, [record the current stage and next action](references/implement-plan.md#leave-a-record) and return the handoff path. The receiving session resumes the work.
- Route review, PR drafting, and prose edits to their commands. For a standalone question, answer from evidence at the requested scope.
- For a retro after repeated rework, missed verification, or a recurring mistake, [record the lesson where it applies](references/portable-agent-guide.md#maintain-these-instructions).
- Run setup, dependency installation and verification initialization on request. Read the linked instructions shipped with this skill for each command. Follow the requested scope for tracker writes, commits, pushes, PR creation, and release.

## Before changing a project

Read the nearest applicable repository instructions, current code, callers, and tests. Consult both sides of a shared contract. State assumptions that can change the result. Preserve staged, unstaged, and untracked work. Use the current checkout by default. If a worktree is requested, prefer `.wt/` inside the repository unless a different location is specified.

Change the behavior in its owning module. Prefer an existing function, type, or file and keep unrelated cleanup out of the diff. Preserve existing callers and data unless a contract change is in scope. For writes, keep related checks and updates under one transaction owner where applicable, with external I/O outside the transaction. Account for partial failure, concurrency, and retry when they affect the result.

Use the [verification rules](references/verification.md#test-tiers) to pick the lowest-cost test that observes the guarantee. Exercise the affected entry point, inspect the output or resulting state and confirm the intended checks ran. Review the final diff and report what changed, which checks ran, and which layers remain unverified.
