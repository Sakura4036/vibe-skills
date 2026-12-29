# Goal-driven playbooks

Start from the requested outcome and stopping point. Identify the observable difference that decides success, the cost of being wrong and any missing decision. Pick the shortest applicable path below. Reuse confirmed decisions and valid evidence. Skip steps that settle nothing. If new facts change the task, reselect the affected step and keep the original scope. These are internal routes, with no required todo format or route report.

## Investigate

For a question, trace primary evidence from the caller to the outcome. Test competing explanations with a read-only observation where possible. For what a change could break elsewhere, use [blast radius](blast-radius.md). Return the answer, evidence, uncertainty and the next discriminating check. A recommendation or diagnosis-only request ends here. Keep code, trackers and project instructions untouched.

For “why did we choose this?” [trace the current decision](decisions.md#follow-the-choice) through its source, implementation and checks. For a request to record an agreed choice, [update its owning document](decisions.md#record-once).

## Decide what to do

For “is this worth doing?” or a technology choice, [research the proposal](research.md). For a recurring tradeoff use [principles](principles.md). For “how do we know it worked?” at project or subsystem scope use [goals](goals.md). Apply existing guidance directly where it settles the question.

For open decisions that span sessions, [chart or resume a Wayfinder map](wayfinder.md). If the choices fit one discussion, [grill](grill.md) them directly. When behavior is settled, move to the requested deliverable. Skip discovery steps that would change no decision.

## Fix a defect

Reproduce the user's symptom at the affected boundary. Use [diagnosis](diagnosing-bugs.md) for flakiness, unclear causes or regressions that resist a simple test. Trace the first wrong transition. Capture the smallest regression at a [public seam](tdd.md), repair the owner and replay the original scenario. If the requested behavior conflicts with an accepted rule, settle the rule before changing it. A history of the same failure can justify a separate prevention recommendation.

## Add behavior

Probe ambiguous [domain terms](domain-modeling.md) with a concrete counterexample. Use [grill](grill.md) for choices that change the user's result, a [prototype](prototype.md) for choices an experiment can settle and [architect](architect.md) for an unsettled shared boundary. Capture consequential decisions in the requested [spec](planning.md#to-spec). Get the spec version confirmed before building from it.

Implement a settled, bounded request [directly](development.md#tdd-and-implement). For independent assignable slices use [tickets](tickets.md). For stage acceptance, coupled rollout or cross-session orchestration use a [plan](planning.md#to-plan), reusing any tickets. Planning, implementation and publication each follow the user's requested endpoint. Verify through the path the user will use.

## Refactor

For an exploratory audit use [sharpen](sharpen.md) and return candidates. For a requested change pin observable behavior before moving it. Include failure behavior and a real consumer. Locate duplicate state, a leaky boundary or work that can disappear. Resolve uncertain interfaces with [architect](architect.md). Migrate callers in green slices, check indirect users and remove obsolete paths within the agreed compatibility window. Compare before and after on the same inputs, including a boundary case. Separate any newly discovered behavior change for a decision.

## Improve performance

Fix the workload, output, failure semantics and timing boundary. Profile before editing. Check whether the work can be eliminated, reused or reduced before optimizing it. For a regression use [diagnosis](diagnosing-bugs.md). Alternate comparable runs on the original entry point, check results and work done, and report the bottleneck, median, range and tradeoff. A shifted cost or a noise-sized change leaves the gain unproven. Reserve `moonshot` for explicit challenges.

## Resume or deliver

Read the [current authority](progress.md#resume-and-older-plans), reconcile the checkout, evidence and latest user limits before following a handoff. Resume a [whole plan](implement-plan.md) at the first unsupported observation. For a [ticket](tickets.md#implement-a-ticket), check its blockers and work only on that task. For a [handoff](handoff.md), leave a dated pointer and stop. Use [review](review.md) and [PR drafting](pr.md) at the requested scope. Only explicit delivery through a PR activates [plan-to-PR](plan-to-pr.md). On interrupted publication [check remote state first](pr-ci-resume.md).

## Improve the next run

For a session retrospective use [retro](retro.md). For a request to prevent a repeated class use [correct](correct.md). During ordinary work, if friction materially changed the outcome, recommend at most the smallest useful follow-up with a way to tell if it helped. Leave guide changes, new tooling and instruction audits to their authorized scope.

Across routes, [recover from a failed check](recovery.md) within the current instruction. Finish with [evidence](verification.md#record-a-run) at the requested endpoint.
