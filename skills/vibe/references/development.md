# Development commands

## Repeat and grill

- **Repeat.** Follow [repeat](repeat.md), then wait for confirmation.
- **Grill.** Follow [grill](grill.md) to work the decision tree in rounds. Use [a runnable prototype](prototype.md) when trying an interaction or state model would settle the question. Carry confirmed behavior into [the spec at its selected authority](planning.md#to-spec).

## Diagnose a bug

Follow [diagnosis](diagnosing-bugs.md): establish a runnable failing signal, minimise it, test competing predictions, then fix and replay the original scenario. Use the bundled human-loop helper only when a human action is required.

## TDD and implement

- **TDD.** Read [the TDD procedure and examples](tdd.md) before the loop. Reuse agreed seams and progress through one failing behavior at a time.
- **Implement.** Read the task or confirmed spec from its local or tracker authority, inspect the owning code and callers, and identify observable acceptance. Resolve an ambiguous reference before changing it. Treat interfaces the spec confirmed as a contract: when implementing needs to change one, or the same workaround around it appears a second time, stop and [return to architect](architect.md#6-return-during-implementation) instead of patching. For a single task or one-session spec, implement and verify directly, using [TDD](tdd.md) when requested or when a regression or material risk needs new coverage. Run focused tests and affected type, lint and build gates regularly. Review the final diff using [both review axes](review.md). For a task belonging to a plan, return results to its lead or update its assigned [progress authority](progress.md); task completion does not accept the stage. Report changes, actual results and outstanding items. Follow the project's test policy and the user's Git instructions. For a whole plan, [dispatch and accept each stage](implement-plan.md).

## Review, PR, and unslop

- **Review.** Follow [the two-axis review](review.md), keeping Standards and Spec findings separate.
- **Separate review session.** When asked to review and finish, fix clear deviations in that session and verify them. For findings only, return the report. Bring proposed changes to the accepted spec to the user.
- **Findings from another model.** Check each claim against the spec, code and tests. Explain disagreements with evidence, fix confirmed issues, and return changes and new results for re-review. For an entire plan, follow the [independent review loop](implement-plan.md#review-the-whole-plan). To get findings from Codex or Claude Code directly, run an [ask review](ask.md).
- **PR.** Follow [the PR procedure and evidence structure](pr.md). For an explicit plan-to-PR endpoint, also follow [delivery and remote readback](plan-to-pr.md).
- **Unslop.** Apply [the reused prose rules](unslop.md), preserving facts, terminology and citations.
