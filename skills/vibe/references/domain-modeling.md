# Model the domain as decisions emerge

Use this when a term, state or relationship changes the behavior being built. Locate the project's glossary and relevant decisions. If a GLOSSARY-MAP.md exists, follow it to the relevant contexts. Preserve intentionally different meanings across boundaries and identify the translation at the boundary.

1. Compare the user's terms with the glossary, code and callers. When one word hides two concepts, propose precise names. Surface contradictory definitions with their consequences.
   When a generic noun (action, event, status, type) would mean two things in one context, qualify it with the concept that owns it: **Message Action**, not **Action**. Across contexts leave it bare, since the context already qualifies it.
2. Stress the distinction with a concrete example and an exception. For example, after a customer requests cancellation and before the worker stops, can a result still arrive? Who decides whether it counts? Check existing behavior yourself. Ask only for unresolved policy.
3. Carry the agreed term, owner and observable outcome through the spec, slice, public API, test and review where applicable. Choose the [strongest practical constraint](constraints.md) for invariants. Verify a valid exception as well as a misuse.

## Check open choices

Before returning even a draft, try each plausible answer to an open question against the proposed slices and tests. Only shared outcomes can be unconditional. Label a dependent step with the decision that enables it, give alternatives if useful, or defer it. A recommendation or a generic “after confirmation” cannot settle a specific choice. For example, removing a plan from search leaves direct links undecided. Test link rejection only if the user chooses to disable direct access.

During authorized documentation work capture each resolved term at its existing authority. Create a glossary lazily when needed and in scope. Use a context heading, a bold canonical term and one or two sentences defining it, bold related terms and list misleading synonyms to avoid. Keep implementation details in the design. For discussion-only work or an unresolved choice, return the proposed wording in chat.

## Architecture decisions

Offer an ADR only for a costly-to-reverse, surprising decision between real alternatives. Use the local convention or the next numbered file under docs/adr/. A title and a short [decision record](decisions.md#record-once) suffice.

The code is the source of truth for what the app does. An ADR adds why. Follow the project's convention for [superseded decisions](decisions.md#follow-the-choice). Without one, link the confirmed replacement from the old ADR and explain the previous approach and why it was dropped in the new one. Keep historical references usable.
