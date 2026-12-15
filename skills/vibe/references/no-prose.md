# No prose

- `$vibe no-prose audit` stops after inventory and recommendations. Leave files untouched and skip experiments. Describe any proposed deletions without applying them.
- `$vibe no-prose eval` runs the [blinded comparison](no-prose-eval.md) in isolation or reviews supplied evidence, leaving the target untouched.
- `$vibe no-prose` edits in scope. Use code as the source of truth for current behavior. Keep prose only where it changes a decision the project cannot express directly.

With [delegation](../SKILL.md#delegation), assign inventory and source checks by directory or consumer, including root instructions. Reconcile shared rules and nested overrides before assigning each file to a worker for edits. Have workers recheck cross-file references and report byte counts for the lead to aggregate. Keep audit read-only and evaluation contexts isolated.

## Inventory

Default to the repository root. Inventory agent-facing text in scope. Follow root and nested instructions, imports, overrides, skills, editor rules, architecture and spec docs. Limit the inventory to the named subset when given. Trace its callers and authorities where reading is allowed, flag gaps otherwise. Distinguish the installed tool running the audit from the target's own skills. List paths, bytes, consumers and loading conditions. Separate automatic injection, on-demand access and unknown exposure. Mark human records, third-party snapshots and generated files separately.

## Decide claim by claim

Split mixed paragraphs. Ask what a future agent would do differently without each claim. Check whether that difference still matters before building any enforcement.

- **Delete directly.** Verify implementation facts against current code, types, scripts and configuration. Drop restatements and obsolete descriptions without rewriting them to match today's code. Remove generic advice (“write clean code”) and ceremony with no decision, consumer or required outcome. These deletions need no experiment or new check.
- **Enforce first.** A requirement that disagrees with code may reveal a defect. Trace its authority before calling it obsolete. For a live mechanical obligation, reuse or implement the strongest practical [constraint](constraints.md) within scope. Verify the automatic trigger, replay a real violation in a disposable fixture and show a valid near miss passes. Delete only the covered obligation. A manual check still needs its trigger and purpose.
- **Keep concise.** Preserve business decisions, external limitations, approvals, safety rules and essential navigation. Keep task-specific judgment near its use. Preserve the original trigger, authority, scope and exceptions. Check a case just outside the rule when compressing it.

Protect human records, active contracts and provenance. A skill may itself be a shipped product. Withholding it in an experiment does not retire its command.

## Evaluate only unresolved choices

Skip experiments when the decisions above settle the edits, regardless of file count. If an instruction's value remains uncertain, name the task and observable outcome that could change the decision. Use the [blinded comparison](no-prose-eval.md) only when that evidence is needed and the run is authorized. Otherwise keep the uncertain instruction and finish independent cleanup. Never infer uselessness from a lack of reads.

Apply the registered prune rule only to valid comparisons in edit mode. Turn recurring mechanical failures into checks. Recheck callers, links and affected behavior. Report before and after bytes per file and in total, removals, enforcement evidence, retained decisions and gaps. Include scores only for actual evaluations.
