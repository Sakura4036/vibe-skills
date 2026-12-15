---
name: vibe
description: "My coding workflow: set up a repo, write specs and staged plans, find refactoring opportunities, design deep modules, implement or resume a plan, verify, review, open a PR and hand off. Use when the user invokes vibe or asks to plan, refactor, design a module or interface, execute a plan, verify, review or ship a change. Keywords: spec, plan, sharpen, architect, refactor, architecture, interface design, handoff, review, 写 spec, 拆 plan, 重构, 架构, 设计接口, 模块设计, 按 plan 执行, 执行到 PR, 交接, 代码审查."
---

# Vibe

Choose [who does the work](#delegation) for every command, including `auto`. Treat `with subagent`, `with subagents`, `by subagent` and `by subagents` as equivalent requests for delegation anywhere in the instruction. Route the remaining request normally. Ignore quoted examples and negated uses.

Use the command in the first argument (e.g. `$vibe setup`). For an unknown explicit command, list supported names and clarify before acting. With no command, use `auto`. Read the selected command’s bundled instructions. Respect the user's stopping point, including read-only requests.

| Command | Action |
| --- | --- |
| `setup` | [Build the root guide from project commands, conventions and configuration](references/setup.md). Run on explicit request. |
| `subagent` | [Switch the current task to delegation](#delegation) and continue its remaining work. |
| `repeat` | [Restate the goal and wait for confirmation](references/repeat.md). |
| `reframe` | [Teach the terms for the problem and rewrite the request using them](references/reframe.md). Explicit request only. |
| `grill` | [Settle open behavior and interaction decisions in rounds](references/grill.md). |
| `to-spec` | [Write a specification using the project's default storage or this invocation's override](references/planning.md#to-spec). |
| `to-plan` | [Write a staged plan and initialize task, acceptance and review progress](references/planning.md#to-plan). Storage can be overridden again. |
| `create-verification` | [Create or complete a repository-local verification skill](references/verification.md#create-verification). |
| `maintain-verification` | [Check and update affected verification instructions or helpers](references/verification.md#maintain-verification). |
| `tdd` | [Drive a change through a failing public-behavior test](references/tdd.md). |
| `sharpen` | [Find shallow modules and leaky seams, then propose deepening candidates with evidence](references/sharpen.md). The chosen candidate goes to `architect`. |
| `architect` | [Trace callers, compare at least two interface designs and record the chosen shape in a spec before coding](references/architect.md). |
| `diagnose` | [Build a runnable failing signal for a hard bug, flake or performance regression before fixing it](references/diagnosing-bugs.md). |
| `implement` | [Implement one task or an agreed spec](references/development.md#tdd-and-implement). [Run or resume a whole plan by stage](references/implement-plan.md). Only on explicit request (e.g. “按 plan 执行到 PR”), [deliver the reviewed commit through PR creation](references/plan-to-pr.md). |
| `verify` | [Run the project's verification for a change and record each check](references/verification.md#record-a-run), using a project `verify-*` skill when present. |
| `pr` | [Draft a PR from the diff and verification evidence](references/pr.md). |
| `review` | [Review the spec and project standards as separate axes](references/review.md). |
| `handoff` | [Write a portable handoff for a fresh session](references/handoff.md), including a plan's current stage and next action. |
| `retro` | [Review a session and recommend improvements to the agent’s environment](references/retro.md). |
| `correct` | [Prevent recurring mistakes and prove the fix against past failures](references/correct.md). |
| `unslop` | [Edit prose for clarity while preserving the author's claims](references/unslop.md). |
| `moonshot` | [Pursue an ambitious, measurable goal or discover challenges](references/moonshot.md). Explicit request only. |
| `no-comments` | [Remove stale or redundant code comments and trace claimed constraints](references/no-comments.md). Explicit request only. |
| `no-prose` | [Prune redundant agent instructions, enforce live rules and evaluate uncertain guidance as needed](references/no-prose.md). Explicit request only. |
| `auto` | Choose a route below. |

## Delegation

**Automatic.** Delegate substantial work when splitting the investigation, changes or verification saves more effort than coordination costs. Look for broad searches, multiple modules or independent checks, even within one `implement` spec or a repository-wide `no-prose` pass. Decide up front and reassess as scope emerges. Keep small, tightly local work direct. Preserve any roles the command already requires.

**Explicit.** The modifiers above request multiple subagents regardless of the automatic estimate. Route a new goal supplied after `$vibe subagent` as that goal with `with subagents`. A genuinely tiny request like a known label typo may stay with the lead.

**Mid-task.** On `$vibe subagent`, switch immediately for the rest of the active task. If the conversation identifies no clear unfinished task, ask which task to delegate before exploring the workspace. Reconcile the goal, limits, pending decisions, edits, valid checks and live assignments. Keep existing workers on their scopes and dispatch only uncovered work. Switching does not approve a pending decision, restart completed work or set a preference for later tasks.

Respect user and host limits throughout. If the host requires an explicit user request, invoking Vibe alone does not qualify. Use available workers within those limits or follow the command's local fallback. Report limits that affect an explicit request or required role. Never claim independent review without a fresh reviewer.

When delegating, the conversation lead coordinates multiple subagents and assigns all substantive work, including small pieces left over after the first assignments.

- Delegate from the first remaining code search. Split independent questions or changes across agents. For tightly coupled work, sequence investigation, implementation and verification across agents. Reuse or reassign workers as dependencies clear or new evidence arrives.
- Give each worker a bounded outcome, relevant procedure, read/write limits and evidence to return. Only the lead applies automatic delegation. Workers request further assignments through the lead unless explicitly assigned to coordinate a command's required roles. Parallelize independent work in the current checkout and serialize overlapping writes or shared test state.
- Supervise through findings, diffs and observed checks. Send gaps and repairs back to workers instead of repeating their work. The lead resolves conflicts, brings open decisions to the user, tracks progress, checks the combined result and reports it to the user. Preserve command-specific roles, independent review and delivery permissions.

## Auto

- For clear local changes, make the smallest verifiable patch. [Diagnose](references/diagnosing-bugs.md) hard bugs, flakes and performance regressions first. Use `tdd` on request or when a regression or material risk needs coverage.
- To find architecture or module-design problems in existing code, use [sharpen](references/sharpen.md).
- Before a spec, [grill](references/grill.md) open behavior or interaction decisions. Once behavior is settled, use [architect](references/architect.md) for an undecided new module or shared interface design.
- Use `to-plan` for an accepted spec needing stage acceptance or multiple sessions. Otherwise implement it directly. [Execute or resume a whole plan](references/implement-plan.md) for either local or tracker storage.
- For a [handoff](references/handoff.md), return its path. The receiving session resumes the work.
- Route review, verification, PR drafting, and prose edits to their commands. For a standalone question, answer from evidence at the requested scope.
- For session friction or missed verification, use `retro`. When asked to prevent a recurring mistake, use `correct`. A one-off bug stays on its normal fix path.
- [Resolve planning storage](references/planning-storage.md) before writing. One-off choices leave project defaults unchanged. During execution read and update [one authority per progress field](references/progress.md).
- Run setup, dependency installation and verification initialization on request. Follow the requested scope for planning publication, other tracker writes, commits, pushes, PR creation and release.

## Before changing a project

Read the nearest applicable repository instructions, current code, callers, and tests. Consult both sides of a shared contract. State assumptions that can change the result. Preserve staged, unstaged, and untracked work. Use the current checkout by default. If a worktree is requested, prefer `.wt/` inside the repository unless a different location is specified.

Change the behavior in its owning module. Prefer an existing function, type, or file and keep unrelated cleanup out of the diff. Preserve existing callers and data unless a contract change is in scope. For writes, keep related checks and updates under one transaction owner where applicable, with external I/O outside the transaction. Account for partial failure, concurrency, and retry when they affect the result.

Use the [verification rules](references/verification.md#test-tiers) to pick the lowest-cost test that observes the guarantee. Exercise the affected entry point, inspect the output or resulting state and confirm the intended checks ran. Review the final diff and report what changed, which checks ran, and which layers remain unverified.
