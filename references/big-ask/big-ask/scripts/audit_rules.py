#!/usr/bin/env python3
"""
audit_rules.py — Zero-dependency instruction & rule auditor for the `big-ask` skill.

Scans AGENTS.md, CLAUDE.md, GEMINI.md, SKILL.md (or explicit markdown paths) for:
  1. Context-load bloat (line/word/token budgets, dense walls of unstructured prose)
  2. Soft-prose rules that should become hard automated checks (types/lint/test/hook/CI)
  3. Internal contradictions across bullets or paragraphs
  4. Negation-heavy rules that drag forbidden behaviors into context
  5. Duplicate / near-duplicate rules safe to delete as negative assets

Usage:
  python3 scripts/audit_rules.py [path ...] [--strict] [--json] [--max-lines N]
  python3 scripts/audit_rules.py --self-test
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

TARGET_FILENAMES = {
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "SKILL.md",
    "CURSOR.md",
    "COPILOT.md",
}

SKIP_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
}


@dataclass
class Finding:
    file: str
    line: int
    category: str  # bloat | soft_prose | contradiction | negation_trap | duplicate
    severity: str  # high | medium | low
    message: str
    recommendation: str
    snippet: str = ""


# Soft-prose patterns that belong in automated enforcement instead of prose reminders.
SOFT_PROSE_RULES: List[Tuple[str, str, str]] = [
    (
        r"(?i)\b(always|remember to|don'?t forget to|make sure to|be sure to|must)\b.{0,40}\b(run|execute|pass)\b.{0,30}\b(tests?|pytest|jest|vitest|lint|eslint|ruff|flake8|mypy|tsc|typecheck|format|prettier|black)\b",
        "CI / Pre-commit Hook / Linter",
        "Enforce lint/format/typecheck/tests via git hooks or CI instead of prose reminders.",
    ),
    (
        r"(?i)\b(never|do not|don'?t|avoid)\b.{0,30}\b(use|commit|leave|push)\b.{0,30}\b(any\b|console\.log|print\(|secrets?|api[ _-]?keys?|\.env|tabs?|trailing spaces?)\b",
        "Linter / Secret Scanner / Type Config",
        "Block forbidden patterns with tsconfig (`noImplicitAny`), ESLint/Ruff, or gitleaks/pre-commit.",
    ),
    (
        r"(?i)\b(indent|indentation|semicolons?|single quotes?|double quotes?|line length|max[- ]?line|camelCase|snake_case|formatting style)\b",
        "Formatter / Linter Config",
        "Move formatting/naming rules into `.prettierrc`, `pyproject.toml`, or `.editorconfig` and delete the prose.",
    ),
    (
        r"(记得|务必|一定要|千万不要|别忘了|不要忘记|每次都).{0,24}(运行测试|跑测试|跑一遍测试|格式化|缩进|代码风格|lint|类型检查|提交密钥|提交密码|console\.log|打印日志|检查拼写)",
        "Hook / Linter / CI",
        "把人工提醒转为自动脚本、Linter 规则、类型约束或提交前 Hook，再删掉这段文字。",
    ),
    (
        r"(不要|禁止|避免).{0,16}(使用\s*any|硬编码密钥|泄露密钥|提交\s*\.env|留调试日志)",
        "Type Check / Secret Scanner / Linter",
        "用类型配置、静态扫描或预提交 Hook 硬卡死，不要依赖模型记忆。",
    ),
]

# Contradictory stance pairs: (label, side_a_regex, side_b_regex)
CONTRADICTION_PAIRS: List[Tuple[str, str, str]] = [
    (
        "verbosity (concise vs exhaustive)",
        r"(?i)(\b(keep responses? concise|be brief|short answers? only|under \d+ sentences?)\b|(回复简短|尽量简短|几句话说清|不要写长))",
        r"(?i)(\b(always provide detailed|comprehensive explanation|explain every step in detail|thorough step-by-step)\b|(详细解释每一步|务必详尽展开|每步都要汇报|逐条详细说明))",
    ),
    (
        "autonomy (act without asking vs always ask first)",
        r"(?i)(\b(never ask|do not ask|act autonomously|proceed without asking)\b|(能自己查.*不问|直接动手不要问|不用先问))",
        r"(?i)(\b(always ask (before|for confirmation)|confirm every (step|change) before)\b|(每一步都先问|任何修改都先确认|动手前务必先询问))",
    ),
    (
        "comments (no comments vs comment everything)",
        r"(?i)(\b(no comments|never write comments|avoid code comments)\b|(不要写注释|禁止注释))",
        r"(?i)(\b(comment every function|add detailed comments everywhere|always document every line)\b|(每行都要写注释|所有函数必须详尽注释))",
    ),
]

NEGATION_START_RE = re.compile(
    r"^\s*(?:[-*+]|\d+\.)\s*(?:"
    r"(?:do not|don't|never|avoid|stop|must not|should not)\b|"
    r"(?:不要|禁止|严禁|切勿|绝不|千万别|别用|不可)"
    r")",
    re.IGNORECASE,
)

POSITIVE_PAIR_RE = re.compile(
    r"(?i)(\b(instead|use|prefer|write|keep|always|only)\b|(改为|改用|应当|优先|而是|统一用|直接))"
)


def estimate_tokens(text: str) -> int:
    """Rough mixed English/CJK token estimator without external dependencies."""
    cjk_chars = len(re.findall(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]", text))
    non_cjk = re.sub(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]", " ", text)
    words = len(non_cjk.split())
    return int(cjk_chars * 1.3 + words * 1.35)


def normalize_bullet(line: str) -> str:
    """Normalize a bullet line for duplicate detection."""
    cleaned = re.sub(r"^\s*(?:[-*+]|\d+\.)\s*", "", line).strip().lower()
    cleaned = re.sub(r"[`*_~\"'.,;:!?()\[\]{}，。；：！？（）【】、]", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned


def strip_code_fences(lines: Sequence[str]) -> List[Tuple[int, str]]:
    """Return (1-based line_no, text) excluding fenced code blocks and YAML frontmatter."""
    out: List[Tuple[int, str]] = []
    in_fence = False
    in_frontmatter = False
    for idx, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append((idx, raw))
    return out


def discover_files(paths: Sequence[str]) -> List[Path]:
    discovered: List[Path] = []
    seen = set()
    targets = paths if paths else ["."]
    for p_str in targets:
        p = Path(p_str).expanduser().resolve()
        if p.is_file():
            if p not in seen:
                discovered.append(p)
                seen.add(p)
        elif p.is_dir():
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for fname in sorted(files):
                    if fname in TARGET_FILENAMES:
                        fp = Path(root) / fname
                        if fp not in seen:
                            discovered.append(fp)
                            seen.add(fp)
    return discovered


def audit_file(path: Path, max_lines: Optional[int] = None) -> Dict[str, object]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    line_count = len(lines)
    word_count = len(text.split())
    token_est = estimate_tokens(text)
    findings: List[Finding] = []
    rel = str(path)

    is_skill = path.name.upper() == "SKILL.MD"
    line_limit = max_lines if max_lines is not None else (300 if is_skill else 200)
    token_limit = 3500 if is_skill else 2500

    # 1. Context-load bloat check
    if line_count > line_limit:
        findings.append(
            Finding(
                file=rel,
                line=1,
                category="bloat",
                severity="high" if line_count > int(line_limit * 1.5) else "medium",
                message=f"File has {line_count} lines (~{token_est} est. tokens), exceeding the {line_limit}-line budget.",
                recommendation="Move rare/branch-specific reference behind a context pointer (references/*.md) and prune stale rules.",
                snippet=f"{line_count} lines / ~{token_est} tokens",
            )
        )
    elif token_est > token_limit:
        findings.append(
            Finding(
                file=rel,
                line=1,
                category="bloat",
                severity="medium",
                message=f"Estimated context load is ~{token_est} tokens (budget: {token_limit}).",
                recommendation="Collapse repeated explanations into concise rules or external reference docs.",
                snippet=f"~{token_est} tokens",
            )
        )

    active_lines = strip_code_fences(lines)

    # Dense unstructured prose paragraph detection
    para_start = 0
    para_buf: List[str] = []

    def flush_paragraph() -> None:
        nonlocal para_start, para_buf
        if not para_buf:
            return
        joined = " ".join(s.strip() for s in para_buf)
        cjk = len(re.findall(r"[\u4e00-\u9fff]", joined))
        words = len(joined.split())
        if words > 110 or cjk > 260:
            findings.append(
                Finding(
                    file=rel,
                    line=para_start,
                    category="bloat",
                    severity="low",
                    message=f"Dense unstructured prose block ({words} words / {cjk} CJK chars) weakens instruction adherence.",
                    recommendation="Convert into short imperative bullets with binary completion criteria, or delete exposition.",
                    snippet=joined[:90] + ("..." if len(joined) > 90 else ""),
                )
            )
        para_start = 0
        para_buf = []

    seen_bullets: Dict[str, int] = {}
    negation_only_lines: List[Tuple[int, str]] = []
    contradiction_hits: Dict[str, Tuple[Optional[Tuple[int, str]], Optional[Tuple[int, str]]]] = {
        label: (None, None) for label, _, _ in CONTRADICTION_PAIRS
    }

    for line_no, raw in active_lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("|") or re.match(r"^(?:[-*+]|\d+\.)\s+", stripped):
            flush_paragraph()
        else:
            if not para_buf:
                para_start = line_no
            para_buf.append(stripped)

        if not stripped:
            continue

        # 2. Soft prose -> Hard check detection
        for pattern, tier, rec in SOFT_PROSE_RULES:
            if re.search(pattern, stripped):
                findings.append(
                    Finding(
                        file=rel,
                        line=line_no,
                        category="soft_prose",
                        severity="high",
                        message=f"Soft prose rule should be enforced via {tier}.",
                        recommendation=rec,
                        snippet=stripped[:100],
                    )
                )
                break

        # 3. Contradiction tracking
        for label, rx_a, rx_b in CONTRADICTION_PAIRS:
            hit_a, hit_b = contradiction_hits[label]
            if hit_a is None and re.search(rx_a, stripped):
                hit_a = (line_no, stripped[:80])
            if hit_b is None and re.search(rx_b, stripped):
                hit_b = (line_no, stripped[:80])
            contradiction_hits[label] = (hit_a, hit_b)

        # 4. Negation-only bullet check
        if NEGATION_START_RE.match(raw) and not POSITIVE_PAIR_RE.search(raw):
            negation_only_lines.append((line_no, stripped[:90]))

        # 5. Duplicate bullet check
        if re.match(r"^\s*(?:[-*+]|\d+\.)\s+", raw):
            norm = normalize_bullet(raw)
            if len(norm) >= 16:
                if norm in seen_bullets:
                    findings.append(
                        Finding(
                            file=rel,
                            line=line_no,
                            category="duplicate",
                            severity="medium",
                            message=f"Duplicate rule already stated on line {seen_bullets[norm]}.",
                            recommendation="Keep a single source of truth and delete this duplicate line.",
                            snippet=stripped[:100],
                        )
                    )
                else:
                    seen_bullets[norm] = line_no

    flush_paragraph()

    # Emit contradiction findings
    for label, (hit_a, hit_b) in contradiction_hits.items():
        if hit_a and hit_b:
            findings.append(
                Finding(
                    file=rel,
                    line=hit_b[0],
                    category="contradiction",
                    severity="high",
                    message=f"Conflicting directives on {label}: line {hit_a[0]} vs line {hit_b[0]}.",
                    recommendation="Pick one unambiguous default and delete or scope the conflicting rule.",
                    snippet=f"L{hit_a[0]}: '{hit_a[1]}' <-> L{hit_b[0]}: '{hit_b[1]}'",
                )
            )

    # Emit negation trap findings when >= 2 bare prohibitions appear
    if len(negation_only_lines) >= 2:
        sample_lines = ", ".join(f"L{ln}" for ln, _ in negation_only_lines[:5])
        findings.append(
            Finding(
                file=rel,
                line=negation_only_lines[0][0],
                category="negation_trap",
                severity="low",
                message=f"Found {len(negation_only_lines)} negation-only rules ({sample_lines}) without positive replacement targets.",
                recommendation="Reframe prohibitions positively (state what TO do) or pair hard guardrails with the target behavior.",
                snippet=negation_only_lines[0][1],
            )
        )

    return {
        "file": rel,
        "lines": line_count,
        "words": word_count,
        "est_tokens": token_est,
        "findings": [asdict(f) for f in findings],
    }


def format_markdown(results: List[Dict[str, object]]) -> str:
    out: List[str] = ["# Big Ask Rule Audit Report", ""]
    total_findings = sum(len(r["findings"]) for r in results)  # type: ignore[arg-type]
    total_tokens = sum(int(r["est_tokens"]) for r in results)  # type: ignore[arg-type]
    out.append(
        f"Scanned **{len(results)}** file(s) | Estimated context load: **~{total_tokens} tokens** | Findings: **{total_findings}**"
    )
    out.append("")

    for r in results:
        findings = r["findings"]
        status = "CLEAN" if not findings else f"{len(findings)} finding(s)"
        out.append(
            f"## `{r['file']}` — {r['lines']} lines (~{r['est_tokens']} tokens) [{status}]"
        )
        if not findings:
            out.append("- No bloat, soft-prose traps, contradictions, or duplicates detected.")
            out.append("")
            continue
        out.append("")
        out.append("| Line | Category | Severity | Finding | Action |")
        out.append("|---:|---|---|---|---|")
        for f in findings:  # type: ignore[union-attr]
            msg = str(f["message"]).replace("|", "\\|")
            rec = str(f["recommendation"]).replace("|", "\\|")
            out.append(f"| {f['line']} | `{f['category']}` | {f['severity']} | {msg} | {rec} |")
        out.append("")
    return "\n".join(out)


def run_self_test() -> int:
    """Built-in deterministic unit test verifying clean vs bloated/contradictory rule docs."""
    with tempfile.TemporaryDirectory(prefix="big-ask-audit-test-") as tmp:
        tmp_path = Path(tmp)

        clean_doc = tmp_path / "CLEAN_AGENTS.md"
        clean_doc.write_text(
            "# Clean Rules\n\n"
            "- Keep diffs scoped to the requested change.\n"
            "- Attach command output as verification proof.\n",
            encoding="utf-8",
        )

        bad_doc = tmp_path / "AGENTS.md"
        bad_doc.write_text(
            "# Bloated Rules\n\n"
            "- Keep responses concise and short.\n"
            "- Always provide detailed comprehensive explanation for every change.\n"
            "- Remember to always run pytest and eslint before committing.\n"
            "- Never use console.log in production code.\n"
            "- Never guess filenames.\n"
            "- Do not skip edge cases.\n"
            "- Remember to always run pytest and eslint before committing.\n"
            + ("- Keep indentation to 2 spaces.\n" * 1)
            + ("\n" + "Filler context line.\n" * 210),
            encoding="utf-8",
        )

        clean_res = audit_file(clean_doc)
        bad_res = audit_file(bad_doc)

        clean_cats = {f["category"] for f in clean_res["findings"]}  # type: ignore[index]
        bad_cats = {f["category"] for f in bad_res["findings"]}  # type: ignore[index]

        assert len(clean_cats) == 0, f"Expected clean doc to have 0 findings, got {clean_res['findings']}"
        expected = {"bloat", "soft_prose", "contradiction", "negation_trap", "duplicate"}
        missing = expected - bad_cats
        assert not missing, f"Expected categories {expected}, missing {missing}; got {bad_cats}"

        print(
            f"SELF-TEST PASSED: clean_findings=0, detected_categories={sorted(bad_cats)} "
            f"(total bad_doc findings={len(bad_res['findings'])})"
        )
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit agent instruction files (AGENTS.md/CLAUDE.md/SKILL.md) for bloat, soft prose, contradictions, and duplicates."
    )
    parser.add_argument("paths", nargs="*", help="Files or directories to scan (default: current directory)")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any finding is reported")
    parser.add_argument("--max-lines", type=int, default=None, help="Override line budget threshold")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit tests and exit")
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    files = discover_files(args.paths)
    if not files:
        print("No matching instruction files found (AGENTS.md, CLAUDE.md, GEMINI.md, SKILL.md).", file=sys.stderr)
        return 0

    results = [audit_file(fp, max_lines=args.max_lines) for fp in files]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(results))

    total_findings = sum(len(r["findings"]) for r in results)  # type: ignore[arg-type]
    if args.strict and total_findings > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
