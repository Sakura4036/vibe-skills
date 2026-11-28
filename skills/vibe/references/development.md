# Development commands

## Repeat and grill

- **Repeat.** Restate the user's goal, constraints, open decisions and an observable example of success. For an explicit `repeat`, wait for confirmation.
- **Grill.** Read the relevant code, tests and prior decisions to settle factual questions. Pick the unresolved decision that changes the most downstream behavior. Ask one concrete question, illustrate the tradeoff with a user scenario and offer a recommendation when evidence supports one. Carry the answer into the next question. Stop when scope, behavior at the boundaries and acceptance can be stated in the user's terms.
- When trying a UI would settle an interaction decision, build a small clickable prototype of the alternatives. Let the user try them and record their choice in [the local spec](planning.md#to-spec).

## Diagnose a bug

Reproduce the symptom through the affected entry point. Capture the triggering input, environment and first observable divergence, including timing for intermittent failures. Form competing explanations and choose a check that distinguishes them. Narrow the failing boundary before editing. For a performance regression measure a repeatable baseline with the same workload. After fixing the owning code, replay the original case and check the neighboring behavior the fix might affect.

## TDD and implement

- **TDD.** Read the agreed public behavior and [select its test tier](verification.md#test-tiers). Start with one example at the agreed seam. Run it and confirm it fails for the intended reason. Make the smallest change that passes, then add the next boundary case. Refactor with the focused tests green.
- **Implement.** Read the task or confirmed spec, inspect the owning code and callers, and identify observable acceptance. For a single task or one-session spec, implement and verify directly. Use existing tests and the project's verification entry point, run affected repository gates, then inspect the final diff against the request. Report the changes, test results and outstanding items. Follow the user's Git instructions. For a full local plan, [dispatch and accept each stage](implement-plan.md).

## Review, PR, and unslop

- **Review.** Establish the spec and comparison base. Include earlier commits, staged and unstaged edits and new files in the requested scope. Trace changed behavior from an actual caller to its observable result. For impact analysis, identify consumers outside the diff and exercise the contract they depend on. Check relevant project standards and failure paths. For each finding give a location, triggering input or sequence, expected and actual behavior, and impact. For independent acceptance of critical behavior, follow the [replay procedure](verification.md#independent-replay). Report coverage and missing evidence when there are no findings.
- **Separate review session.** When asked to review and finish, fix clear deviations in that session and verify them. For findings only, return the report. Bring proposed changes to the accepted spec to the user.
- **Findings from another model.** Check each claim against the spec, code and tests. Explain disagreements with evidence, fix confirmed issues, and return changes and new results for re-review. For an entire plan, follow the [independent review loop](implement-plan.md#review-the-whole-plan).
- **PR.** Verify the target, base and head, then read the full diff and actual test results. Draft a title and body covering the user-visible change, its reason, how it was verified and any outstanding checks or rollout decisions. Follow the repository's template. Commit, push and open or update a PR within the user's delivery instruction. The developer reviews the PR and authorizes merge and deployment separately.
- **Unslop.** Identify the reader and the action or decision the text supports. Replace vague claims with supported specifics, remove redundant openings and keep the author's terminology, voice, uncertainty, facts and citations. Compare the revised text with the source and return it in the requested format.
