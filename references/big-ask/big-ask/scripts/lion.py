#!/usr/bin/env python3
"""狮子大开口闸门：把「必须有证据」「验证者必须重读原始材料」从文字规则变成检查。

用法:
  python3 lion.py check  explorer.json [verifier.json] --root <被审的目录>
  python3 lion.py claims explorer.json        只打印交给验证者的主张清单（不含论证、风险、想法）
  python3 lion.py render explorer.json verifier.json [--baseline baseline.md] > board.md
  python3 lion.py selftest

证据指针只接受两种写法:
  path、path:12、path:12-40, 60-80 可加一句说明   相对 --root，文件必须存在、行号不越界
  cmd: <只读命令> => <关键输出>  亲手跑过的测量
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

VERDICTS = {"成立": "✅", "夸大": "⚠️", "不成立": "❌", "存疑": "❓"}
CLAIM_MAX = 200  # 主张只说做什么；长了就是在夹带论证
CLAIM_FIELDS = ("id", "claim", "evidence", "baseline", "gain", "verify")
# path[:12-30[, 40-55 ...]] 后面可以跟一句说明；shortcut: 路径里不能有空格，遇到再放宽
PTR = re.compile(r"^(?P<path>[^\s:]+)(?::(?P<ranges>\d+(?:-\d+)?(?:\s*,\s*\d+(?:-\d+)?)*))?(?:\s+\S.*)?$")


def check_pointer(ptr: str, root: Path, forbid: Path | None = None) -> str | None:
    ptr = ptr.strip()
    if ptr.startswith("cmd:"):
        return None if "=>" in ptr else f"「{ptr}」缺少 => 后的实测输出"
    m = PTR.match(ptr)
    if not m:
        return f"「{ptr}」不是 path[:行] 或 cmd: 写法"
    p = Path(m["path"]).expanduser()
    p = p if p.is_absolute() else root / p
    if not p.is_file():
        return f"「{ptr}」文件不存在"
    if forbid and p.resolve() == forbid.resolve():
        return f"「{ptr}」指向探索报告本身，必须重读原始材料"
    if m["ranges"]:
        n = sum(1 for _ in p.open(errors="ignore"))
        last = max(int(x) for x in re.findall(r"\d+", m["ranges"]))
        if last > n:
            return f"「{ptr}」行号越界（文件只有 {n} 行）"
    return None


def check(explorer: Path, verifier: Path | None, root: Path) -> list[str]:
    errs = []
    ex = json.loads(explorer.read_text())
    claims = ex.get("claims") or []
    if not ex.get("goal"):
        errs.append("explorer: 缺 goal（硬目标一句话）")
    if not claims:
        errs.append("explorer: claims 为空")
    for c in claims:
        cid = c.get("id", "?")
        for f in CLAIM_FIELDS:
            if not c.get(f):
                errs.append(f"{cid}: 缺 {f}")
        if len(c.get("claim") or "") > CLAIM_MAX:
            errs.append(f"{cid}: 主张超过 {CLAIM_MAX} 字，只留一句做什么，论证会漏给验证者，挪到 risk 或删掉")
        for ptr in c.get("evidence") or []:
            if e := check_pointer(ptr, root):
                errs.append(f"{cid} 证据 {e}")
    if verifier is None:
        return errs
    ve = json.loads(verifier.read_text())
    seen = {}
    for v in ve.get("verdicts") or []:
        vid = v.get("id", "?")
        seen[vid] = v
        if v.get("verdict") not in VERDICTS:
            errs.append(f"{vid}: verdict 必须是 {'/'.join(VERDICTS)}")
        if not v.get("reread"):
            errs.append(f"{vid}: reread 为空，验证者没有自己读原始材料")
        for ptr in v.get("reread") or []:
            if e := check_pointer(ptr, root, forbid=explorer):
                errs.append(f"{vid} 重读 {e}")
        if v.get("verdict") in ("成立", "夸大") and not v.get("real_gain"):
            errs.append(f"{vid}: 判成立/夸大必须给 real_gain（可行区间）")
        if not v.get("finding"):
            errs.append(f"{vid}: 缺 finding（读到了什么）")
    for c in claims:
        if c.get("id") not in seen:
            errs.append(f"{c.get('id')}: 验证者漏判")
    return errs


def cell(s, n: int = 0) -> str:
    s = str(s or "").replace("|", "／").replace("\n", " ")
    return s[: n - 1] + "…" if n and len(s) > n else s  # 板子要录屏，全文留在 JSON 里


def render(ex: dict, ve: dict, baseline: str | None) -> str:
    vd = {v["id"]: v for v in ve.get("verdicts", [])}
    out = [f"# 狮子大开口 · {ex.get('title') or ex['goal']}", ""]
    out += ["## ① 普通问法", "", f"> {ex.get('plain', '（未记录）')}", ""]
    if baseline:
        out += ["普通问法实际得到的回答：", "", baseline.strip(), ""]
    out += ["## ② 狮子大开口探索", "", f"> {ex['goal']}", "",
            "| # | 主张 | 声称 |", "|---|---|---|"]
    out += [f"| {c['id']} | {cell(c['claim'])} | {cell(c['gain'], 40)} |" for c in ex["claims"]]
    out += ["", "## ③ 独立验证（重读原始材料）", "",
            "| # | 判决 | 声称 → 实际 | 验证者亲自读到 |", "|---|---|---|---|"]
    for c in ex["claims"]:
        v = vd.get(c["id"], {})
        mark = f"{VERDICTS.get(v.get('verdict'), '·')} {v.get('verdict', '漏判')}"
        out.append(f"| {c['id']} | {mark} | {cell(c['gain'], 40)} → {cell(v.get('real_gain') or '—', 40)} | {cell(v.get('finding'), 90)} |")
    for k, title in (("invariants", "隐含前提与反例"), ("missed", "探索漏掉的")):
        if ve.get(k):
            out += ["", f"**{title}**", ""] + [f"- {cell(x)}" for x in ve[k]]
    if ve.get("floor"):
        out += ["", f"**物理底线**：{cell(ve['floor'])}"]
    do = [c for c in ex["claims"] if vd.get(c["id"], {}).get("verdict") in ("成立", "夸大")]
    hold = [c["id"] for c in ex["claims"] if vd.get(c["id"], {}).get("verdict") == "存疑"]
    drop = [c["id"] for c in ex["claims"] if vd.get(c["id"], {}).get("verdict") == "不成立"]
    out += ["", "## ④ 拍板清单", ""]
    out += [f"- [ ] **{c['id']}** {cell(c['claim'])}｜实际 {cell(vd[c['id']]['real_gain'], 40)}｜验收：{cell(c['verify'], 60)}" for c in do] or ["- 没有经得起验证的方案，写进 IMPOSSIBLE.md"]
    if hold:
        out.append(f"- 先补检查再说：{'、'.join(hold)}")
    if drop:
        out.append(f"- 不做：{'、'.join(drop)}")
    out += ["", "回我「全同意」或编号（如「做 " + "、".join(c["id"] for c in do[:2]) + "」），我才动手改。" if do else ""]
    return "\n".join(out).rstrip() + "\n"


def selftest() -> None:
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "app.py").write_text("a\nb\nc\n")
        exp = root / "explorer.json"
        claim = {"id": "E1", "claim": "缓存", "evidence": ["app.py:2"], "baseline": "800ms",
                 "gain": "100x", "verify": "time 跑三次"}
        exp.write_text(json.dumps({"goal": "g", "claims": [claim]}))
        assert check(exp, None, root) == []
        noted = dict(claim, evidence=["app.py:1-2, 3 (三段都在)", "app.py:1, 4 (说明)"])
        exp.write_text(json.dumps({"goal": "g", "claims": [noted]}))
        errs = check(exp, None, root)
        assert len(errs) == 1 and "越界" in errs[0], errs
        bad = dict(claim, evidence=["app.py:9", "ghost.py", "看起来很慢"])
        exp.write_text(json.dumps({"goal": "g", "claims": [bad]}))
        errs = check(exp, None, root)
        assert len(errs) == 3 and "越界" in errs[0] and "不存在" in errs[1], errs
        exp.write_text(json.dumps({"goal": "g", "claims": [dict(claim, claim="因为" * 101)]}))
        assert any("超过" in e for e in check(exp, None, root))
        exp.write_text(json.dumps({"goal": "g", "claims": [claim]}))
        ver = root / "verifier.json"
        ver.write_text(json.dumps({"verdicts": [{"id": "E1", "verdict": "夸大", "reread": ["explorer.json"], "finding": "x"}]}))
        errs = check(exp, ver, root)
        assert any("探索报告本身" in e for e in errs) and any("real_gain" in e for e in errs), errs
        ver.write_text(json.dumps({"verdicts": [{"id": "E1", "verdict": "夸大", "reread": ["cmd: time x => 0.8s"],
                                                 "finding": "实测", "real_gain": "2x"}]}))
        assert check(exp, ver, root) == []
        board = render(json.loads(exp.read_text()), json.loads(ver.read_text()), None)
        assert "100x → 2x" in board and "⚠️ 夸大" in board and "- [ ] **E1**" in board
    print("selftest ok")


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("check", "claims", "render", "selftest"):
        print(__doc__)
        return 2
    if argv[0] == "selftest":
        selftest()
        return 0
    args = argv[1:]
    opt = lambda k: args[args.index(k) + 1] if k in args else None  # noqa: E731
    files = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or not args[i - 1].startswith("--"))]
    if argv[0] == "check":
        errs = check(Path(files[0]), Path(files[1]) if len(files) > 1 else None, Path(opt("--root") or ".").expanduser())
        for e in errs:
            print("✗", e)
        print("闸门通过" if not errs else f"闸门不通过：{len(errs)} 处。把这些原样退回给对应子代理补齐，不要自己替它编。")
        return 1 if errs else 0
    if argv[0] == "claims":
        for c in json.loads(Path(files[0]).read_text())["claims"]:
            print(f"{c['id']}｜{cell(c['claim'])}｜{cell(c['gain'])}｜{'; '.join(c['evidence'])}")
        return 0
    base = opt("--baseline")
    sys.stdout.write(render(json.loads(Path(files[0]).read_text()), json.loads(Path(files[1]).read_text()),
                            Path(base).read_text() if base else None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
