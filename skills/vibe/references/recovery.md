# Recover a failed check

Keep the original expected outcome fixed. Preserve the first mismatch, the affected version and the next useful observation. For a plan, reopen only [invalidated results](progress.md#meaning-of-completion), hold downstream work and let the lead reconcile shared state.

- **Observe only.** A verification, review-only, diagnosis-only, handoff, acceptance-only or stop-on-failure instruction limits repairs, even if earlier work was autonomous. Report the finding and the next action. Change progress only when authorized.
- **Implement or finish.** Repair a demonstrated in-scope defect against settled behavior, including during local stage acceptance without Git delivery. Add a focused regression when feasible. Replay the original check on the combined result and repeat affected checks before advancing. Honor explicit retry, time and cost limits.
- **Blocked observation.** Distinguish a missing prerequisite or stale driver from a product failure. Restore an owned disposable instance or repair an in-scope driver only when allowed. Use known fresh state and repeat the same assertion. Preserve any observed product failure separately. Reconcile uncertain side effects before retrying a write.
- **Wrong premise.** A second failure sharing the same premise calls for a direct test of that premise before another fix. If a retry would repeat the same action without a new observation or changed condition, stop. Never weaken the check, expand scope, or hide the first failure to get a pass.
- **Decision needed.** For ambiguous behavior return to [grill](grill.md). For a confirmed interface change or a second workaround around it, pause affected work and [redesign](architect.md#6-return-during-implementation). For missing authority, access, exhausted budget or no safe path forward, report expected and observed results, attempts and the smallest decision or prerequisite needed. Leave unresolved acceptance unchecked.

Repair authority never grants commit, push, PR, release or changes to shared infrastructure. A publication hold still permits otherwise authorized local work.
