# No prose

- `$vibe no-prose audit` stops after inventory and recommendations. Leave files untouched and skip experiments. Describe any proposed deletions without applying them.
- `$vibe no-prose eval` runs the [blinded comparison](no-prose-eval.md) in isolation or reviews supplied evidence, leaving the target untouched.
- `$vibe no-prose` runs the full workflow below, within the user's scope.

## Inventory

Default to the repository root. Inventory agent-facing text in scope. Follow root and nested instructions, imports, overrides, skills, editor rules, architecture and spec docs. Limit the inventory to the named subset when given. Trace its callers and authorities where reading is allowed, flag gaps otherwise. Distinguish the installed tool running the audit from the target's own skills. List paths, bytes, consumers and loading conditions. Separate automatic injection, on-demand access and unknown exposure. Mark human records, third-party snapshots and generated files separately.

Classify each claim with its source and evidence. Split mixed paragraphs.

- **Restates code or types** — locate the authority and verify it covers the claim. Remove redundant wording while keeping necessary navigation.
- **Mechanically enforceable** — identify the strongest practical [constraint](constraints.md) and its owner.
- **Judgment** — retain concise decisions, intent, exceptions and reading cues that a check cannot express.

## Enforce and prune

Reuse or implement the constraint first. Replay a real violation in a disposable fixture, verify the intended failure through the real check and show a valid case passes. Challenge proxies with a valid near miss, e.g. an essential runtime reference that looks like maintainer documentation. Remove the covered prose after verifying enforcement. Keep unproven obligations. A documented manual check counts as detection. Keep its trigger and the obligation until enforcement is automatic. Respect the requested scope for CI, hooks and configuration.

Preserve human documentation, active contracts, provenance, approvals and safety constraints. Check each edit for changes in trigger, scope, exceptions and authority. Test a case just outside the original rule. It must stay outside after compression. A skill may itself be a shipped product. Removing it from an experiment does not retire its command.

Keep always-loaded guides short. Put task-specific judgment near its use. If no text remains to evaluate, or a single short file retains only necessary operational or policy decisions, report the result and stop.

Run the [blinded comparison](no-prose-eval.md) on the remaining candidates. For valid comparisons, prune the in-scope text that fails the registered rule. If blocked, keep independently verified deduplication and automated replacements. Leave judgment calls and unverified rewrites intact. Recheck callers, links and affected behavior. Report the inventory, checks and negative controls, before and after bytes by file and in total, scorecard, retained decisions and uncertainties. Turn recurring mechanical failures into checks.
