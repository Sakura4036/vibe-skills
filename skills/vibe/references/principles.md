# Design principles

Give the project or named subsystem a way to choose between plausible alternatives. Start with a tradeoff the user faces or a choice the project keeps making.

1. Find the [decisions in force](decisions.md) and the [outcome](goals.md) at stake. Compare user corrections, ADRs, rejected approaches and actual callers. Cite the evidence. A single choice or a pattern in code can suggest a principle but cannot establish policy. For a new project, offer a concrete choice and explain what each option costs.
2. State when the principle applies, which outcome wins, what cost is acceptable and why. Name an exception or a change that would justify reconsidering it. Keep local tradeoffs local. Send mechanical requirements to the appropriate [constraint](constraints.md).
3. Test the wording against a past choice and a contrasting case. When possible, replay a case you didn't use to draft the principle. Compare its recommendation with the user's choice. Label invented examples. Narrow or drop wording that picks the wrong case or leaves every option equally good.
4. Separate confirmed principles from proposals. Reuse settled choices. For unresolved priorities or conflicts, show where the answers would differ and [ask the user](grill.md) when a decision is needed.

For example, in live search, prefer accuracy over an instant response. Show a pending state while the new query runs, even if an older result could fill the screen. Enforce the ordering guarantee with a test that reverses two responses. A user opening a result from history deliberately selects an earlier query. The rule would be too broad if it blocked that action.

Return the choices this changes, evidence and open questions. When asked to save, [record the principle once](decisions.md#record-once). Use `docs/agents/design-principles.md` only when the project has no suitable source or convention.
