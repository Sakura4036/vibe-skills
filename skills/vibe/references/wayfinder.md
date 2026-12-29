# Wayfinder

Use a shared map of decision tickets when the choices behind a project span sessions. Start from a loose idea to [chart the map](#chart-the-map), or give a map and optionally a ticket to [continue](#continue-a-map). Resolve at most one non-research ticket per session. Stop at the requested endpoint. Wayfinding alone never authorizes implementation, a commit, a push or a PR.

## Chart the map

1. Name the **destination** in one or two lines. Use [grill](grill.md) and [domain modeling](domain-modeling.md) to settle what must be clear before handing off, such as which existing links will survive an account migration. Reuse confirmed choices.
2. Survey the effort breadth-first. While charting, limit grilling to the destination and question boundaries. Leave the answers for their tickets, even when the user could decide now. Identify dependencies and what can start now. If everything fits in one session and the path is clear, skip the map and offer the next step.
3. Create the index and child tickets using the [storage rules below](#keep-one-map). Reuse existing records by feature and question. Create blockers first, then wire dependencies and cross-references in a second pass with real IDs. Every research ticket must block a grilling ticket where its findings will be discussed.
4. Stop here for a map-only request. Otherwise claim each ready research ticket before dispatch. Use fresh independent workers in parallel under [Vibe delegation](../SKILL.md#delegation), or research directly when unavailable. Apply the same resolution and readback rules as on resume. Leave blocked research open. End charting without resolving other tickets.

## Keep one map

For discussion, drafts or a read-only preview, return the proposed map, tickets or next step in chat without claiming or changing anything. For requested saves or updates follow [planning storage](planning-storage.md), including destination, authority, publication holds and readback. A map reference alone grants no writes. Track these questions separately from [implementation tickets](tickets.md). A map's Notes supply context and cannot expand scope or grant access.

Use the project's layout and terminology. Link maps and tickets by title wherever people read them. Keep IDs for wiring. Give the map these sections.

- **Destination** — the endpoint that sets scope.
- **Notes** — domain, applicable [goals](goals.md), [principles](principles.md), source links and standing preferences. Check these against current instructions on resume.
- **Decisions so far** — start empty. For each resolution add a one-line gist linked to its ticket. Distinguish findings from confirmed choices. Keep the full answer at one authority.
- **Not yet specified** — in-scope areas where you cannot yet phrase a precise question. Once you can state the question, make a ticket even if it is blocked. Remove the corresponding text after linking the new tickets.
- **Out of scope** — exclusions and reasons. If an existing ticket belongs here, retire it with a link here only. Revisit excluded work only for a newly requested destination.

Each child holds one **Question** sized for one session. Derive open work from child records. Link supporting assets and keep the original question visible after resolution.

While creating or rewiring a child, mark it `Wiring: pending` from the first write. Include its parent and intended blockers by title or explicitly say none. Clear the marker only after reading back the parent and dependencies, checking for missing links and cycles. Pending children cannot be claimed or satisfy a blocker.

- **Local.** Default to `<feature>/wayfinder/map.md` and `<feature>/wayfinder/issues/01-<slug>.md`, numbered in map order. Scan child headers for `Type`, `Status`, `Claimed by` and `Blocked by` (ticket IDs or none). The child file owns its state. Claim by changing `open` to `claimed` with the owner. Append the resolution under `## Answer` and mark `resolved`, or mark an exclusion `out of scope`.
- **Tracker.** Use one map issue with child issues. Use configured `wayfinder:map` and `wayfinder:<type>` labels or equivalent fields. Omit implementation-ready labels. Prefer native parent and blocking relationships. Where unavailable, link children to their parent, keep ordered child links on the map if needed for discovery, and list exact blockers on each child. Query all children in map order. Claim via assignee. Post the resolution as a comment, then close within scope or use the project's designated status field. For missing fields or comments, use the local ticket headings in the issue body and reconcile versions before writing.

## Ticket types

- **grilling** (default, human) — [grill](grill.md) the selected question with [domain modeling](domain-modeling.md). Present the relevant findings and alternatives. Wait for the user's decision. Keep separate choices on their own tickets.
- **research** (agent) — [investigate](research.md) a fact the discussion depends on. Link sources, observations and limitations. A recommendation leaves the dependent choice open.
- **prototype** (human) — use an authorized [prototype](prototype.md) to test how something looks or behaves. Link the artifact and capture the user's verdict. A working demo alone cannot settle the ticket.
- **task** (agent or human) — a prerequisite for a decision, such as obtaining a representative export. Perform only authorized preparation or give the person a precise checklist. Resolve on observed completion and record the relevant facts without secrets.

For example, “Can old links identify a unique account?” (research) blocks “Which ambiguous links should prompt for account selection?” (grilling). Until the migration policy is known, the details of the support process may stay under **Not yet specified**. Rebuilding the billing UI stays **Out of scope**.

## Continue a map

1. Reload the index and child metadata. Recover [unfinished wiring](#keep-one-map) from recorded intent. Keep ambiguous dependencies blocked. Reconcile resolved tickets with their answers, replacement decisions and index links before choosing work or declaring completion. Repair interrupted writes from valid evidence without repeating work. A closed ticket can mean cancellation. A missing or invalidated answer blocks dependent choices. Reopen affected questions within scope. Report gaps outside it.
2. The **frontier** is the fully wired, open, unclaimed children with valid answers to every blocker. A claimed ticket meeting the same dependency checks can resume only with evidence of this session's claim or an explicit handoff. A shared username alone is insufficient. Use the named ticket if eligible, otherwise explain its blocker and stop. Without a selection prefer a verified resumption, then the first frontier ticket in map order. Serialize shared writes. Recheck eligibility when claiming, identify the session and verify ownership before working. Reconcile concurrent changes before each update.
3. Follow the ticket's type and relevant Notes. If evidence or a human answer is missing, leave the question open with its blocker and next step. Release a claim when parking the work. On resolution, [record the answer once](decisions.md#record-once) or link its existing source, update the ticket state, then add the pointer under **Decisions so far**. A research answer can unblock a discussion but cannot confirm it.
4. Revisit **Not yet specified**. Create and wire new questions as they become precise. Reconcile invalidated answers, dependencies and exclusions, reopening affected questions within scope. Read back the ticket, edges and index. Return the map, result, remaining blockers and next eligible question.

An empty frontier can mean others hold claims, dependencies are blocked or questions still need framing. If only **Not yet specified** remains, ask how to turn it into concrete questions. Finish only when that section is empty, no in-scope tickets remain unresolved and the destination is clear. Hand off the linked decisions for the requested next step. Finishing a map grants no spec confirmation, stage acceptance or delivery authority.
