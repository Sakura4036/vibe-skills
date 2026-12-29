# Decisions in project documents

Use this when a real alternative would change a user's experience, a contract, data, a dependency or a module boundary, or when reversing the choice would be costly. Keep routine implementation details in the code. A small change needs no new paperwork.

## Find the current decision

Follow project guidance to the relevant principle, goal, spec, glossary, ADR or ticket. If there is no pointer, check the nearest project or subsystem docs, including `docs/agents/`. Check scope, exceptions, revision and any replacement. Compare with callers and tests. Code shows what runs today. A confirmed decision establishes intent. Report drift between them. Reuse an applicable decision without interviewing the user again.

For a conflict, show the case where the answers differ. Investigate facts yourself. Leave unresolved preferences, exceptions and changes to accepted behavior to the user. Pause only the dependent work. An agent may decide within delegated scope. A recommendation, silence, or approval of an existing behavior cannot authorize a change.

## Record once

Use the current document or tracker that owns this choice. Follow the user's limits and the project's [storage rules](planning-storage.md#authority-and-identity). During discussion, advice or read-only review, give the proposed entry and its location in chat. A request to save one artifact permits links there, not edits to every document it cites. After a write, [check the links and downstream effects](#follow-the-choice).

- Keep a recurring tradeoff or success criterion at its project or subsystem source. A feature can apply it without creating new policy.
- Put a feature choice in its spec or originating ticket. If a [Wayfinder](wayfinder.md) resolution or an existing ADR already owns it, cite that answer by title and stable link. Keep a testable requirement in the spec.
- For a lasting architectural choice follow the project's [ADR convention](domain-modeling.md#architecture-decisions). When no spec exists, the confirmed decision can live in the existing plan overview. Never require a separate ledger.

Use the project's format. A few sentences under a stable heading suffice. State what was chosen and why, cite the relevant goal, principle or evidence, and name the credible alternative and why it lost. Attribute the call to the user or agent with its source or revision. Flag difficult reversals, affected consumers or accepted risks. Distinguish a proposal from a confirmed choice and from an agent's delegated call. Leave unknowns visible.

## Follow the choice

Carry the title or link into the dependent task and its acceptance example. At the existing [progress owner](progress.md), connect the actual change and verification evidence to that example. Keep implementation, verification and review independent of confirmation. Use exact revisions when available. Only the user can authorize release.

On a correction, trace which choices, callers and checks depend on it. Keep the accepted version in force until the replacement is confirmed. Then identify what it supersedes and why, preserve the old rationale and make the current answer discoverable from the old reference. Reconcile affected work and reopen invalidated evidence under the [progress rules](progress.md#meaning-of-completion). Report any records outside write scope that still need reconciliation.

Read back saved entries and follow their links. On a later run update the same choice or link its replacement. To trace a decision for the user, lead with the current answer, who chose it and why, then the affected work, observed results and gaps. Flag contradictions and missing evidence.

**Example.** In the search spec, “Latest query wins” records the user's choice to discard late responses. Cancelling requests alone lost because a response can already be in flight. A task links that heading. Its acceptance row links the change and the replay where B finishes before A and only B appears. The replay says nothing about a reduction in billed work.
