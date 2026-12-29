# Research

Name the question and what its answer could change. For a factual lookup, skip the proposal steps. Keep the project and shared data untouched during the investigation.

Use a fresh background agent for independent research under the [delegation rules](../SKILL.md#delegation). Give it the question, relevant versions, source limits and evidence to return. Continue independent work while it reads. Check decisive claims yourself. When working alone, follow the same method directly.

## Establish the facts

Open the primary source for each claim. Trace current behavior through callers, code, tests and actual observations. Check dependencies against the version in use, using original documentation, specifications, source or first-party APIs. Cite each finding where it appears with a link, file and line, or reproducible observation. Date changing evidence. Distinguish observations, inferences and unresolved conflicts. Respect offline and read-only limits. Identify any missing source and what remains unknown.

## Test a proposal

1. Find the relevant [decisions](decisions.md), [principles](principles.md) and [goals](goals.md). Compare the proposal with keeping the current behavior and the cheapest credible alternative. Name the outcome that matters, including what must stay true. Surface missing priorities instead of inventing targets.
2. State the assumption carrying the recommendation and the observation that would overturn it. If several options share that assumption, test it first. Choose the cheapest observation that separates them. Before running a comparison, fix the workload, success criterion, disqualifying regressions and stopping point.
3. Use existing evidence when sufficient. Otherwise run a small, reversible check in an isolated scratch copy with disposable data, within the user's limits. Reproduce the baseline, change one thing, replay identical inputs and verify outputs, failures and work done. Include a case that should stay unchanged when overreach is plausible. Repeat noisy comparisons and report the spread. Stop when the evidence settles the question, the budget runs out or the next step exceeds scope.

For a technology choice, try the hardest relevant case in this project. For example, replay a cancellation racing a retry through both the current scheduler and a small candidate implementation. Check for duplicate effects. Compare caller choices, type safety, testability, branching, documentation and deployment cost where they affect adoption.

## Return the result

Lead with the answer or a recommendation to adopt, reject or defer. For a proposal, explain the tradeoff against the project goal. Give the baseline, result and reproduction steps. Reject apparent wins that merely shift cost or improve a proxy at the user's expense. Mark missing or noise-sized evidence inconclusive and identify the next distinguishing check. Redact sensitive data. A recommendation grants no approval to implement or publish.

Default to chat. A ticket supplied for context grants no write access. When asked to save, update or write one Markdown note at the requested path or in the project's research location, otherwise under `docs/research/`. Read it back and return its path.

For delegated [Wayfinder research](wayfinder.md#continue-a-map), return the evidence to the lead. Only the authorized claim owner records the finding on the ticket, linking an existing note when available. Leave the human choice open.
