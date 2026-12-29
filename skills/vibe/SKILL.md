---
name: vibe
description: "My coding workflow: set up a repo, define project principles and goals, research proposals, map decisions with Wayfinder, write specs, tickets and staged plans, find refactoring opportunities, design deep modules, implement or resume a plan, verify, review, check blast radius, open a PR and hand off. Use when the user invokes vibe or asks to evaluate a project tradeoff, plan, refactor, design a module or interface, execute a plan, verify, review or ship a change. Keywords: spec, plan, sharpen, architect, refactor, architecture, interface design, handoff, review, blast radius, what could this break, 项目原则, 项目目标, 技术选型, 决策地图, 写 spec, 拆工单, 拆 plan, 重构, 架构, 设计接口, 模块设计, 按 plan 执行, 执行到 PR, 交接, 代码审查, 影响范围, 会影响哪里."
---

# Vibe

Choose [who does the work](#delegation) for every command, including `auto`. Treat `with subagent`, `with subagents`, `by subagent` and `by subagents` as equivalent requests for delegation anywhere in the instruction. Route the remaining request normally. Ignore quoted examples and negated uses.

Read the named command’s bundled procedure. For an unknown explicit command, list supported names and clarify before acting. For a natural-language goal use `auto`. Respect the user's stopping point, including read-only requests.

| Command | Action |
| --- | --- |
| `setup` | [Build the root guide from project commands, conventions and configuration](references/setup.md). Run on explicit request. |
| `subagent` | [Switch the current task to delegation](#delegation) and continue its remaining work. |
| `repeat` | [Restate the goal and wait for confirmation](references/repeat.md). |
| `reframe` | [Teach the terms for the problem and rewrite the request using them](references/reframe.md). Explicit request only. |
| `principles` | [Derive and test project tradeoffs against decisions and exceptions](references/principles.md). |
| `goals` | [Define success for a project or subsystem and check how a metric could mislead](references/goals.md). |
| `research` | [Investigate a question or test a proposal against the current approach](references/research.md). |
| `wayfinder` | [Chart or resume a map of decisions too large for one session](references/wayfinder.md). |
| `grill` | [Settle open behavior and interaction decisions in rounds](references/grill.md). |
| `to-spec` | [Write a specification using the project's default storage or this invocation's override](references/planning.md#to-spec). |
| `to-tickets` | [Split a conversation, spec or plan into independently verifiable tickets and blockers](references/tickets.md). |
| `to-plan` | [Write a staged plan and initialize task, acceptance and review progress](references/planning.md#to-plan). Storage can be overridden again. |
| `create-verification` | [Create or complete a repository-local verification skill](references/verification.md#create-verification). |
| `maintain-verification` | [Check and update affected verification instructions or helpers](references/verification.md#maintain-verification). |
| `tdd` | [Drive a change through a failing public-behavior test](references/tdd.md). |
| `sharpen` | [Find shallow modules and leaky seams, then propose deepening candidates with evidence](references/sharpen.md). The chosen candidate goes to `architect`. |
| `architect` | [Trace callers, compare at least two interface designs and record the chosen shape in a spec before coding](references/architect.md). |
| `diagnose` | [Build a runnable failing signal for a hard bug, flake or performance regression before fixing it](references/diagnosing-bugs.md). |
| `implement` | [Check ticket readiness](references/tickets.md#implement-a-ticket). [Implement one task or an agreed spec](references/development.md#tdd-and-implement). [Run or resume a whole plan by stage](references/implement-plan.md). Only on explicit request (e.g. “按 plan 执行到 PR”), [deliver the reviewed commit through PR creation](references/plan-to-pr.md). |
| `verify` | [Run the project's verification for a change and record each check](references/verification.md#record-a-run), using a project `verify-*` skill when present. |
| `pr` | [Draft a PR from the diff and verification evidence](references/pr.md). |
| `review` | [Review the spec and project standards as separate axes](references/review.md). |
| `blast-radius` | [Find what a change could break beyond its diff and prove the fact its safety depends on by running code](references/blast-radius.md). Read-only on the project. |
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

**Explicit.** The modifiers above request delegation regardless of the automatic estimate. Singular and plural mean the same. The lead decides how many subagents to use, from one up. Route a new goal supplied after `$vibe subagent` as that goal with `with subagents`. A genuinely tiny request like a known label typo may stay with the lead.

**Mid-task.** On `$vibe subagent`, switch immediately for the rest of the active task. If the conversation identifies no clear unfinished task, ask which task to delegate before exploring the workspace. Reconcile the goal, limits, pending decisions, edits, valid checks and live assignments. Keep existing workers on their scopes and dispatch only uncovered work. Switching does not approve a pending decision, restart completed work or set a preference for later tasks.

Respect user and host limits throughout. If the host requires an explicit user request, invoking Vibe alone does not qualify. Use available workers within those limits or follow the command's local fallback. Report limits that affect an explicit request or required role. Never claim independent review without a fresh reviewer.

When delegating, the conversation lead sets the number of subagents by how the work divides, assigns the sizeable pieces and finishes small leftovers directly.

- Split independent questions or changes across agents and launch them together. Do a search or check that takes a few tool calls directly. For tightly coupled work, sequence investigation, implementation and verification across agents. Reuse or reassign workers as dependencies clear or new evidence arrives.
- Give each worker a bounded outcome, relevant procedure, read/write limits and evidence to return. Only the lead applies automatic delegation. Workers request further assignments through the lead unless explicitly assigned to coordinate a command's required roles. Parallelize independent work in the current checkout and serialize overlapping writes or shared test state.
- Reassign available workers as implementation gives way to integration, verification and repair. Give each shared file one writer at a time across checkouts. Keep the final independent reviewer fresh. In progress updates name active owners, results and the next blocker when useful.
- Supervise through findings, diffs and observed checks. Send sizeable gaps and repairs back to the worker that has the context and fix small ones directly. Do not redo or re-derive reported work. The lead resolves conflicts, brings open decisions to the user, tracks progress, checks the combined result and reports it to the user. Preserve command-specific roles, independent review and delivery permissions.

## Auto

Answer a simple question from evidence. For a small, settled local change, inspect the owner, make the smallest patch and exercise the affected entry point. Skip planning artifacts. Use TDD for requested or risky changes and regressions.

For compound goals, ambiguity, recovery or material risk, choose a [playbook](references/playbooks.md). For an existing plan [resume from current progress](references/implement-plan.md#resume-in-a-new-session). Use the table directly for a single clear workflow. Run setup, verification initialization, dependency installs, reframe, moonshot, no-comments and no-prose only on request.

For consequential choices, [reuse and trace decisions](references/decisions.md) in the project's own documents. Keep advice and draft-only work in chat. Save only within the requested scope.

## Working principles

1. Keep the user's required outcome distinct from optional work. Respect explicit deferrals. If a concrete dependency or binding constraint conflicts with one, explain why and pause only the affected work. Read applicable instructions, code, callers and tests. Resolve [domain ambiguity](references/domain-modeling.md) when it affects behavior. State consequential assumptions.
2. Make misuse harder. Prefer one owner and the [strongest effective constraint](references/constraints.md), from architecture and types through automated checks, tests and finally judgment. Keep changes scoped. For writes account for transactions, retries, concurrency and partial failure.
3. Make each slice independently checkable. At the cheapest suitable [entry point](references/verification.md#test-tiers), exercise the smallest case that shows the required outcome with optional work omitted. Then cover the remaining requirements and risks. Review the diff.
4. [Select checks by changed inputs](references/verification.md#select-checks-after-a-change). Claim only what [current observations](references/verification.md#record-a-run) establish. [Recover](references/recovery.md) within scope. Report remaining gaps.
5. Reduce future effort when actual friction warrants [a follow-up](references/playbooks.md#improve-the-next-run).

Preserve staged, unstaged and untracked work, existing callers and data. Use the current checkout unless asked otherwise. For requested worktrees prefer `.wt/` unless another location is specified. Respect separate limits on [planning writes](references/planning-storage.md), commits, push, PRs and release.
