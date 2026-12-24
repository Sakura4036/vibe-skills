# Test-Driven Development

TDD is the red → green loop. This reference makes that loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. Every section applies on every cycle: consult them before and during the loop, not after.

When exploring the codebase, read `GLOSSARY.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it doesn't care about internal structure.

See [test examples](tdd-tests.md) for examples and [mocking guidelines](tdd-mocking.md) for mocking guidelines.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

**Test at the agreed seam.** Reuse the accepted spec, task acceptance and repository test convention. For an existing public interface with settled behavior, state the chosen seam and proceed. Ask only when choosing the seam would change the agreed guarantee. Give a proposed new seam a one-line note on what it catches and what it misses. Use the [test tiers](verification.md#test-tiers) to match the check to that guarantee.

When the shape of the interface is itself in question (how deep the module is, where the seam belongs, what the interface should expose), stop and [architect](architect.md) it before encoding it in tests; the [codebase design vocabulary](codebase-design.md) is the shared source of the module, interface, depth, seam and adapter terms. Write tests only at a confirmed interface.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private methods, or bypasses the public behavior under test. The tell: the test breaks when you refactor but behavior hasn't changed.
- **Tautological**: the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth: a known-good literal, a worked example, the spec.
- **Mock drift**: a boundary mock returns, raises or writes something the real dependency never would, so the test passes against behavior that doesn't exist. Take the mock's behavior from an independent source of truth too: a recorded response, the dependency's docs or types, a contract test.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead: one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to the [review stage](review.md), not the red → green implementation cycle.

When a public boundary enforces a [domain invariant](constraints.md), pair a misuse with a legitimate variation. For a persistence guarantee, complement the public-interface assertion with independent readback through a fresh session or the backing store. That verifies the side effect the user was promised. Run focused checks and affected project gates; use a full suite only within the project’s test policy and the user’s authorization.
