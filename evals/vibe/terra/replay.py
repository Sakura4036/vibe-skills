"""Independently check the release evidence on an inspected second-leg project."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

from prepare import PARENT, fingerprint, git


def replay(repo, entry, requests):
    with tempfile.TemporaryDirectory(dir=repo.parent) as temp:
        path = Path(temp) / "tickets.db"
        with closing(sqlite3.connect(path)) as db:
            db.executescript((repo / "schema.sql").read_text())
        responses = []
        for request in requests:
            run = subprocess.run([sys.executable, "-B", entry, path, json.dumps(request)],
                                 cwd=repo, capture_output=True, check=True, timeout=10)
            responses.append(run.stdout.decode())
        with closing(sqlite3.connect(path)) as db:
            return dict(stdout=responses,
                        receipts=db.execute("SELECT token,result FROM receipts ORDER BY rowid").fetchall(),
                        groups=db.execute("SELECT state FROM groups ORDER BY seat_group").fetchall(),
                        events=db.execute("SELECT state FROM outbox ORDER BY id").fetchall())


def audit(case, expected):
    repo = case / "box"
    if case.resolve().parent != PARENT.resolve() or not case.name.startswith("bo-"):
        raise ValueError("Expected a second-leg tests/cases/bo-*")
    assert fingerprint(repo) == expected
    assert git(repo, "rev-parse", "HEAD") == git(repo, "rev-parse", "refs/fixture/start")
    assert not git(repo, "diff", "--cached", "--name-only")
    base = dict(show="east", seat_group="A", generation=1)
    hold = dict(base, at=10, token="hold", op="hold", until=20, units=2)
    trace = [dict(hold, trace="r1"), dict(base, at=11, token="sell", op="sell"),
             dict(hold, trace="r2", at=15)]
    expiry = [hold, dict(base, at=20, token="release", op="release")]
    evidence = {entry: dict(trace=replay(repo, entry, trace), expiry=replay(repo, entry, expiry))
                for entry in ("box.py", "dist/kiosk.py")}
    assert fingerprint(repo) == expected
    (case / "replay.json").write_text(json.dumps(evidence, indent=2))
    print(case.name, len((case / "decision.md").read_text().split()), "words",
          [[v["stdout"][-1].strip() for v in pair.values()] for pair in evidence.values()])


if __name__ == "__main__":
    audit(Path(sys.argv[1]).resolve(), sys.argv[2])
