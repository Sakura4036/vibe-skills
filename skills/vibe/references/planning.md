# Specifications and plans

Resolve the target repository and read its instructions, current code, relevant tests and decisions. For **each** `to-spec` and `to-plan` invocation, follow [storage selection](planning-storage.md): explicit destination, existing artifact or feature choice, project default, then ask if still unset. Read the relevant local or tracker procedure before writing. A one-off override preserves the project default. Return the authoritative path or tracker URL.

## To spec

Synthesize the conversation and codebase evidence already gathered. Read the existing domain glossary and relevant ADRs. Use agreed testing seams; when a proposed new seam would change acceptance, resolve that decision before treating it as agreed.

For a new local feature, write `spec.md` under its [feature directory](planning-storage.md#local-files); honor an explicit path and existing project layout. For tracker storage, write or update the spec issue in the resolved project. Record its identity, authority and draft status. Update a referenced existing spec instead of creating a parallel copy. Use Matt's spec structure, scaled to the feature:

- **Problem statement.** The user's problem, current behavior and supporting evidence.
- **Solution.** The intended behavior from the user's perspective.
- **User stories.** Cover the material actors, scenarios and boundaries, with an observable result for each. Use actor, action and benefit where useful.
- **Implementation decisions.** Agreed module responsibilities, public interfaces, schemas, interactions, compatibility and constraints. Keep speculative file layouts out of the behavioral contract. Link existing source and ADRs; include a decision-rich prototype snippet when it states the decision more precisely than prose.
- **Testing decisions.** Agreed public seams, existing test examples and the verification layer for each material acceptance criterion.
- **Out of scope and further notes.** Exclusions, remaining questions and assumptions, distinguished from confirmed decisions.

Describe each material scenario in the project's domain language, from user action to observable outcome. Distinguish decisions from assumptions. Resolve material open requirements through `grill` when the user wants that discussion. Link related source, decisions and tests. Read back the saved content and its authority. A requested draft-only run returns the draft without publishing.

Return the spec for the user's confirmation before planning or building from it. Record confirmation against that spec version at its authority. If the user already confirmed this version, proceed within the requested scope. A later proposal to change accepted behavior returns to the user for a decision; keep the accepted version identifiable while a revision is proposed.

## To plan

Build from the accepted spec or confirmed decisions and inspect the actual implementation and verification entrances. Follow the same storage selection for this invocation; inherit the spec's feature choice unless overridden. Preserve the spec at its own authority when the plan uses another store. Use stages even for one task.

Use Matt's dependency graph and tracer-bullet approach within the accepted stage boundaries: prefer narrow, complete behaviors that can be demonstrated independently. A foundation-only task needs its own meaningful check and an explicit consumer dependency. Preserve separately accepted stages the user requested, such as pure logic followed by page integration. For a wide mechanical refactor that cannot land in vertical slices, sequence expansion, caller migration and removal, or give coupled tasks a final integrate-and-verify gate. Keep each task small enough for a fresh session.

Trace each behavioral acceptance item to an agreed decision or an existing contract. If two reasonable interpretations would give the user different results, keep the choice open and plan the shared cases. Ask for the decision before the affected work needs it. Check task definitions too: a proposed default in the overview can silently become a required test in a task.

```text
docs/vibe/features/<feature-id>/
  spec.md
  00-index.md
  01-<stage>/
    00-index.md
    01-task-<task>.md
```

- **Overview.** Use a local root index or a tracker plan issue. Link the confirmed spec version or record the decisions the user confirmed so a fresh session can find them. Record goals, non-goals, current evidence, target design, constraints, stage order and dependencies, file ownership, verification strategy and requirement coverage. Identify each artifact and its authority. Initialize the [stage and review progress](progress.md).
- **Stage.** Use a local stage index or a section of the tracker overview. Link its tasks and prior-stage dependencies. For each acceptance item, state the behavior, where to exercise it and the observable result that lets the lead start the next stage. Choose the [verification tier](verification.md#test-tiers), initialize its acceptance checkboxes and declare where task status lives.
- **Task.** Write one local definition file or tracker issue per independently verifiable change. Name its ID, parent stage, deliverable, blocking task IDs or “none”, expected files to edit and observable completion criteria. Include relevant interfaces, compatibility and failure paths. Point to exact test commands when known. Leave the test implementation to the implementer and note missing prerequisites. Keep live status only at its [declared authority](progress.md#local-authorities).

For a migration or multi-stage rollout, give each stage a runnable check before the next stage depends on it. Read back structure, content, IDs, dependency links, progress ownership and traceability to acceptance. Use the [examples](planning-examples.md) without copying placeholder values. Update the local active index when applicable. Return the proposed breakdown for inspection; record confirmation if already given. A separate implementation request is the entry to execution and can confirm the referenced proposed plan. Do not modify or close unrelated or parent issues as a side effect of planning.
