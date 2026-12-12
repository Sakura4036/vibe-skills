# Moonshot

Your goals should feel a little delusional. Your evidence should be painfully rigorous.

**Without a goal**, inspect the project and offer 3–5 ambitious challenges grounded in actual costs, defects or constraints. Include a baseline or how to measure it, a target, a plausible breakthrough and a test for each. Give a replayable command or minimal counterexample for measured claims. Label hypotheses and distinguish a failing probe from its possible downstream impact. Recommend one, leave the project untouched and wait for a choice.

**With a goal**, pursue it within the requested scope. Keep exploration reversible. Honor existing acceptance and delivery decisions. A target grants no permission to relax a contract, delete user data or ship a change.

1. Define the outcome, workload, metric, guarantees and what would disqualify a result. Pin the workload and version, especially when testing a tool on itself. Measure the original through the user's entry point. Find what limits it. Estimate the ceiling under current assumptions where possible.
2. Consider **optimize** (same design), **redesign** (change the representation or algorithm) and **eliminate** (make the work unnecessary). Test the most promising idea cheaply. Unless specified otherwise, count one candidate per experiment round. Baselines, profiling and fixture repairs still consume time and cost. If two candidates hit the same obstacle, test their shared assumption before trying a third, even if both helped.
3. Exercise the best candidate on the original workload and stress cases. Check outputs, failures and work done. For a detector, pair a real fault with a similar valid input and count misses and false positives. Reject gains from moving cost outside the measurement, dropping features, weakening checks or gaming a proxy.
4. Keep only a verified improvement within scope. Stop at the goal, a demonstrated limit, the agreed budget or when the next experiment would need a decision outside scope. Report baseline, best verified result, target met or missed, reproduction steps, tradeoffs, failed ideas and the next constraint. Distinguish an unsuccessful attempt from a proven impossibility.

For speed, profile separately. Include fixed costs such as process startup in end-to-end timing. Compare like-for-like configurations and cache states, alternate at least five runs per side and report medians, ranges and the measured bottleneck. If outliers obscure the result, inspect paired differences and repeat under steadier load within budget. Treat noise-sized gaps or unaccounted work as inconclusive.

For deletion, count the agreed surface including displaced complexity and replay existing callers. For historical bugs, enumerate the fixes examined and show a property catches the old failure. For invariants, state assumptions and distinguish proof, bounded search and concrete counterexamples.
