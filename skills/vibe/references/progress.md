# Planning progress

The lead owns live plan progress. Implementers return their changes, checks, observations and blockers; they edit shared progress only when that write scope was explicitly assigned. Each task and status field has one declared authority. Read the authority on resume, then reconcile the checkout and evidence. Commits and handoffs supply history and missing context.

## Meaning of completion

| Record | States | Completion condition |
| --- | --- | --- |
| Task | `todo`, `doing`, `blocked`, `done` | Its agreed task-level checks actually passed on the delivered changes, with results linked. |
| Stage | `todo`, `doing`, `blocked`, `accepted` | All required tasks and acceptance items passed on the combined state, and the lead recorded acceptance. |
| Review | `pending`, `doing`, `changes_requested`, `passed` | A fresh reviewer covered the full requested change and confirmed closure or disposition of findings on the identified candidate. |

An acceptance checkbox is `[x]` only after its specified action ran and the observed result met the criterion. Keep `[ ]` for pending, failed or blocked items, with the verdict, first mismatch or prerequisite and next action alongside it. Task completion does not accept a stage; accepted stages do not pass review. Missing evidence remains pending. Keep earlier observations as history when reopening an item.

Record the candidate or checkout state that evidence covers. If a change invalidates a task result or acceptance item, reopen that item and the affected stage before advancing. A different review candidate returns review to pending until the reviewer records a disposition on the new candidate and affected checks are repeated. Preserve a passed result only when its scope still applies. Record the confirmed spec version; a proposed contract change waits for the user's decision.

## Local authorities

- The plan root index owns the ordered stage statuses, overall review status, findings and their closure, review candidate, requested endpoint and current next action. It links each stage index and the spec authority.
- Each stage index owns its task-status table and detailed acceptance checkboxes, observations and evidence. Link each task definition from its row. Keep blockers explicit.
- Each task file owns its deliverable, dependencies, expected edits and static completion criteria. Put live task status and results in its stage-index row, rather than maintaining another status field or completed checklist in the task file.

For a pre-existing standalone ticket adopted into a stage, point its row to the [existing status authority](tickets.md#save-and-read-back) instead of copying the status. A root stage status records the lead's acceptance decision; the detailed checkboxes are the observations behind that decision. The root links those observations rather than copying the task table or checkboxes. Use the [local example](planning-examples.md#local-progress).

## Tracker authorities

- The plan overview owns ordered stages, each stage's acceptance checkboxes/results and acceptance decision, plus overall review status, candidate, findings, endpoint and next action.
- Unless the overview explicitly links an existing ticket authority, each task issue owns its definition, dependencies, live status and task-level verification evidence. The overview links task issues without duplicating their editable statuses or task checklists.
- Use one documented native workflow field for a status when available; otherwise put it in an owned progress section of the relevant issue body. Name the chosen location in the plan. Do not maintain the same status in both a native field and body text. Host open/closed lifecycle is not sufficient evidence of verified work.

Mixed storage follows the authority for each artifact. A local plan may link tracker tasks whose progress lives only in those issues. A tracker plan may link a local confirmed spec. Any exception to the usual task-status location must be named by a pointer in the stage index or overview, so there is still one place to update.

## Update events

1. **Plan creation.** Initialize stage and task states to todo, acceptance boxes unchecked and review pending. Record storage authorities, the spec version and dependencies. Carry forward evidenced progress when revising an existing plan; do not reset it merely because the invocation changed storage defaults.
2. **Dispatch.** Mark the current stage doing and ready tasks doing before assigning them. Only tasks in the current stage whose blockers are verified done can start.
3. **Task return.** Inspect the returned changes and actual check results. Record done only at the task's completion condition. A missing prerequisite is blocked; a reproducible defect remains doing during an authorized repair, or blocked if work must stop. Keep its first failure visible and record the next action.
4. **Stage decision.** Record each [acceptance observation](verification.md#record-a-run) on the combined state. A checked box contradicted by the current observation or supported only by a proxy stays open until reconciled. Accept and advance only after all required items pass. Otherwise retain doing during an authorized repair or blocked when stopping, following [recovery limits](recovery.md).
5. **Review.** Record doing before independent review. Record changes_requested and findings when fixes are needed, then pending/doing for re-review on the revised candidate. Only reviewer-confirmed closure permits passed. If no independent reviewer is available, leave review pending and record the blocker.
6. **Handoff or delivery.** Read back progress and update the next action. Mark the requested endpoint completed only when its acceptance, review and any delivery gates are satisfied. Merge and deployment each need separate authorization. When merge is requested, [check the gates and reconcile results](plan-to-pr.md#authorized-merge) before recording delivery.

Read back changed local files or tracker fields after updating. A failed status write or readback leaves a pending progress update; preserve the new observation in a clearly dated checkpoint and reconcile the authority before scheduling dependent work. That checkpoint is a recovery record, not another live ledger.

## Resume and older plans

Read the authority map and current plan first, then inspect the actual code, working changes and linked evidence. Recheck the accepted spec version and [decisions in force](decisions.md#follow-the-choice) even when all stages and review show passed. A replaced decision can invalidate evidence without changing the code. Hold affected work or delivery until reconciled. Reopen invalidated items within scope, otherwise report what remains stale. Reuse still-applicable results and start at the first unfinished task, acceptance item or review. An old handoff or commit must not overwrite newer live progress.

For an older plan without progress fields, reconstruct only what actual evidence establishes from task output, handoff and detailed commits. Add the minimal index records in its existing location when authorized to maintain plan progress; keep unsupported items unchecked. Preserve existing definitions and paths. A complete stage commit can establish a missing accepted boundary, but a commit message alone is not proof that an unrecorded check ran.

When review or acceptance is tied to committed code, keep mutable planning progress outside that code candidate, using a separate authorized record location or a clean export of the code under review. Identify which planning-only changes were excluded. Changes to task requirements or spec content change the review scope and need a new disposition. Keep the [delivery record](pr-ci-resume.md#recover-the-remote-state) at one declared location; handoffs and PR bodies link or quote dated observations rather than becoming additional live progress stores.
