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

Follow the [creation procedure](create-verification.md) and its bundled feature-map examples. It covers repository discovery, launch, doctor, user journeys, helpers, evidence, cleanup and an end-to-end run of the generated skill. Reuse an existing project verification skill when present.

## Qualify a critical assertion

For a new or materially changed recipe that verifies durable writes or another critical side effect, challenge its decisive assertion. In an authorized disposable copy, introduce one plausible fault that preserves an earlier success signal. Keep the spec, recipe and expected behavior fixed. Run both versions with fresh data. Record the passing control and the first observation that fails on the faulty version. The challenge qualifies only when the user-facing assertion detects the introduced fault. An unrelated failure leaves the challenge inconclusive. If both pass, strengthen the observation and repeat both runs. If the control fails or the challenge is unavailable, record what remains unproven. Keep fault injection out of the target project's working changes and ordinary feature runs.

**Example — saving a note.** Enter a value unique to this run, save, leave the editor, reopen the same note from the list and compare its body to the entered value. For a persistence guarantee, also read through a fresh session or inspect the backing store as appropriate. To qualify this recipe, try a disposable version that acknowledges the save but discards the write. Both versions may show “Saved”. The reopened body must distinguish them.

## Record a run

Keep proof beside the behavior it supports. For a small change one sentence in chat suffices, e.g. “Empty input through the patched CLI produced zero bytes as expected.” For a plan, use the existing acceptance line or link its run once. Reuse a scenario name, example or existing ID. No new IDs, files, fixed syntax or duplicate checklist required.

For each material item compare the agreed outcome with the actual observation. Share common setup once. For durable, critical or handed-off results include the candidate and working changes or build, entry point, relevant initial state, evidence location and cleanup when applicable. Distinguish a first failure from the current replay. A stale, missing or contradictory result needs reconciliation before it can support PASS. A zero exit code alone cannot establish zero output.

| Verdict | When to use it |
| --- | --- |
| PASS | The required action ran against the intended target and the observed result met its criterion. |
| FAIL | The intended target was reached and a required behavior demonstrably diverged. Identify the first mismatch. |
| BLOCKED | A prerequisite, driver or evidence failure prevented a trustworthy observation. Name the missing condition and the next check. |

Keep an observed product failure visible if another check is blocked. Record unexecuted journeys as pending. Use inspectable output suited to the surface, such as a browser trace and screenshot, CLI transcript or persisted value. Retain the first failed run when retrying.

## Independent replay

For a plan's critical user-visible behavior or side effect covered by a project recipe, give the fresh reviewer the accepted spec, candidate revision and working changes, target setup and recipe. Have it choose its own run data, use a fresh instance or reset state, and collect evidence in its own location. It should compare observations with the spec and record a verdict on the reviewed version. Earlier stage artifacts provide context. A critical replay that failed or was blocked remains open. If the candidate changes, rerun the affected observations on the revised candidate. For changes fully covered by a focused unit check, keep review at that scope.

## Maintain verification

Follow the [maintenance procedure](maintain-verification.md): reconcile the feature map with source, drive the selected journeys live, distinguish recipe drift from product regressions, and report coverage. Requalify a materially changed critical assertion using [the qualification procedure](#qualify-a-critical-assertion). Keep failed or blocked product acceptance visible; a repaired helper needs a new live run.
