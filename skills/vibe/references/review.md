# Review

Two-axis review of the requested change:

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?

Both axes run as **parallel sub-agents** so they don't pollute each other's context, then this command aggregates their findings. Start every sub-agent with a fresh context window.

Read the accepted spec and plan at their declared local or tracker authorities. During plan execution, follow the [progress map](progress.md). Keep unrelated plan records intact. In read-only reviews, if a check can write even a cache, run it in a disposable copy of the exact candidate including local edits.

## Process

### 1. Pin the fixed point

Use the comparison point provided by the user, accepted plan, handoff or PR base. Ask only when the scope remains ambiguous. Validate the ref before dispatch. For a branch, capture `git diff <fixed-point>...HEAD` and `git log <fixed-point>..HEAD --oneline`. For a working-tree review, include the scoped staged, unstaged and untracked files as well. Record pre-existing changes separately. A clean tracked diff does not exclude new files. Read the actual files and stop when there are no changes in the requested scope.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. A path or issue the user passed for this review.
2. The accepted spec or confirmed decisions linked by the supplied plan or handoff.
3. The relevant feature under `docs/vibe/features/`, an existing `docs/vibe/specs/` tree or the project's established location, or an originating issue linked by the commits.
4. If none establishes the intended behavior, ask for the source. If no spec exists, use an explicit confirmed request where available; otherwise skip the Spec axis and report "no spec available".

### 3. Identify the standards sources

Search the repo for every file that documents how code should be written. When `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists, it must be on the list.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### 4. Spawn both sub-agents in parallel

Issue both sub-agent calls together and aggregate their reports. They read the same captured scope. If subagents are unavailable, report that limitation and perform two separate passes; an independent plan reviewer remains pending until a fresh reviewer is available.

Supply [current decisions](decisions.md#find-the-current-decision) to the relevant reviewer. Check applicable project principles and exceptions under Standards. Check agreed outcomes and their evidence under Spec. A proposal, an aspirational target or a superseded choice cannot add a requirement. Flag a consequential choice that exceeds the delegated scope.

**Standards sub-agent prompt** should include:

- The captured comparison commands, commit list, scoped working changes and new files.
- The list of standards-source files you found in step 3, **plus the smell baseline from step 3** pasted in full (the sub-agent has no other access to it).
- The brief: "Report, per file/hunk where relevant, (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any baseline smell you spot: name it and quote the hunk. Distinguish hard violations from judgement calls: documented-standard breaches can be hard, but baseline smells are always judgement calls, and a documented repo standard overrides the baseline. Skip anything tooling enforces."

**Spec sub-agent prompt** should include:

- The diff command and commit list.
- The path or fetched contents of the spec.
- The brief: "Report missing, partial or incorrectly implemented requirements and unrequested behaviour. For an added restriction, identify the failure it prevents or the contract it serves. If it blocks a valid case, show what can safely stay unchanged or be deferred and suggest a narrower check. Quote the spec line for each finding."

If the spec is missing, skip the Spec sub-agent and note this in the final report.

### 5. Trace behavior and qualify findings

Trace changed behavior from a real caller to its observable result. Inspect affected consumers and shared contracts outside the diff. When the change is safe only because of something outside it, prove that fact as in [blast radius](blast-radius.md). For each actionable finding, give the location, triggering input or sequence, expected and actual behavior, impact and the violated standard or accepted requirement. A smell alone is a heuristic, not a demonstrated regression. Check that [domain distinctions](domain-modeling.md) and important invariants survive each boundary. Identify the strongest practical [constraint](constraints.md) for demonstrated misuse. Cite evidence before calling it recurring.

Compare each material claim with [current evidence](verification.md#record-a-run), especially after scope or candidate changes. For independent acceptance of critical behavior, follow [the replay procedure](verification.md#independent-replay) on the candidate under review. Keep missing or blocked replay evidence visible alongside both axes. The whole-plan reviewer uses [the fix and re-review loop](implement-plan.md#review-the-whole-plan). A findings-only request returns findings; a request to review and finish follows [the review-session rules](development.md#review-pr-and-unslop).

### 6. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the two axes are deliberately separate (see _Why two axes_).

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any). Don't pick a single winner across axes: that's the reranking the separation exists to prevent.

Return the reviewed candidate, verdict, findings and closure evidence to the plan lead. The lead records review progress at its one authority. The implementer's fix alone cannot close a review finding, and a changed candidate needs the reviewer’s disposition before progress becomes passed.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.
