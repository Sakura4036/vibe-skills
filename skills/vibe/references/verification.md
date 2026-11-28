# Project verification

Use the project's existing verification skill and test selection rules first. Locate a project-local `verify-*` through the repository instructions and recognized skill roots. If several apply, use the one for the affected app or component, and clarify only when scope remains ambiguous. Follow the project test commands if a verification skill is unavailable.

## Test tiers

| Tier | Evidence |
| --- | --- |
| L1 · Unit | Deterministic decisions, state transitions, or error mapping in a small scope. |
| L2 · Integration | Real relevant collaborators for transactions, persistence, cache, or integration contracts. In-process HTTP and simulated DOM cover their own boundaries. |
| L3 · API or service end to end | The real network entry in an isolated environment with the dependencies the flow uses. Verify persisted effects separately when relevant. |
| L4 · Browser | The real user path through a browser. Full-stack acceptance uses the intended builds and real backend, with independent checks of persisted state where applicable. |

Match the tier to the guarantee and the repository's names. Prefer existing coverage, adding the smallest missing regression or critical contract check where needed. Assert observable results, rejections, and necessary side effects. Verify actual collection and execution. Report identified target, result, evidence, and blocked or skipped layers separately.

A focused unit test can establish a change confined to a filter function. If the change reaches page interactions, visible state, or frontend/backend behavior, drive the real page and check what the user sees. Extend verification when the actual edits reach beyond the planned scope.

## Create verification

Extend the verification skill for the affected app if present. For a new one, use the target project's established skill root, otherwise `.agents/skills/verify-<project>/` for Codex or `.claude/skills/verify-<project>/` for Claude Code. Give its `SKILL.md` a name and a description identifying the app and entry point. Check that the host can discover it, or report what was checked on disk if discovery is pending.

Read the project's launch configuration, contracts and existing harness. Write down the commands, working directories and stable selectors a fresh agent needs. Put the shared environment steps in `SKILL.md` and index the user journeys in `features/README.md` or the existing equivalent.

1. **Launch and doctor.** Start the intended build in a disposable environment, including its seed and test identity. Identify the instance and verify a usable initial state. Note which ports, profiles, accounts or stores each run owns. Serialize drives that share mutable state. Recheck the instance after an unexpected result.
2. **Drive.** For each feature, specify prerequisites, user actions, expected observations and known limitations. Derive the expected result from the accepted behavior. Include how to run any helper. Exercise the real entry point at the [required tier](#test-tiers).
3. **Evidence and cleanup.** Write the [run result](#record-a-run) to a fresh evidence location outside disposable state. Clean up only run-owned resources, including after a failure, and confirm the evidence still opens. Redact credentials and real user data before sharing.
4. **Qualify the recipe.** Run a representative journey end to end. For a new or materially changed recipe that verifies durable writes or another critical side effect, also challenge its decisive assertion. In an authorized disposable copy, introduce one plausible fault that preserves an earlier success signal. Keep the spec, recipe and expected behavior fixed. Run both versions with fresh data. Record the passing control and the first observation that fails on the faulty version. The challenge qualifies only when the user-facing assertion detects the introduced fault. An unrelated failure leaves the challenge inconclusive. If both pass, strengthen the observation and repeat both runs. If the control fails or the challenge is unavailable, record what remains unproven. Keep fault injection out of the target project's working changes and ordinary feature runs.

**Example — saving a note.** Enter a value unique to this run, save, leave the editor, reopen the same note from the list and compare its body to the entered value. For a persistence guarantee, also read through a fresh session or inspect the backing store as appropriate. To qualify this recipe, try a disposable version that acknowledges the save but discards the write. Both versions may show “Saved”. The reopened body must distinguish them.

## Record a run

Report the checkout revision and relevant working changes (or build identifier), entry point, initial state, action, expected and observed values, evidence location, and cleanup outcome. For multiple acceptance items, report them individually.

| Verdict | When to use it |
| --- | --- |
| PASS | The required action ran against the intended target and the observed result met its criterion. |
| FAIL | The intended target was reached and a required behavior demonstrably diverged. Identify the first mismatch. |
| BLOCKED | A prerequisite, driver or evidence failure prevented a trustworthy observation. Name the missing condition and the next check. |

Keep an observed product failure visible if another check is blocked. Record unexecuted journeys as pending. Use inspectable output suited to the surface, such as a browser trace and screenshot, CLI transcript or persisted value. Retain the first failed run when retrying.

## Independent replay

For a plan's critical user-visible behavior or side effect covered by a project recipe, give the fresh reviewer the accepted spec, candidate revision and working changes, target setup and recipe. Have it choose its own run data, use a fresh instance or reset state, and collect evidence in its own location. It should compare observations with the spec and record a verdict on the reviewed version. Earlier stage artifacts provide context. A critical replay that failed or was blocked remains open. If the candidate changes, rerun the affected observations on the revised candidate. For changes fully covered by a focused unit check, keep review at that scope.

## Maintain verification

For a full audit, reconcile the feature index with the current user-facing routes or commands and drive every mapped feature. For a named feature or diff, check the affected recipes. If there is no verification skill, point to `create-verification`.

Compare each recipe with its contract, inspect the harness, then drive the actual feature. When a stale command or selector stops the journey before the acceptance observation, retain the raw failure and mark product acceptance BLOCKED. Fix the skill or helper and rerun from a known state. Requalify a materially changed critical assertion using the [creation procedure](#create-verification). If the product violates the accepted behavior, preserve the assertion and report the regression. Record inaccessible features and their missing prerequisites. Finish with scope covered, verdicts, evidence after cleanup and any outstanding corrections. Publish only when requested.
