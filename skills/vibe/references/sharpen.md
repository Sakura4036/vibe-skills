# Sharpen

Surface architectural friction in existing code and propose **deepening opportunities**: refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability. Go **deeper, not bigger**: fewer candidates, each backed by raw evidence and an outside check, inside the scope the user gave.

Use the [codebase design vocabulary](codebase-design.md) in every candidate: **module**, **interface**, **implementation**, **depth**, **seam**, **adapter**, **leverage**, **locality**. Don't drift into "component," "service," "API," or "boundary." The project's `GLOSSARY.md` names good seams; its ADRs record decisions this command should not re-litigate.

This command diagnoses: it reads code and writes a report outside the repository. It changes no production code and proposes no interfaces. The candidate the user picks goes to [architect](architect.md), which designs the deepened module.

## 1. Sharpen the request

Before scanning, write a short brief for the user that answers four questions about the request:

1. **What would a top architect do here that the request doesn't ask for?** Stay in the same scope: trace the real call sites, check which files change together, look at where bugs actually landed. Don't add modules or subsystems to the scope.
2. **What is the rawest material?** Commit history, call sites, tests, bug fixes and reverts, failing or flaky checks, runtime traces. Not READMEs, comments, design docs or summaries, which are already digested.
3. **Which methods and tools?** `git log --name-only` for change coupling and hot spots, a search for every caller of a suspect interface, the deletion test, the project's own type checker and test runner.
4. **What, other than you or the user, would show the result is right?** For example: the existing behavior tests pass through the new interface unchanged; the number of call sites or interface facts a caller must know goes down; a past change from history would have touched one module instead of several; a prototype exercises the new interface.

End the brief with a one-paragraph restatement of the task that asks for exactly that. Then continue without waiting, unless the restatement changes the scope the user gave; in that case ask first.

## 2. Scope

**Scope before you scan: YAGNI.** Deepening a module pays off by making future changes to it easier, so weight the parts of the codebase that have changed recently.

- If the user named a direction (a module, a subsystem, a pain point), take it and skip the inference below.
- Otherwise walk back a good stretch of `git log --oneline` (with `--name-only` for paths) to find the hot spots: the files and areas that keep coming up, and the files that change together. Let those pull your attention first. If changes are scattered with no clear hot spot, widen the net.

Read `GLOSSARY.md` (if any) and the ADRs in the area first.

## 3. Explore

Walk the scoped code with a fresh context: a read-only subagent when the host supports one, otherwise yourself. Explore organically rather than by rigid heuristics, and note where you experience friction:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, while the real bugs hide in how they're called (no **locality**)?
- Where do tightly coupled modules leak across their seams?
- Which parts are untested, or hard to test through their current interface?

Apply the **deletion test** to anything you suspect is shallow: would deleting it concentrate complexity, or just move it? "Concentrates" is the signal you want.

## 4. Deepen each candidate

Turn each friction note into a candidate only when the raw material supports it. For each, record:

- **Files** and the interface in question.
- **Evidence** from step 1's raw material: callers that repeat the same setup, commits that touched the same cluster, bug fixes that crossed the seam, tests that reach past the interface. Cite paths and commit SHAs.
- **Oracle**: the outside check from step 1 that would confirm the deepening, and its current reading where it can be measured now.

Drop a candidate whose only support is taste. Prefer three well-evidenced candidates over ten speculative ones. Don't propose interfaces yet.

## 5. Report

Write a self-contained HTML file to the OS temp directory so nothing lands in the repository. Resolve the temp directory from `$TMPDIR`, falling back to `/tmp` (or `%TEMP%` on Windows), and write `<tmpdir>/architecture-review-<timestamp>.html` so each run gets a fresh file. Open it for the user where the host allows (`open` on macOS, `xdg-open` on Linux, `start` on Windows) and give the absolute path. If the host can't open files, return the path and a short text summary of the candidates.

Each candidate gets a card with:

- **Files**: the files and modules involved.
- **Problem**: why the current architecture causes friction, with the evidence.
- **Solution**: plain English description of what would change.
- **Benefits**: in terms of locality and leverage, and how tests would improve.
- **Oracle**: what outside check would confirm it.
- **Before / After diagram**: side by side, illustrating the shallowness and the deepening.
- **Recommendation strength**: `Strong`, `Worth exploring` or `Speculative`, as a badge.

End with a **Top recommendation**: which candidate to tackle first and why. Follow the [report format](sharpen-report.md).

Use `GLOSSARY.md` vocabulary for the domain and the design vocabulary for the architecture. If the glossary defines "Order," say "the Order intake module," not "the FooBarHandler" or "the Order service."

**ADR conflicts**: surface a candidate that contradicts an ADR only when the friction is real enough to reopen it, and mark it in the card (e.g. _"contradicts ADR-0007, but worth reopening because…"_). Don't list every theoretical refactor an ADR forbids.

After the file is written, ask the user: "Which of these would you like to explore?"

## 6. Hand off the chosen candidate

When the user picks a candidate, pass its card to [architect](architect.md) as the input: files, problem, evidence, oracle and any ADR conflict. Don't grill the interface or write a spec here; architect owns the design and the spec.

When the user rejects a candidate with a load-bearing reason, offer an ADR: _"Want me to record this as an ADR so future architecture reviews don't re-suggest it?"_ Offer only when a future explorer would need the reason; skip ephemeral ("not worth it right now") and self-evident ones.

## Done when

- The brief from step 1 and the report path were given to the user.
- Every reported candidate names files, evidence, oracle and strength.
- A chosen candidate went to architect with its card; a rejected one with a load-bearing reason was offered an ADR.
