---
name: big-ask
description: Turn modest requests into 10x/100x ambitions locked by isolated subagents and hard evidence. Use for framing ambitious goals (challenge), adversarial two-perspective design debates (tri-review), blind independent verification with primary proof (verify), or turning fixed mistakes into automated checks while pruning bloated agent rules (enforce-audit). Works on code, design, product, and content in Claude Code, Codex, and Antigravity.
---

# Big Ask · 狮子大开口

Ambition without verification breaks; politeness without ambition stalls. Run four isolated subagent modes — individually or end-to-end (`challenge` → `tri-review` → `verify` → `enforce-audit`) — so the author never grades its own work.

## Four Hard Rules

1. **Read-only until sign-off.** `challenge`, `tri-review`, and exploration subagents inspect only; modify production files only after user approval.
2. **Blind verification.** Pass the Verifier only deliverables/claims and acceptance gates — withhold the author's reasoning. Every claim requires directly observed primary evidence (file:line, command output, or screenshot).
3. **Math behind every multiplier.** Every `Nx` claim states baseline, target, and measurement method; `scripts/lion.py check` enforces real file pointers and rejects self-citation.
4. **Automate before prose.** Harden every fix along `types/schema > data/API boundary > test/linter > hook/CI > prose`, then prune negative-asset rules with `scripts/audit_rules.py`.

## Mode Selection

- **Single mode**: Run only the requested mode (`challenge`, `tri-review`, `verify`, or `enforce-audit`).
- **Full loop** (default on a raw task): `challenge` → user sign-off (or `tri-review` first when architectural/product trade-offs exist) → execute → `verify` → `enforce-audit`.
- **Isolation**: Dispatch each role to a fresh subagent (Claude Code `Agent`, Codex subagent, Antigravity `invoke_subagent`). Without subagent support, run each role in a clean session using only source files and generated checklists.

---

## Mode 1: `challenge` — 10x / 100x Goal Upgrade

1. **Gap alignment (only if underspecified)**: Restate the goal without injecting solutions. Ask at most 1–3 blocking questions (target user, metric, or must-keep invariant). Skip if concrete.
2. **Dispatch Challenger / Explorer subagent(s)** (read-only; see `references/modes.md` & `references/briefs.md`):
   - Scale the target by 10x/100x (or divide time estimates by 30) from first principles.
   - Define **must-keep invariants**, **hard acceptance gates**, and **explicit non-goals**.
   - For multi-path deep exploration, validate JSON claims via `python3 scripts/lion.py check explorer.json --root <dir>`.
3. **Completion criterion**: Output a **Before vs. Big Ask card** plus a dispatch-ready execution brief, and pause for user sign-off.

## Mode 2: `tri-review` — Heterogeneous Adversarial Review

1. **Dispatch two parallel read-only subagents** (use distinct model families when available):
   - **Aggressive Rebuilder**: Cleanest first-principles redesign assuming legacy layout/code can be replaced.
   - **Adversarial Skeptic**: Hunt hidden assumptions, edge cases, operational costs, and concrete counterexamples grounded in real files/data.
2. **Synthesize & decide**: Score options on a 10-point rubric and commit to **one single winner** (omit hedging compromises).
3. **Completion criterion**: Output Hidden Assumptions & Counterexamples, Scored Comparison Table, and One Recommended Decision.

## Mode 3: `verify` — Independent Blind Verification

1. **Dispatch Blind Verifier subagent**: Pass ONLY final deliverable paths/URLs (or `python3 scripts/lion.py claims explorer.json`) and acceptance gates. Withhold edit history and author rationale.
2. **Verify primary evidence**: Run real commands/tests, inspect files/viewports/screenshots, or run `python3 scripts/lion.py check explorer.json verifier.json --root <dir>` and `lion.py render` for the 4-column board.
3. **Completion criterion**: Every gate in the **Evidence Table** is `PASS` with attached proof; any item without directly observed evidence is `FAIL` and returns to execution.

## Mode 4: `enforce-audit` — Harden Mistakes & Prune Negative Assets

1. **Upgrade fixes up the ladder**: Convert root causes into types/schemas, API boundaries, tests/linters, or hooks/CI. Log genuinely unsolved hard limits in `IMPOSSIBLE.md` for future models.
2. **Audit instruction docs**: Run the bundled zero-dependency scanner:
   ```bash
   python3 scripts/audit_rules.py <AGENTS.md|CLAUDE.md|GEMINI.md|SKILL.md|dir>
   ```
3. **Completion criterion**: Output new automated guardrails (with passing run output), `audit_rules.py` report, and a **Safe-to-Delete Negative Asset List**.

## On-Demand References

| File | When to read |
|---|---|
| [references/modes.md](references/modes.md) | Dispatch templates for `challenge`, `tri-review`, `verify`, `enforce-audit`, plus Evidence Table |
| [references/briefs.md](references/briefs.md) | JSON claim schemas for multi-path `lion.py` Explorer / Verifier pipelines |
| [references/scenarios.md](references/scenarios.md) | Non-code mappings (product, content compression, ops cost, workflows) |
| [references/prompts.md](references/prompts.md) | Lauren Tan (`@poteto`) 15 prompts + Addy Osmani / Khazix framing |
| [references/hardening.md](references/hardening.md) | Decision cards, enforcement checklist, and `IMPOSSIBLE.md` template |
