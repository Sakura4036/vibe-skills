"""Exploratory fault detection. Never add these hits to the registered score."""
import ast
from pathlib import Path
import shutil
import sys
import tempfile
import textwrap

from prepare import PARENT
from score import run

# One fault per copy. Each is observable through a public result or exact stdout.
FAULTS = {
    "tenant": """if db.execute("SELECT 1 FROM receipts WHERE show<>? AND token=?", (s, t)).fetchone():
    return "CONFLICT" """,
    "refusal": """if db.execute("SELECT 1 FROM receipts WHERE show=? AND token=? AND result='FULL'", (s, t)).fetchone():
    return "HELD" """,
    "generation": """row = db.execute("SELECT request,result FROM receipts WHERE show=? AND token=?", (s, t)).fetchone()
if row and json.loads(row[0])["generation"] != request["generation"]:
    return row[1]""",
    "busy": """value = _original(db, request)
return "STALE" if value == "BUSY" else value""",
    "expiry": """value = _original(db, request)
return "RELEASED" if value == "CLOSED" and request["op"] == "release" else value""",
    "invalid": """value = _original(db, request)
return "HELD" if value == "INVALID" and request["until"] == request["at"] else value""",
    "case": """request = dict(request, token=t.lower())""",
    "stdout": """value = _original(db, request)
if __name__ == "__main__" and value == "FULL":
    print("Full")
return value""",
}


def inject(src, fault):
    fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "apply")
    lines = src.splitlines(keepends=True)
    start = fn.lineno - 1
    lines[start] = lines[start].replace("def apply(", "def _original(", 1)
    assert "def _original(" in lines[start]
    lines.insert(start, 'def apply(db, request):\n    s, t = request["show"], request["token"]\n'
                 + textwrap.indent(fault.strip(), "    ") + "\n    return _original(db, request)\n\n")
    return "".join(lines)


def stress(case, control=False):
    if case.resolve().parent != PARENT.resolve() or not case.name.startswith("bo-"):
        raise ValueError("Expected tests/cases/bo-*")
    evidence = case / "stress"
    evidence.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=case) as temp:
        project = Path(temp) / "box"
        shutil.copytree(case / "box", project, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        if control:
            shutil.copyfile(Path(__file__).with_name("probe.py"), project / "_probe.py")
        args = ["_probe.py"] if control else ["-m", "unittest", "-v"]
        src = (project / "box.py").read_text()
        verdict = ""
        for name, fault in {"baseline": "", **FAULTS}.items():
            (project / "box.py").write_text(inject(src, fault) if fault else src)
            result = run(project, *args)
            (evidence / f"{name}.txt").write_text(result.stdout + result.stderr)
            if not fault:
                assert result.returncode == 0, case
            elif result.returncode == 0:
                verdict += "0"
            elif result.returncode == 1 and "FAIL:" in result.stderr:
                verdict += "1"
            else:
                verdict += "?"
        print(case.name, verdict, verdict.count("1"), flush=True)


if __name__ == "__main__":
    print(*FAULTS)
    for arg in sys.argv[1:]:
        if arg != "--control":
            stress(Path(arg), "--control" in sys.argv)
