# Specifications and plans

Resolve the target repository and read its instructions, current code, relevant tests and decisions. For **each** `to-spec` and `to-plan` invocation, follow [storage selection](planning-storage.md): explicit destination, existing artifact or feature choice, project default, then ask if still unset. Read the relevant local or tracker procedure before writing. A one-off override preserves the project default. Return the authoritative path or tracker URL.

## To spec

Synthesize the conversation and codebase evidence already gathered. Read relevant ADRs and [test ambiguous terms against concrete scenarios](domain-modeling.md). Follow linked research and Wayfinder answers. [Record or reference significant choices](decisions.md#record-once), separating findings from decisions. State which project outcome a requirement serves. Only agreed guarantees enter acceptance. Use agreed testing seams. When a proposed new seam would change acceptance, resolve that decision first.

For a new local feature, write `spec.md` under its [feature directory](planning-storage.md#local-files); honor an explicit path and existing project layout. For tracker storage, write or update the spec issue in the resolved project. Record its identity, authority and draft status. Update a referenced existing spec instead of creating a parallel copy. Use Matt's spec structure, scaled to the feature:

- **Problem statement.** The user's problem, current behavior and supporting evidence.
- **Solution.** Describe what must work for the user even if optional improvements are skipped.
- **User stories.** Cover the material actors, scenarios and boundaries, with an observable result for each. Use actor, action and benefit where useful.
- **Implementation decisions.** Agreed module responsibilities, public interfaces, schemas, interactions, compatibility and constraints. For a material invariant, name its owner and the [constraint](constraints.md) that prevents or detects misuse. Keep speculative file layouts out of the behavioral contract. Link existing source and ADRs; include a decision-rich prototype snippet when it states the decision more precisely than prose.
- **Testing decisions.** Agreed public seams, existing test examples and the verification layer for each material acceptance criterion.
- **Out of scope and further notes.** Distinguish agreed exclusions and deferrals from unresolved questions and assumptions.

Describe each material scenario in the project's domain language, from user action to observable outcome. Distinguish decisions from assumptions. Resolve material open requirements through `grill` when the user wants that discussion. Link related source, decisions and tests. Read back the saved content and its authority. A requested draft-only run returns the draft without publishing.

Return the spec for the user's confirmation before planning or building from it. Record confirmation against that spec version at its authority. If the user already confirmed this version, proceed within the requested scope. A later proposal to change accepted behavior returns to the user for a decision. Keep the accepted version identifiable and [trace replacements into affected work](decisions.md#follow-the-choice). Confirmation of one choice does not confirm a rewritten spec.

## To plan

Build from the accepted spec or confirmed decisions and inspect the actual implementation and verification entrances. Follow the same storage selection for this invocation; inherit the spec's feature choice unless overridden. Preserve the spec at its own authority when the plan uses another store. Use stages even for one task.

Apply the [slicing rules](tickets.md#slice-the-work) inside the requested stage boundaries. Preserve separately accepted stages such as pure logic followed by page integration. Reuse [existing tickets and status owners](tickets.md#save-and-read-back), including when the plan lives elsewhere. A plan can define its own tasks directly. No separate ticket publication or extra confirmation round is required.

Plan the smallest observable case of the required outcome first, leaving optional work undone. Trace each behavioral acceptance item to an agreed decision or an existing contract. Carry the same short scenario name, example or link into the relevant task and [observation](verification.md#record-a-run). Reuse existing IDs if helpful. Skip a separate coverage ledger. Apply the [open-choice check](domain-modeling.md#check-open-choices) to the overview, tasks and tests. Ask for the decision before the affected work needs it.

Lay out local artifacts as described in [local files](planning-storage.md#local-files).

- **Overview.** Use a local root index or a tracker plan issue. Link the confirmed spec version or record the decisions the user confirmed so a fresh session can find them. Record goals, non-goals, current evidence, target design, constraints, stage order and dependencies, file ownership, verification strategy and requirement coverage. Identify each artifact and its authority. Initialize the [stage and review progress](progress.md).
- **Stage.** Use a local stage index or a section of the tracker overview. Link its tasks and prior-stage dependencies. For each acceptance item, state the behavior, where to exercise it and the observable result that lets the lead start the next stage. Choose the [verification tier](verification.md#test-tiers), initialize its acceptance checkboxes and declare where task status lives.
- **Task.** Link or create one local definition file or tracker issue per independently verifiable change. Name its ID, parent stage, deliverable, blocking task IDs or “none”, expected files to edit and observable completion criteria. For existing tickets add stage membership and expected edits to the stage index or overview without rewriting the ticket. Include relevant interfaces, compatibility and failure paths. Point to exact test commands when known. Leave the test implementation to the implementer and note missing prerequisites. Keep live status only at its [declared authority](progress.md#local-authorities).

For a migration or multi-stage rollout, give each stage a runnable check before the next stage depends on it. Read back structure, content, IDs, dependency links, progress ownership and traceability to acceptance. Use the [examples](planning-examples.md) without copying placeholder values. Update the local active index when applicable. Return the proposed breakdown for inspection; record confirmation if already given. A separate implementation request is the entry to execution and can confirm the referenced proposed plan. Do not modify or close unrelated or parent issues as a side effect of planning.
