# Implement a whole plan

You are the lead agent. Read the plan index, its accepted spec (or the confirmed decisions recorded there), and the current stage. Each task file is a local ticket. Capture the starting Git ref and existing working-tree changes so the final reviewer can identify the plan's full diff. If you are resuming a plan, recover the original comparison point from the handoff or stage history.

Select the endpoint from the user’s instruction. “按整个 plan 执行” uses ordinary stage acceptance. When the user explicitly asks to execute the plan through opening a PR, apply [plan-to-PR delivery](plan-to-pr.md) from preflight through handover. On resume, recover that instruction and its limits from the handoff. A plan mentioning a future PR does not grant publication authority.

## Resume in a new session

Read the plan first. If plan-to-PR delivery reached a push, PR creation or CI wait, [recover live PR state and checks](pr-ci-resume.md#recover-the-remote-state) before repeating work. Otherwise use the available stage record.

- **Handoff during a stage.** Read the handoff and inspect the referenced edits, including uncommitted files. Resume at the first unfinished task or acceptance item. If the code is ready and the browser check is pending, start with the browser check.
- **Handoff after acceptance.** Check that the accepted changes reached this checkout, including files that were untracked at handoff. Recover missing changes from the original checkout when available and verify the affected item. Keep results that still apply and continue with the next unfinished stage. After the final stage, check whether the recorded review covers the current changes, then resume any outstanding review or the requested delivery.
- **Stage commits only.** Match the stage commit to its acceptance results and remaining issues. Check later commits and local changes for edits that invalidate those results. Recheck affected or unsupported items before advancing. If the history ends mid-stage, recover the handoff when available and finish the outstanding items. Resume from the last accepted boundary that still holds in this checkout.

## Dispatch the current stage

1. Identify ready tasks from their blocking dependencies. For older plans, infer blockers and files to edit from the task text and current code. Where independence is unclear, run the tasks in sequence.
2. Assign each task to an implementer subagent. Point it to the spec, stage, task file and [single-task implementation rules](development.md#tdd-and-implement). Pass its write scope, acceptance surface, test scope and Git instructions explicitly. In the shared checkout, workers return their diff and results to the lead. The lead owns stage records and authorized commits or delivery.
3. Use the current checkout. Run ready tasks concurrently only when their write sets are disjoint, including shared tests and fixtures. Serialize tasks that touch the same file. If an implementer discovers it needs a file another task owns, have it report that before editing the file and reschedule the overlapping work. Create worktrees only on explicit request. Before parallel live checks, confirm each run owns its test state. Schedule shared-instance checks in sequence.
4. Collect each task's changes, checks actually run, observed results and open issues. As blockers finish, dispatch newly ready tasks **in this stage**. If the host cannot launch subagents, report the limitation and offer the task pointers for a separate session.

## Accept the stage

As lead, inspect the combined changes. For each acceptance item, match the expected outcome to evidence from the combined state. Reuse applicable results and run any missing or invalidated checks. A real-page criterion needs an observed action and visible result on the intended build. Expand coverage if the changes reached further than planned.

When every item passes, record the boundary and proceed directly to the next stage. For explicit plan-to-PR delivery, use the [stage recovery rules](plan-to-pr.md#recover-a-stage). In ordinary execution, if an item fails or remains blocked, stop before the next stage and tell the user which result was expected, what happened, and what is needed. Bring any required spec change to the user for a decision.

## Leave a record

At each accepted boundary, record the stage, delivered behavior, actual acceptance results and outstanding issues. Use detailed stage commits when commits are authorized and chosen for the record. Otherwise write a handoff the next session can read and give its path. Link to the plan and evidence, identify the checkout and original review base, and name the next stage or pending review.

You can hand off **mid-stage**. Settle or pause active assignments first. Write a handoff in the plan directory or the project's designated handoff location and return its path. Include the checkout, original review base, stage and task, edited paths, check results, outstanding acceptance items and the next action. A commit-only handover requires a fully accepted stage boundary.

## Review the whole plan

For plan-to-PR delivery, [prepare the exact candidate](plan-to-pr.md#review-the-candidate) first. After the last stage passes, launch a fresh reviewer subagent. Give it the accepted spec, plan, original comparison point, scope of any pre-existing edits, and stage evidence. Have it use [code review](development.md#review-pr-and-unslop) on all plan changes, including committed, uncommitted and new files. For critical behavior covered by a project recipe, request an [independent replay](verification.md#independent-replay) on the reviewed version. Ask for findings tied to the intended behavior or repository standard.

Assign confirmed findings to implementer subagents for fixes and regression coverage. Recheck affected acceptance items. Send the revised changes, test results and findings back to the reviewer. Close each finding when the reviewer confirms the fix or agrees with its evidence-based disposition. If a finding requires a spec change, ask the user. If an independent reviewer is unavailable, hand off the diff and evidence for review and mark it pending.

Record the review outcome and which changes it covers. If the last handoff still names review as its next action, replace that instruction with the current status and any remaining work. Keep earlier stage results as history. For explicit plan-to-PR delivery, [check the hosted PR and hand it over](plan-to-pr.md#hand-over-the-pr). Otherwise report limitations and follow the user's [PR and delivery instructions](development.md#review-pr-and-unslop).
