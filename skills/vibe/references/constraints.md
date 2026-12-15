# Choosing a constraint

Identify the invariant and a valid variation or exception when one exists. Trace its owner, callers and existing checks, including what actually runs on a change. Choose the highest effective level within scope. These are design choices, separate from verification test tiers.

1. **Architecture.** Give state one owner and a task one supported path. Hide internals, derive parallel lists from one source and remove obsolete paths a caller could copy.
2. **Types.** Make invalid states unrepresentable through the public API. Check what happens at untyped boundaries.
3. **Automated checks.** For patterns still allowed, use the project's compiler, linter, build or CI checks. Name the violation and the replacement file, type or function in the error. For widespread legacy violations, block new ones without weakening existing gates.
4. **Behavioral tests.** Exercise the observable guarantee through its real entry point. Challenge assertions with broken behavior and a valid variation. Repair tests that accept the fault or reject a harmless refactor.
5. **Guidance.** Reserve prose for decisions requiring judgment. Give a brief trigger and example where the decision is made. Keep necessary approvals and operational limits visible.

Use this hierarchy as a design choice, with no required checklist or new infrastructure. Combine levels when they cover different risks. A manual command detects a violation only when run. Verify the actual trigger before claiming automatic enforcement. Retire duplicated advice once its full obligation is enforced.
