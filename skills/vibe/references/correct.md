# Correct recurring mistakes

`$vibe correct` searches the repository for repeated errors. With a named issue, limit investigation and changes to that class. For analysis only, return evidence and proposed controls without editing.

## Establish recurrence

Inspect relevant commits, reverts, accessible reviews, agent instructions, workarounds and user corrections. Group incidents by the invariant they violate. Count independent occurrences, combining a commit, its review and its revert into one incident. Record sources and gaps.

Prioritize classes with at least two occurrences, most frequent first. A fresh violation of an existing unenforced rule also counts as a repeat. With only a one-off, address any requested immediate fix and report the evidence gap. Avoid turning speculation into project policy.

## Fix and prove

1. Follow the [constraint hierarchy](constraints.md). Inspect what an agent copying the nearest example can get wrong. Repair a bypassed or unwired check before adding another. For a new shared boundary or a change to a confirmed interface, follow [architect](architect.md) and get the design accepted before implementing it.
2. Fix the class within scope. Keep exceptions at the offending line with a reason, expiry and human approval. Keep changes separable by class. Commit one class at a time only when requested.
3. Replay a real historical violation against each new control in a disposable copy. Show the original path was possible, then show where it is now impossible or fails for the intended reason. Run a valid near miss and the affected behavior. If only a synthetic example is available, label it and leave historical proof open.
4. Use the same check locally and in CI. Respect scope for hooks, CI changes and remote runs. Report local results, configured triggers and observed CI outcomes separately. A missing run stays unverified.

Maintain a compact table of remaining rules and their enforcement points in the applicable agent guide, or link its existing equivalent. Mark gaps and update entries when corrected. Once structure eliminates a failure path, remove its row and any prose restating the fix. Describe that fix in the report. Skip an empty table. If guide edits are out of scope, return the mapping in the report.

For each class report evidence, chosen level, why higher levels were unsuitable, replay results and residual risk. Distinguish prevention, detection and judgment.
