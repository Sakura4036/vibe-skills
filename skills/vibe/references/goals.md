# Project goals

Define what success looks like for the project or named subsystem. Start with who benefits and what they can observe. Use existing commitments, [decisions](decisions.md), real workloads and failure reports. Cite the source of each commitment.

1. Connect a subsystem outcome to the project outcome it serves. Explain how a local improvement could hurt the larger goal. Use [principles](principles.md) to resolve tradeoffs within their scope. Flag unresolved priorities for the user.
2. Describe how to tell whether the outcome improved. Name the observation point, representative inputs, data source or replay command, and what would count as success. For a rate, give the population, denominator and time window. A concrete pass/fail scenario can suffice.
3. Distinguish the measured baseline and its date or revision from the target. Mark missing evidence unknown and give the smallest check to obtain it. Propose thresholds separately from agreed ones. Never infer a target from current performance.
4. Try to improve the metric while making the experience worse. Identify what must stay true and how to detect a regression. Reject the apparent win if it violates that condition. Use [research](research.md) when an empirical question could change the recommendation.

For example, a shopper needs results for their latest query. Replay rapid edits and reverse the order of responses. Count stale displays and check that the latest results actually appear. Suppressing every response would score zero stale displays. If reducing search cost is also a goal, compare billable work for the same replay. Client cancellations alone cannot establish savings.

Return confirmed outcomes, proposed changes, gaps and the evidence that would change a recommendation. When asked to save, [track changed commitments](decisions.md#record-once) and retain prior measurements with their context. Use `docs/agents/project-goals.md` only when the project has no suitable source or convention. A goal alone authorizes no implementation or change to acceptance.
