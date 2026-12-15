# Remove unnecessary code comments

Treat running code as the source of truth for current behavior. A comment can suggest a question, never settle it. Delete stale explanations instead of refreshing a second account of the implementation.

Use the requested files, directories (`.` for the project) or diff. Otherwise inspect changed hunks since the merge base with the target branch (default `main`), including staged, unstaged and new non-ignored source files. If the base is unavailable, state the gap and limit the pass to local changes. An empty diff ends the task. Skip generated and vendored code. `$vibe no-comments audit` reports proposed changes only, with no writes.

## Review the comments first

When [delegation](../SKILL.md#delegation) is available and permitted, give a fresh reviewer the scope and this section only. Otherwise perform the same pass locally. Return a proposed comment-only diff, counts by file, evidence for exceptions, skips and exact symbols needing fixes. Leave application edits to the owner.

- Remove narration, banners, commented-out code, stale history and redundant rationale. Inspect syntax so strings, executable examples and token boundaries survive.
- Preserve legal notices, public API contracts and functional directives such as shebangs, build tags and formatter controls. Keep non-obvious external quirks and issue or RFC links only when they explain a current constraint outside the project's control.
- Trace warnings like “IMPORTANT” or “do not remove” through the symbol, callers, tests and relevant history. For ordinary prose without a proven exception, delete even if the author's intent remains unclear. Flag confusing local behavior for a specific rename, extraction or design fix. Intentional behavior alone needs no fix.
- Check each lint and type suppression against the actual rule. Keep justified false positives, style exceptions and intentional negative type tests. Flag suppressions hiding real defects for removal with the underlying fix. If a directive's effect is unknown, report it open.

## Accept and verify

Check the proposal against the scope and evidence, including missed suppressions. Reject code edits, protected deletions and unsupported flags. Retry a rejected pass once with the reason. On a second rejection stop and report failure without applying it. Apply accepted deletions within authorization.

For authorized code fixes, remove trivial workarounds directly. If several fixes need a redesign, use one [architecture comparison](architect.md) through the sketch only. Implement the smallest in-scope root fix. Remove a correctness suppression only when the affected check passes without it. For a comments-only request leave code fixes open.

For a claimed local constraint offer the cheapest effective [enforcement](constraints.md) and get approval before adding it (pre-approval when unattended). If approved, prove the check catches a violation before deleting the warning. Otherwise remove unprotected prose and explicitly report the unenforced claim.

Inspect the final diff and run affected checks. Report actual deletions separately from proposals, any restorations or retries, retained exceptions, fixes, proposed or added checks, verification gaps and remaining work.
