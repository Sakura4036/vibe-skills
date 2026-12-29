# Development commands

## Repeat and grill

- Follow [repeat](repeat.md) and wait for confirmation.
- Follow [grill](grill.md). Use [a runnable prototype](prototype.md) when trying an interaction or state model would settle the question. Carry confirmed behavior into [the spec at its selected authority](planning.md#to-spec).

## Diagnose a bug

Follow [diagnosis](diagnosing-bugs.md) from the failing signal through replay of the original scenario. Use the bundled human-loop helper only when a human action is required.

## TDD and implement

- With [delegation](../SKILL.md#delegation), assign caller and test discovery up front. Give each implementer a behavior to own through focused checks. Keep each red–green loop together. Delegate verification of the combined changes and reserve independent review for fresh agents.
- For a TDD loop read [the procedure and examples](tdd.md) before starting.
- When a change would require every caller to remember a new rule, check whether the owner can [enforce it directly](constraints.md).
- For a ticket [check readiness](tickets.md#implement-a-ticket) once before starting.
- For an important choice left to the implementer, [trace the decision](decisions.md) and return its rationale, affected callers and evidence with the change. Keep unsettled product choices with the user.
- **Implement.** Read the task, confirmed request or spec at its authority. Inspect the owner and callers, identify observable acceptance and preserve agreed [domain distinctions](domain-modeling.md). Resolve an ambiguous reference before changing it. Treat interfaces the spec confirmed as a contract: when implementing needs to change one, or the same workaround around it appears a second time, stop and [return to architect](architect.md#6-return-during-implementation) instead of patching. For a single task or one-session spec, implement and verify without a staged plan, using [TDD](tdd.md) when requested or when a regression or material risk needs new coverage. Run focused tests and affected type, lint and build gates regularly. Apply [bounded recovery](recovery.md) to failed checks. Review the final diff using [both review axes](review.md). For a plan task, return results to its lead or update its assigned [progress authority](progress.md). Task completion leaves combined acceptance to the lead. Report changes, actual results and outstanding items. Follow the project's test policy and the user's Git instructions. For a whole plan, [dispatch and accept each stage](implement-plan.md).

## Review, PR, and unslop

- Follow [the two-axis review](review.md).
- **Separate review session.** When asked to review and finish, fix clear deviations in that session and verify them. For findings only, return the report. Bring proposed changes to the accepted spec to the user.
- **Findings from another model.** Check each claim against the spec, code and tests. Explain disagreements with evidence, fix confirmed issues, and return changes and new results for re-review. For an entire plan, follow the [independent review loop](implement-plan.md#review-the-whole-plan).
- **PR.** Follow [the PR procedure and evidence structure](pr.md). For an explicit plan-to-PR endpoint, also follow [delivery and remote readback](plan-to-pr.md).
- Apply [the unslop rules](unslop.md).
