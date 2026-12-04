---
name: vibe
description: "My coding workflow: set up a repo, write specs and staged plans, find refactoring opportunities, design deep modules, implement or resume a plan, verify, review, open a PR and hand off, and ask Codex or Claude Code to consult, review, implement or verify inside that workflow. Use when the user invokes vibe or asks to plan, refactor, design a module or interface, execute a plan, verify, review or ship a change, or to ask or delegate to Codex or Claude. Keywords: spec, plan, sharpen, architect, refactor, architecture, interface design, handoff, review, ask Codex, ask Claude, second opinion, 写 spec, 拆 plan, 重构, 架构, 设计接口, 模块设计, 按 plan 执行, 执行到 PR, 交接, 代码审查, 问 Codex, 问 Claude, 第二意见, 交叉审查."
---

# Vibe

Use a named command when the user requests it as the first argument, such as `$vibe setup`. Otherwise use `auto`. If the user explicitly requests an unknown command, show the supported names and ask what they meant.

| Command | Action |
| --- | --- |
| `setup` | [Discover project commands, conventions and existing configuration and prepare the root guide](references/setup.md). Run on explicit request. |
| `repeat` | [Restate the goal and wait for confirmation](references/repeat.md). |
| `grill` | [Settle open behavior and interaction decisions in rounds](references/grill.md). |
| `to-spec` | [Write a specification using the project's default storage or this invocation's override](references/planning.md#to-spec). |
| `to-plan` | [Write a staged plan and initialize task, acceptance and review progress](references/planning.md#to-plan). Storage can be overridden again. |
| `create-verification` | [Create or complete a repository-local verification skill](references/verification.md#create-verification). |
| `maintain-verification` | [Check and update affected verification instructions or helpers](references/verification.md#maintain-verification). |
| `tdd` | [Drive a change through a failing public-behavior test](references/tdd.md). |
| `sharpen` | [Diagnose existing code: find shallow modules and leaky seams and report evidenced deepening candidates](references/sharpen.md). The chosen candidate goes to `architect`. |
| `architect` | [Design a deep module before its code: trace, sketch two or more interface shapes, compare, and record the chosen shape in a spec](references/architect.md). |
| `diagnose` | [Build a runnable failing signal for a hard bug, flake or performance regression before fixing it](references/diagnosing-bugs.md). |
| `implement` | [Implement one task or an agreed spec](references/development.md#tdd-and-implement). For a whole plan, [run or resume it stage by stage and update its authoritative progress](references/implement-plan.md). When the user explicitly asks to carry the plan through opening a PR (e.g. “run the plan through to a PR”, “按 plan 执行到 PR”), [deliver the reviewed commit](references/plan-to-pr.md). |
| `verify` | [Run the project's verification for a change and record each check](references/verification.md#record-a-run), using a project `verify-*` skill when present. |
| `pr` | [Draft a PR from the diff and verification evidence](references/pr.md). |
| `review` | [Review the spec and project standards as separate axes](references/review.md). |
| `ask` | [Ask Codex or Claude Code through its local CLI to consult, advise, review, review-fix, implement or verify](references/ask.md), briefed with this workflow. Other commands accept `with codex` or `with claude`. |
| `handoff` | [Write a portable handoff for a fresh session](references/handoff.md), including a plan's current stage and next action. |
| `retro` | [Review a session and improve the project's agent environment](references/retro.md). |
| `unslop` | [Edit prose for clarity while preserving the author's claims](references/unslop.md). |
| `auto` | Choose a route below. |

## Auto

- A clear local change goes straight to the smallest verifiable patch. For a hard bug, flake, or performance regression, [diagnose the failure](references/diagnosing-bugs.md) before implementing the fix. Add `tdd` when the user asks or a real regression or material risk needs a test.
- For a request to find architecture or module-design problems in existing code, [sharpen](references/sharpen.md) it; the chosen candidate goes to `architect`.
- For an open behavior or interaction decision, [grill the feature](references/grill.md) before writing the spec.
- When settled behavior needs a new module or a change to a shared interface and its shape is open, [architect](references/architect.md) it before writing the spec. A small local change still goes straight to the patch.
- For an accepted spec, use `to-plan` if the work needs **either** stage acceptance **or** multiple sessions. Otherwise implement the spec directly. Execute or resume an existing local or tracker plan (e.g. “execute the whole plan”, “按整个 plan 执行”) through the [whole-plan route](references/implement-plan.md).
- When asked to hand off, [write a portable handoff](references/handoff.md), including the current stage and next action for a plan, and return its path. The receiving session resumes the work.
- When the user names Codex or Claude as the one to answer, review, implement or verify, or invokes `ask`, [run an ask task](references/ask.md). Never delegate to another agent unasked.
- Route review, verification, PR drafting, and prose edits to their commands. For a standalone question, answer from evidence at the requested scope.
- For a retro after repeated rework, missed verification, or a recurring mistake, [review the session and improve its environment](references/retro.md).
- For planning commands, [resolve storage and authority](references/planning-storage.md) before writing; honor one-off choices without changing project defaults. For execution, read and update [one authoritative progress record per field](references/progress.md).
- Run setup, dependency installation and verification initialization on request. Read the linked instructions shipped with this skill for each command. Follow the requested scope for planning publication, other tracker writes, commits, pushes, PR creation and release.

## Before changing a project

Read the nearest applicable repository instructions, current code, callers, and tests. Consult both sides of a shared contract. State assumptions that can change the result. Preserve staged, unstaged, and untracked work. Use the current checkout by default. If a worktree is requested, prefer `.wt/` inside the repository unless a different location is specified.

Change the behavior in its owning module. Prefer an existing function, type, or file and keep unrelated cleanup out of the diff. Preserve existing callers and data unless a contract change is in scope. For writes, keep related checks and updates under one transaction owner where applicable, with external I/O outside the transaction. Account for partial failure, concurrency, and retry when they affect the result.

Use the [verification rules](references/verification.md#test-tiers) to pick the lowest-cost test that observes the guarantee. Exercise the affected entry point, inspect the output or resulting state and confirm the intended checks ran. Review the final diff and report what changed, which checks ran, and which layers remain unverified.
