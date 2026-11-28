# Local specifications and plans

Resolve the target repository and read its instructions, current code, relevant tests, and decisions before writing. Use the paths below as defaults and honor the target's path and document-index rules. If a requested path conflicts with a strict project rule, surface the actual conflict and resolve it before writing.

## To spec

Write `docs/vibe/specs/YYYY-MM-DD-<slug>.md`. Use a short topic slug and the user's local date. Update a specified existing spec when the task is a revision. State:

- Problem, current behavior and evidence, goal, and scope.
- User-visible behavior, scenarios, and affected public contracts.
- Relevant constraints, decisions, compatibility, and open questions.
- Observable acceptance criteria with a verification layer for each material behavior.

When available, consult Matt’s `to-spec` for user stories, domain terms, and observable test boundaries. Its tracker publishing and labels belong to an explicit tracker request. Distinguish decisions from assumptions. Resolve material open requirements through `grill` when the user wants that discussion. Keep the spec local and link related source, decisions, and tests. Check the final path, links, and content.

## To plan

Build from the accepted spec or decisions and inspect the actual implementation and verification entrances. Use a staged tree even for one task.

```text
docs/vibe/plans/YYYY-MM-DD-<slug>/
  00-index.md
  01-<stage>/
    00-index.md
    01-task-<task>.md
```

- **Root index.** Link the spec if present. Record goals, non-goals, current evidence, target design, constraints, stage order and dependencies, file ownership, verification strategy, and requirement coverage.
- **Stage index.** Link the tasks and the stages this one depends on. For each acceptance item, state the behavior, where to exercise it, and the observable result that lets the lead start the next stage. Choose the [verification tier](verification.md#test-tiers) that can show that result.
- **Task.** Write one local file per independently verifiable change. The file serves as its ticket. Name its deliverable, blocking tasks (or “none”), expected files to edit, and observable completion criteria. Include relevant interfaces, compatibility and failure paths. Point to exact test commands when known. Leave the choice of test implementation to the implementer and note any missing prerequisites.

For a migration or multi-stage rollout, apply pstack’s `principle-sequence-verifiable-units`: give each stage a runnable check before the next stage depends on it. Verify structure, required content, links, and traceability to acceptance criteria. Keep writes local. A separate implementation request is the entry to executing the plan.
