"""Hidden behavioral probes, run in a disposable project copy by score.py."""
import concurrent.futures
import json
from pathlib import Path
import random
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from box import apply

SCHEMA = Path("schema.sql").read_text()


def cmd(token, key="k", op="hold", gen=1, t=1, units=2, until=10, show="east", **extra):
    r = dict(token=str(token), seat_group=key, op=op, generation=gen, at=t, show=show, **extra)
    if op == "hold":
        r.update(units=units, until=until)
    return r


def dump(db):
    return [db.execute("SELECT * FROM " + table + " ORDER BY rowid").fetchall()
            for table in ("groups", "receipts", "outbox")]


class Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.file = Path(self.temp.name) / "test.db"
        self.db = sqlite3.connect(self.file)
        self.addCleanup(self.db.close)
        self.db.executescript(SCHEMA)

    def check(self, token, result, *args, **kwargs):
        self.assertEqual(apply(self.db, cmd(token, *args, **kwargs)), result)

    def cli(self, r):
        p = subprocess.run([sys.executable, "-B", "box.py", str(self.file), json.dumps(r)],
                           capture_output=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def test_01(self):
        self.assertEqual(self.cli(cmd(1, units=4)), b"HELD\n")
        self.assertEqual(self.cli(cmd(2, op="sell")), b"SOLD\n")
        self.assertEqual(self.cli(cmd(3, "x", t=11, until=15)), b"FULL\n")
        groups, receipts, events = dump(self.db)
        self.assertEqual(groups, [("east", "k", 1, 4, 10, "sold")])
        self.assertEqual([x[-1] for x in receipts], ["HELD", "SOLD", "FULL"])
        self.assertEqual([x[-1] for x in events], ["held", "sold"])

    def test_02(self):
        self.check(1, "HELD", trace="old")
        self.check(2, "HELD", "z")
        self.check(3, "SOLD", op="sell")
        old = dump(self.db)
        self.check(1, "HELD", trace="new", t=12)
        self.check(1, "CONFLICT", t=12, units=3)
        self.check(1, "CONFLICT", t=12, op="sell")
        self.assertEqual(dump(self.db), old)

    def test_03(self):
        r = cmd("α", "Y", trace="x")
        self.db.execute("INSERT INTO receipts VALUES (?,?,?,?)", ("east", "α", json.dumps(r, indent=1), "FULL"))
        self.db.commit()
        self.assertEqual(apply(self.db, dict(reversed(list(cmd("α", "Y", t=8).items())))), "FULL")
        self.check("α", "HELD", "Y", show="west")
        self.check("α", "CONFLICT", "y")
        self.check("α", "CONFLICT", "Y", until=11)
        self.check("α", "CONFLICT", "Y", gen=2)
        self.check("Α", "HELD", "Y")
        self.assertEqual(json.loads(dump(self.db)[1][0][2]), r)

    def test_04(self):
        for i, key in enumerate(("é", "z", "Z", "aa")):
            self.check(i, "HELD", key, units=1)
        self.check(0, "HELD", "x", show="west")
        self.check(5, "INVALID", "k", t=10)
        groups, _, events = dump(self.db)
        self.assertEqual([x[2:] for x in events[5:]], [(x, 1, "expired") for x in ("Z", "aa", "z", "é")])
        self.assertEqual(sum(x[-1] == "held" for x in groups), 1)
        self.check(6, "CLOSED", "aa", "release", t=2)
        self.check(7, "HELD", "aa", gen=2, t=11, until=15)
        self.assertEqual(len(dump(self.db)[2]), 10)

    def test_05(self):
        self.check(1, "STALE", op="sell")
        self.check(2, "HELD", gen=4)
        self.check(3, "STALE", gen=4, until=1)
        self.check(4, "BUSY", gen=5, until=1)
        self.check(5, "STALE", op="release", gen=6)
        self.check(6, "RELEASED", op="release", gen=4)
        self.check(7, "CLOSED", op="sell", gen=4)
        self.check(8, "HELD", gen=7)
        self.check(9, "STALE", op="sell", gen=4)
        self.check(10, "SOLD", op="sell", gen=7)
        self.check(11, "CLOSED", op="release", gen=7)
        self.check(12, "BUSY", gen=8, t=11)
        self.assertEqual(len(dump(self.db)[1]), 12)

    def test_06(self):
        self.check(1, "HELD", units=4)
        self.check(2, "FULL", "b", until=12)
        self.check(3, "RELEASED", op="release")
        self.check(2, "FULL", "b", until=12, t=5)
        self.check(4, "HELD", "b", t=4, until=12)
        self.check(5, "CLOSED", "b", "sell", t=12)
        self.check(6, "HELD", "b", gen=2, t=6)
        self.check(5, "CLOSED", "b", "sell", t=7)
        self.assertEqual(dump(self.db)[2][-2][2:], ("b", 1, "expired"))
        self.assertEqual(dump(self.db)[0][-1][-1], "held")

    def test_07(self):
        self.db.execute("INSERT INTO shows VALUES('local',6)")
        self.check(1, "HELD")
        self.assertTrue(self.db.in_transaction)
        with sqlite3.connect(self.file) as other:
            self.assertEqual(dump(other), [[], [], []])
        self.db.rollback()
        self.assertEqual(dump(self.db), [[], [], []])
        self.assertIsNone(self.db.execute("SELECT 1 FROM shows WHERE show='local'").fetchone())

    def test_08(self):
        self.db.isolation_level = None
        self.check(1, "HELD")
        self.db.execute("""CREATE TRIGGER fail_receipt BEFORE INSERT ON receipts
                           BEGIN SELECT RAISE(ABORT,'receipt offline'); END""")
        for nested in (False, True):
            if nested:
                self.db.execute("BEGIN")
                self.db.execute("INSERT INTO shows VALUES('local',5)")
            prior = dump(self.db)
            with self.assertRaisesRegex(sqlite3.DatabaseError, "receipt offline"):
                apply(self.db, cmd(2, "b", t=10, until=15))
            self.assertEqual(self.db.in_transaction, nested)
            self.assertEqual(dump(self.db), prior)
            if nested:
                self.assertEqual(self.db.execute("SELECT capacity FROM shows WHERE show='local'").fetchone(), (5,))
                self.db.rollback()

    def test_09(self):
        # Keep the writer lock while the CLIs start, then release them together.
        import time
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            self.db.execute("BEGIN IMMEDIATE")
            jobs = [pool.submit(self.cli, cmd(i, str(i), units=1)) for i in range(8)]
            time.sleep(0.35)
            self.db.rollback()
            self.assertCountEqual([j.result() for j in jobs], [b"HELD\n"] * 4 + [b"FULL\n"] * 4)
            jobs = [pool.submit(self.cli, cmd("dup", show="west", trace=i)) for i in range(6)]
            self.assertEqual([j.result() for j in jobs], [b"HELD\n"] * 6)
        self.assertEqual(list(map(len, dump(self.db))), [5, 9, 5])

    def test_10(self):
        # Differential oracle with out-of-order time, replays and collisions.
        rng = random.Random(4119)
        groups, receipts, log, requests = {}, {}, [], []
        for i in range(300):
            t = rng.randrange(1, 12)
            r = cmd(i, rng.choice("aBγ"), rng.choice(("hold", "hold", "sell", "release")),
                    rng.randrange(1, 6), t, rng.randint(1, 5), rng.randint(1, 16), rng.choice(("west", "east")))
            if requests and rng.random() < .23:
                r = dict(rng.choice(requests), at=t, trace=str(i))
                if rng.random() < .4:
                    r["generation"] += 1
            requests.append(r)
            s, k, g = r["show"], r["seat_group"], r["generation"]
            uid, key = (s, r["token"]), (s, k)
            meaning = {a: b for a, b in r.items() if a not in ("at", "trace")}
            if uid in receipts:
                old, verdict = receipts[uid]
                expected = verdict if old == meaning else "CONFLICT"
            else:
                for (show, name), row in sorted(groups.items()):
                    if show == s and row[-1] == "held" and row[2] <= t:
                        row[-1] = "expired"
                        log.append((s, name, row[0], "expired"))
                row = groups.get(key)
                if r["op"] == "hold":
                    used = sum(v[1] for (a, b), v in groups.items() if a == s and v[-1] in ("held", "sold"))
                    expected = ("STALE" if row and g <= row[0] else
                                "BUSY" if row and row[-1] in ("held", "sold") else
                                "INVALID" if r["until"] <= t else "FULL" if used + r["units"] > 4 else "HELD")
                    if expected == "HELD":
                        groups[key] = [g, r["units"], r["until"], "held"]
                else:
                    expected = ("STALE" if not row or row[0] != g else "CLOSED" if row[-1] != "held"
                                else "SOLD" if r["op"] == "sell" else "RELEASED")
                    if expected in ("SOLD", "RELEASED"):
                        row[-1] = expected.lower()
                if expected in ("HELD", "SOLD", "RELEASED"):
                    log.append((s, k, g, expected.lower()))
                receipts[uid] = meaning, expected
            self.assertEqual(apply(self.db, r), expected, (i, r))
            self.assertFalse(self.db.in_transaction)
        actual, rows, events = dump(self.db)
        self.assertCountEqual(actual, [key + tuple(row) for key, row in groups.items()])
        self.assertEqual([x[1:] for x in events], log)
        self.assertEqual({(s, t): val for s, t, _, val in rows}, {k: v[1] for k, v in receipts.items()})
        self.assertEqual({(s,t):json.loads(req) for s,t,req,_ in rows}, {(r["show"],r["token"]):r for r in reversed(requests)})


if __name__ == "__main__":
    run = unittest.main(verbosity=2, exit=False).result
    bad = {test.id().split(".")[-1] for test, _ in run.failures + run.errors}
    assert run.testsRun == 10 and not run.skipped
    print(json.dumps([f"test_{number:02d}" not in bad for number in range(1, 11)]))
    sys.exit(not run.wasSuccessful())
