# Planning examples

Replace the example values with the target's facts. Preserve its existing document convention.

## Project default

Example `docs/agents/vibe-planning.md` for local planning:

```markdown
# Planning

Default storage: local
Local feature root: docs/vibe/features/
Active index: docs/vibe/index.md
```

For tracker planning, set `Default storage: tracker` and add the exact host/project, the existing client instructions and the canonical task-status location. For example, `Task status: task issue body, Progress section`; use a configured native workflow field instead when appropriate. A root guide links this document with the cue "Read before creating or resuming specs and plans."

## Local progress

Example plan `00-index.md`:

```markdown
# Notes save plan

Feature: 2026-11-28-notes-save
Artifact: plan
Storage: local
Authority: docs/vibe/features/2026-11-28-notes-save/00-index.md
Spec: spec.md, confirmed revision 1
Plan decision: confirmed
Endpoint: implement and review locally; no commits or publication

## Stages

| Stage | Status | Details |
| --- | --- | --- |
| S01 Save and reopen | doing | [Stage index](01-save/00-index.md) |

## Review

Status: pending
Candidate: not yet assembled
Findings: none recorded; review has not run
Next action: complete S01's fresh-process readback
```

Stage `01-save/00-index.md` owns task progress and acceptance:

```markdown
# S01 Save and reopen

| Task | Status | Result or next action |
| --- | --- | --- |
| [T01 Persist body](01-task-persist.md) | done | Focused write regression passed; evidence/run-01.txt |
| [T02 Wire command](02-task-command.md) | done | Command argument checks passed; evidence/run-02.txt |

## Combined acceptance

- [x] Create returns Saved. PASS on the combined build; evidence/create.txt.
- [ ] Reopen the same note in a fresh process and compare its body. Pending.
```

Both tasks are done. The stage remains doing because a combined acceptance item has not run. Task definition files contain their static acceptance requirements, without another live status table.

## Tracker layout

A spec issue contains the authoritative spec and its draft/confirmed version. A separate plan issue links it and names the progress locations:

```markdown
# Notes save plan

Feature: 2026-11-28-notes-save
Artifact: plan
Storage: tracker
Authority: <exact plan issue URL>
Spec: <exact spec issue URL>, confirmed revision 1
Task status authority: each task issue's Progress section
Stage acceptance and review authority: this issue
Plan decision: proposed
Endpoint: not yet requested

## S01 Save and reopen

Status: todo
Tasks: <T01 issue URL>, <T02 issue URL>
T02 is blocked by T01. Task status is read from those issues.

- [ ] Create a note through the real command and observe Saved.
- [ ] In a fresh CLI process, reopen and compare the body.

## Review

Status: pending
Candidate: not yet assembled
Findings: none recorded; review has not run
Next action: confirm the proposed breakdown
```

Each task issue identifies its feature/task ID, parent stage and plan, dependencies and deliverable. Its owned Progress section records todo/doing/blocked/done, actual verification evidence and next action. If a native field is the chosen status authority, omit the duplicated body status. The plan can keep this structure even when the tracker lacks native child issues or dependencies.
