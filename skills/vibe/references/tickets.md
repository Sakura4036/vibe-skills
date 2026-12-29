# To tickets

Use tickets for independently assignable work. A [plan](planning.md#to-plan) adds stage order, combined acceptance and whole-change review. Either can come first. A ticket already filling a plan task is that task. [Wayfinder questions](wayfinder.md) resolve uncertainty. Link their confirmed answers from the work they enable.

## Gather context

Read the conversation, referenced spec or plan, and the full body, comments and relevant fields of any named issue. Follow [storage and tracker rules](planning-storage.md) for access, identity and writes. Check the code, tests, [domain vocabulary](domain-modeling.md) and ADRs. Distinguish a stakeholder's suggestion from an accepted decision. Draft from a conversation without forcing a spec or plan. Keep unresolved product choices explicit and affected work unready.

## Slice the work

- Prefer a narrow behavior through all necessary layers with a demo or check a fresh implementer can run. Split by user outcome. Put enabling refactoring first only when it simplifies the change and has an equivalence check and a consumer.
- For a wide mechanical change that cannot land vertically, expand with the compatible form, migrate callers in independently green batches, then remove the old form after every batch. If even batches cannot stand alone, identify the shared integration boundary and a final integrate-and-verify ticket blocked by every batch.
- List only genuine prerequisites by ID or “none”. Check for missing references, cycles and conflicts with stage order. A shared edit can require scheduling without creating a product dependency. Mark which work can start given actual blocker evidence, open decisions and any stage gate.

Apply the [open-choice check](domain-modeling.md#check-open-choices) to every proposed acceptance criterion, including in chat. Keep dependent slices blocked until the specific decision is made.

## Confirm the breakdown

Show a numbered proposal with title, delivered behavior and blockers per ticket. Ask about size, missing or unnecessary dependencies and merges or splits. Iterate until approved. A draft-only request ends with the proposal. Reuse an already approved breakdown. Permission to split work alone leaves tickets unpublished. For an approved request to save or publish, resolve the destination for this invocation and honor holds.

## Save and read back

Create blockers first. For each ticket include feature and ticket ID, authority, parent/source link and confirmed decisions, what to build, observable acceptance and blockers. Use an existing project template. Omit speculative layout and implementation code unless a prototype captured an essential decision. A plan may also require expected edits for scheduling.

- **Local standalone.** One file per ticket under the project's chosen location or `<feature>/tickets/01-<slug>.md` in dependency order. The file owns progress unless the project already has a task authority.
- **Tracker.** One issue per ticket. Use native blocking edges where supported, otherwise list exact blocking IDs and links. Use configured sub-issue relationships and ready labels only when appropriate and authorized. Preserve parent content and lifecycle. After a timeout reconcile by stable ID before retrying.
- **With a plan.** Reuse matching task definitions, stable IDs and progress. Create only missing approved slices at the declared authorities. Link existing standalone tickets when adopting them into a plan and point to their existing status owner as an explicit exception. For new local plan tasks the stage row owns status. For tracker tasks the issue owns it. Reconcile proposed changes to dependencies or scope with the plan first, reopening only affected checks. Never create a second mutable checklist.

Read back each saved item and its edges. Return locators, verified ready work and remaining blockers. Publishing tickets leaves implementation to a separate instruction.

## Implement a ticket

Check the parent and type first. Never dispatch a [Wayfinder question](wayfinder.md#continue-a-map) as implementation, even when its type is `task`. Explain which decision it unblocks. Continue the map only when requested.

Read the ticket's current authority, confirmed requirements, discussion, plan membership and blocker evidence. A closed issue or ready label alone cannot prove a dependency. Respect stage acceptance and [progress ownership](progress.md). If clear to start, continue at the implementation step in [development](development.md#tdd-and-implement), verify its behavior and return results to the lead or update the authorized status owner. Leave siblings, stage acceptance and parent closure alone.
