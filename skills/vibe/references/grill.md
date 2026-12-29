# Grill

Start with the outcome the user needs now. Map the decisions that affect it as a **design tree**. Reuse [settled choices](decisions.md#find-the-current-decision) from the project and conversation. Close branches the user defers. Keep decisions that still apply when the scope narrows.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Make the recommendation explicit, including the tradeoff. A short answer should unambiguously identify the chosen option.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. Read the relevant code and tests or delegate an independent lookup to a fresh read-only subagent when useful. [Research](research.md) a disputed premise when the answer could change the options. A running exploration is an unsettled prerequisite, so only the questions downstream of it wait. Ask the rest of the frontier now. Put unresolved choices to the user and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

When a term or relationship changes the outcome, [model it with concrete scenarios](domain-modeling.md) before closing that branch. When trying an interaction would settle a decision, follow [the prototype procedure](prototype.md) and let the user try it. Return decisions and open questions in chat. For authorized writes [record the choice once](decisions.md#record-once) and carry its effect into [the spec for confirmation](planning.md#to-spec).
