# Ask: mode loops

Every task uses `--kind` values the helper accepts for its mode. "Agent" below means the delegated Codex or Claude Code session; "host" means you.

## ask

Write the question, required context and the answer you need, and send it as `--kind consult`. Check the answer and follow up only when facts need clarifying or the user's question is still open. Keep the agent's view separate from your own judgment when reporting.

One question and answer usually ends the task; up to two follow-ups are allowed. Do not ask more just to use the budget. When the user asks for more rounds, set `--max-followups` at `start`.

## advice

The first brief contains:

```text
Goal and open decision: ...
Constraints and success criteria: ...
Evidence, files, spec: ...
My proposal and reasons: ...
Known alternatives and uncertainties: ...
Verify independently and point out counterexamples, omissions, costs and better options.
Discuss only; do not edit files. Separate facts from assumptions.
```

Decide for each point whether to adopt, reject or investigate, with reasons. Follow up in the **same session** with evidence and counterarguments and ask the agent to reassess. Either side may change position.

Finish when the user's question has an evidenced recommendation. Report the agreed recommendation and reasons; list remaining disagreements honestly instead of forcing consensus. If three answers do not converge, report the open points to the user.

## Shared review preparation

Used by `review` and `review-fix`.

1. Pick the comparison point and paths from the task, as in [review](review.md#1-pin-the-fixed-point). By default cover the task's committed, staged, unstaged and untracked changes and exclude other tasks' work. The helper freezes the base to a full SHA and reuses it for re-reviews. Files added during fixes belong in scope; extend it explicitly with `scope` instead of leaving them out.
2. `--path` takes files or directories and repeats. Choose the smallest set that covers expected fixes. Each review turn regenerates the base-to-worktree, base-to-index and untracked patches. Give the agent the spec, applicable standards, cross-file behavior and verification records in the brief. When binaries, a huge diff or access limits prevent coverage, report that and split the check by logic; never truncate silently and claim a full review.
3. The first brief asks for the two vibe axes, **Spec** and **Standards**, plus correctness, regressions and missing required verification. Each finding needs a stable ID, priority, file and line, trigger, impact and required fix. A pure suggestion is `required: false, status: suggestion`.
4. Later briefs carry the previous finding list, fixes or rebuttal evidence and related verification results. Ask the agent to check the fixes and their effects, keep IDs, report new findings and state whether each old finding is closed. A dispute cannot be downgraded to a suggestion or dropped unilaterally.

Review turns are read-only. Tests that write caches or output run on the host, which passes the results, or in a fix turn. Never raise permissions because reading was blocked.

## review

```text
Agent review [review]
  ├─ no required findings → host checks diff and verification → report
  └─ findings → host verifies, fixes, runs related checks
                 → agent re-review 1 [review]
                 → host fixes and checks again if needed
                 → agent re-review 2 [review]
                 → pass, or stop and report to the user
```

Rebuttals, explanations and questions about updated code go into the next re-review brief and **use a re-review round**. Do not start extra code reviews under another name. Check each finding against code and evidence before fixing. When you think a finding is wrong, give your evidence and have the next re-review confirm; a dispute still open at the limit is reported as a dispute.

## review-fix

```text
Agent review [review]
  ├─ no required findings → host checks diff and verification → report
  └─ findings → agent fixes and runs related checks [fix]
                 → agent re-review 1 [review]
                 → agent fixes again if needed [fix]
                 → agent re-review 2 [review]
                 → pass, or stop and report to the user
```

Each fix brief lists the findings you confirmed, the allowed scope, unrelated work to preserve and the checks to run. After the agent returns, inspect the actual diff and verification evidence and rerun the relevant checks when needed. Anything you find goes into the next fix or re-review brief.

## implement

```text
Agent implements [implement]
  → host checks diff, changed_paths, out_of_scope; runs focused verification; reviews both axes
  ├─ acceptable → host records task result → report
  └─ confirmed findings → agent fixes [fix]
                           → host checks again
                           → agent fixes again if needed [fix]
                           → host checks → accept, or stop and report
```

Start with `--path` set to the task's write scope and `--verify-command` for the focused checks the agent may run. `--base` defaults to the current `HEAD`. The first brief names the task, its spec lines or plan stage, the acceptance surface, interfaces the spec fixed, and whether a failing test comes first (see [TDD](tdd.md)). Tell the agent to stop and report, not patch around it, when a confirmed interface must change; route that to [architect](architect.md#6-return-during-implementation).

After each turn, read the agent's report and compare it with the real diff. Run the verification yourself at the tier [verification](verification.md#test-tiers) calls for, then review the change on both [review axes](review.md). Send only confirmed findings back as `fix` turns. A test the agent says passed counts after you reproduce it or inspect its output.

## verify

```text
Agent runs checks [verify]
  ├─ pass → host checks evidence → report or record
  ├─ fail → host diagnoses and fixes → agent re-runs [verify] (at most 2 re-runs)
  └─ blocked → host reports the missing prerequisite
```

Pick the target and commands first, following [project verification](verification.md): a project `verify-*` skill's recipe, otherwise the project test commands for the affected scope. Pass every command with `--verify-command`; the brief gives the acceptance items, expected observations and any setup the agent must not change. The agent returns one structured entry per check with command, expected and observed values, verdict and evidence, plus the checked revision.

Verify turns must not edit project files; the helper blocks the task if the workspace changes. Codex runs with workspace-write and no network so tests can write caches; Claude Code gets only the listed commands. Browser journeys, network services and other checks that the sandbox cannot reach stay with you or come back `blocked`. Record results in the [run format](verification.md#record-a-run) at the task's progress authority.

## Pass and stop reports

Report a pass only when every confirmed required finding or failing check is closed, no dispute remains, and related verification passed. A clean CLI exit and the agent's `pass` never replace your check. List suggestions separately.

When stopping, report at least: unresolved issues and locations, the blocking or disputed reason, fixes and checks done, rounds used, the session ID and local evidence directory, and the next decision for the user. After the last allowed round, keep the current changes; do not add a "last quick fix" or rerun in a new session.
