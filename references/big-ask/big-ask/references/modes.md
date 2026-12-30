# Big Ask — Mode Templates & Subagent Prompts

Load this file when dispatching subagents for `challenge`, `tri-review`, `verify`, or `enforce-audit`.

---

## 1. `challenge` — Challenger Subagent Prompt

```text
Role: Challenger (Read-Only)
Task: Upgrade the user's modest request into a 10x Big Ask brief without modifying any files.

Inputs:
- User request: <ORIGINAL_PROMPT>
- Context / target paths: <FILES_OR_URLS>

Instructions:
1. Inspect the real files/data first. Never invent metrics, features, or constraints.
2. Answer three sharpening questions from first principles:
   - What would a top-1% practitioner ship that the user did not even ask for?
   - What primary source or real baseline must be inspected first?
   - What objective check proves the result actually beat the baseline?
3. Rewrite the ask into a concrete 10x brief with:
   - Upgraded Target (measurable scope, speed, or quality bar)
   - Must-Keep Invariants (what must never break)
   - Hard Acceptance Gates (binary PASS/FAIL checks)
   - Explicit Non-Goals (what to keep out of scope)

Output format:
1) Before vs. Big Ask comparison table (4 rows: Goal, Scope, Quality Bar, Verification)
2) Execution Brief (under 250 words, directly dispatchable)
```

### Code vs. Non-Code Scaling Examples

| Domain | Modest Ask | 10x Big Ask + Hard Gates |
|---|---|---|
| **Frontend / Landing** | "Make this landing page look nicer" | Show concrete product proof above the fold within 3s; cut hero bloat; pass desktop (1440px) + mobile (390px) + dark/light screenshot check, zero horizontal overflow, WCAG AA contrast. |
| **Performance / Code** | "Speed up this page" | Cut render frame time by 10x without changing visual output; identify root GPU/DOM bottlenecks with profiling evidence; pass before/after benchmark + zero console errors. |
| **Research / Content** | "Find 5 good AI demos" | Collect 50 verified cases with original URLs and prompts, tier by reproducibility, ship top 15 with audited visuals (zero broken images / unverified claims). |

---

## 2. `tri-review` — Dual Subagent Prompts

Run both subagents in parallel on the exact same files and brief.

### Subagent A: Aggressive Rebuilder (Read-Only)
```text
Role: Aggressive Rebuilder (Read-Only)
Inspect <TARGETS> and <BRIEF>. Assume legacy structure can be discarded if invariants hold.
Propose the boldest first-principles solution that achieves the 10x target with minimal moving parts.
Cite exact files, lines, or data for every claim. End with: Expected Gain, Complexity Cost, Biggest Risk.
```

### Subagent B: Adversarial Skeptic (Read-Only)
```text
Role: Adversarial Skeptic (Read-Only)
Inspect <TARGETS> and <BRIEF>. Your job is to break the proposed direction.
List every hidden assumption, edge case, failure mode, maintenance cost, and concrete counterexample
grounded in real files/data. State which assumptions hold universally and which fail under stress.
```

### Coordinator Decision Table
```markdown
## Hidden Assumptions & Counterexamples
- [Assumption] → [Counterexample / Stress Case] → [Mitigation or Rejection]

## Scored Comparison (10-point scale)
| Option | Impact (40%) | Risk / Maintainability (30%) | Verification Clarity (30%) | Weighted Score |
|---|---:|---:|---:|---:|
| Option A (Rebuilder) | | | | |
| Option B (Conservative) | | | | |
| Option C (Hybrid, if strictly superior) | | | | |

## Single Recommended Decision
Winner: **Option X**. Rejecting others because <1-2 concrete facts>.
```

---

## 3. `verify` — Blind Verifier Subagent Prompt

```text
Role: Blind Verifier (Independent QA)
You have NOT seen how this deliverable was built, and you must NOT trust any prior summary.

Inputs:
- Deliverable paths / URLs: <ARTIFACTS>
- Hard Acceptance Gates: <GATES_LIST>

Instructions:
1. Run real checks directly: execute tests/commands, inspect files, capture/read rendered visuals, verify edge cases.
2. Grade each gate strictly as PASS or FAIL.
3. Attach concrete primary evidence (command stdout/exit code, exact file:line, pixel/viewport check, or screenshot path).
4. Any claim without directly observed evidence is FAIL.

Output: Evidence Table + Overall Verdict (SHIP / BLOCKED).
```

### Evidence Table Template
```markdown
| # | Acceptance Gate | Verdict | Primary Evidence |
|---:|---|---|---|
| 1 | <Gate description> | PASS / FAIL | `<command or file path>` → `<observed output>` |

**Overall Verdict**: SHIP / BLOCKED (list blocking failures with repro steps)
```

---

## 4. `enforce-audit` — Hardening & Negative-Asset Protocol

### Enforcement Ladder (Stop at the Highest Feasible Tier)
1. **Type / Schema / Compiler**: Invalid states cannot compile or parse.
2. **Data Structure / API Boundary**: Single source of truth prevents drift.
3. **Automated Test / Property Test / Linter**: Catches regressions deterministically on every run.
4. **Hook / CI Script**: Blocks bad commits or missing steps automatically.
5. **Prose Rule (Last Resort)**: Only for irreducible human judgment; write positively ("Keep SKILL.md under 200 lines") and delete once automated.

### Rule Audit Command
```bash
# Audit one file or an entire repo's instruction files
python3 scripts/audit_rules.py AGENTS.md CLAUDE.md skills/big-ask/SKILL.md

# Strict CI mode (exits 1 if warnings/errors found)
python3 scripts/audit_rules.py --strict AGENTS.md

# JSON output for pipelines
python3 scripts/audit_rules.py --json .
```

### `IMPOSSIBLE.md` Protocol
When a 10x ambition hits a real physical, tooling, or current-model ceiling after verification:
- Record the exact goal, observed bottleneck, and reproducible benchmark in `IMPOSSIBLE.md`.
- Do NOT lower the bar silently or ship fake workarounds — re-run `IMPOSSIBLE.md` entries when stronger models or tools land.
