# Development commands

Use the installed specialist named below. Follow the active host's skill invocation policy. Consult the installed instructions as reference when the host permits it. If invocation requires the user, use the local steps below and identify which specialist did not run. A missing skill can be reported without installing it during ordinary work.

## Repeat and grill

- **Repeat.** Use pstack’s `in-your-own-words` when available. In your own words, state the problem, intended result, constraints, and observable acceptance. For an explicit `repeat`, wait for the user's confirmation before changing anything. In ordinary implementation, proceed on a clear request and confirm material ambiguity before committing to a solution.
- **Grill.** Use Matt Pocock's `grilling`. Resolve facts from code first and bring the user the decisions that remain. Record the settled outcome in the conversation or the requested artifact.

## TDD and implement

- **TDD.** Use Matt's `tdd`. Read the repo's existing verification skill and [L1–L4 test rules](verification.md#test-tiers). Prefer public seams and a repeatable failing case. Implement the smallest behavior, rerun the same case, and keep listed checks green while simplifying.
- **Implement.** For one task, a single-session spec, or an agreed change, use Matt's `implement` within the requested scope. Exercise the change through its normal entry point and report the checks run. Keep commits and delivery within the user's instructions. When asked to execute or resume a whole local plan, follow [Implement a whole plan](implement-plan.md).

## Review, PR, and unslop

- **Review.** Use Matt's `code-review`. Determine the requested comparison and spec. For current edits, account for relevant staged and unstaged changes and new files. For a branch or PR, verify the base. Review standards and intended behavior, and return actionable findings with evidence. When a change affects a shared contract, also trace a consumer outside the diff and test the assumption its compatibility depends on. Use pstack’s `blast-radius` for an explicit impact review when available. Apply fixes when the user requests them.
- **Review and fix.** In a separate review session tasked with fixes, repair clear findings there and verify them. For findings brought back from another model, have the implementer check each against the spec, code and tests, explain its disposition, fix confirmed issues and provide the updated diff and results for another review. Close findings after re-review. Ask the user when a fix requires changing the spec. For a whole plan, use its [independent review loop](implement-plan.md#review-the-whole-plan).
- **PR.** Use Matt's `pr`. Verify the target, base and compare refs, diff, and test evidence. On the user's delivery instruction, commit, push and open or update the PR as requested. Describe what changed, how it was verified, and any rollout concerns. The developer reviews the PR. Merge and deploy each require an explicit instruction.
- **Unslop.** Use pstack's `unslop` if available. Preserve facts, claims, uncertainty, voice, terminology, and citations. Cut filler and artificial phrasing, keep concrete details, and check the rewrite against the source. Preserve the requested output format.

Sources. [Matt Pocock engineering skills](https://github.com/mattpocock/skills/tree/main/skills/engineering), [pstack in-your-own-words](https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md), [pstack unslop](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md).
