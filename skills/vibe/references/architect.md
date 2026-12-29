# Architect

Design the shape of a module before its code exists: the **interface**, where the **seam** goes, which **adapters** sit there and who owns each piece of state. The aim is a **deep** module: a lot of behavior behind a small interface, tested through that interface. Jumping straight to code locks in whatever shape the first edit suggests.

Use the [codebase design vocabulary](codebase-design.md) throughout: **module**, **interface**, **implementation**, **depth**, **seam**, **adapter**, **leverage**, **locality**. Resolve [domain boundaries](domain-modeling.md) and respect the ADRs in the area.

**Input.** One of:

- A request whose behavior is settled: what the change does for its users is clear from the request, the conversation or an accepted spec. If behavior is still open, [grill](grill.md) it first; architect decides shape, not behavior.
- A candidate the user picked from a [sharpen](sharpen.md) report. Its card supplies the files, problem, evidence and oracle.

**Output.** A spec. This command writes no production code; the confirmed spec goes on to `to-plan` or `implement`.

## 1. Trace

Read every module the change touches before sketching anything: the owning code, every caller of the interfaces that will change, the tests, and the recorded decisions. Then write a short brief for the user:

- **Modules and callers** the change touches, with paths.
- **State owners**: for each piece of state the change reads or writes, which module owns it today. Flag state with more than one writer.
- **Existing seams and adapters**, and whether each seam has one adapter or two.
- **Dependency category** of each dependency behind the future seam, from [deepening](codebase-deepening.md#dependency-categories). It decides how the module will be tested.
- **Constraints**: glossary terms, ADRs and compatibility promises that any shape must keep.

Continue without waiting, unless the trace shows the change reaches beyond the scope the user gave; in that case ask first.

## 2. Sketch at least two shapes

Write at least two genuinely different shapes, each under its own constraint (for example: fewest entry points; optimized for the most common caller; ports and adapters at the seam). Write them one at a time and don't revise an earlier shape toward a later one. Each shape gives:

1. **Interface**: types and signatures, plus invariants, ordering constraints and error modes.
2. **Usage example**: how a real caller from the trace uses it.
3. **Behind the seam**: what the implementation hides.
4. **Dependencies and adapters**, by category.
5. **State ownership**: which module owns each piece of state.

When the design is large or contested, or the user asks for more alternatives, [design it twice](design-it-twice.md) with parallel sub-agents instead.

Present the shapes in the conversation as code blocks; don't write them into the repository.

## 3. Compare and recommend

Compare the shapes on:

- **Project tradeoffs**: which [accepted decisions](decisions.md) and goals favor a shape, and what each alternative costs.
- **Depth**: leverage at the interface; how much behavior a caller gets per fact it must learn.
- **Locality**: where future change, bugs and verification concentrate.
- **Seam placement**: one adapter means a hypothetical seam, two means a real one. Don't introduce a seam nothing varies across.
- **One owner per piece of state.**
- **One way to do each task.** For a known misuse, compare which [constraints](constraints.md) each shape can enforce.
- **Callers need to know the least.**

Recommend one shape, or a hybrid when parts of different shapes combine well. Be opinionated. If a shape needs the same workaround in several places to fit the callers, redesign it rather than patching around it.

## 4. Grill the shape

Work the remaining decisions as a [design tree](grill.md): constraints, what sits behind the seam, adapters, error modes, which tests exist at the new interface.

- **A choice an experiment can settle** (does the interface cover every caller, does the local stand-in exist, do existing behavior tests pass through the new seam): settle it yourself with a throwaway spike or the [prototype procedure](prototype.md), and recommend from what you observed.
- **A preference no experiment can settle** (for example, throwing versus returning a result type): put it to the user with your recommendation.

Capture resolved terms in the relevant glossary when authorized. Keep unresolved alternatives out of it.

## 5. Write the spec

When the frontier is empty and the user confirms the shared understanding, write a [spec](planning.md#to-spec). Its implementation and testing decisions record:

- The chosen interface, with invariants and error modes, a usage example and the [reason other shapes lost](decisions.md#record-once).
- What moves behind the seam, the dependency category and the adapters.
- The owner of each piece of state.
- The oracle: for a sharpen candidate, the check from its card; otherwise the observable result that shows the shape works, such as existing behavior tests passing through the new interface.
- The test plan: tests sit at the new interface. When deepening existing modules, [replace, don't layer](codebase-deepening.md#testing-strategy-replace-dont-layer): delete the old shallow-module tests once the interface tests cover them.

From the confirmed spec, use [`to-plan`](planning.md#to-plan) when the work needs stage acceptance or several sessions, otherwise [implement](development.md#tdd-and-implement) it.

## 6. Return during implementation

The confirmed interface is a contract for the implementation. When implementing needs to change it, or the same workaround around it appears a second time, stop. Bring the evidence back here, redesign the affected part, update the spec and get the user's confirmation before continuing. Don't patch the shape silently in the implementation.

## Done when

- The trace brief and at least two shapes with a recommendation were given to the user.
- The design tree has no open branch, and its decisions sit in a spec awaiting the user's confirmation.
