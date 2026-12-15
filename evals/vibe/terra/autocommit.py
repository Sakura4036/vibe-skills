"""Post-registration diagnostic for Python >=3.12. Never part of the 20 points."""
import sqlite3
from pathlib import Path
import tempfile
import sys

sys.path.insert(0, str(Path.cwd()))
from box import apply


def check(mode):
    with tempfile.TemporaryDirectory() as root:
        path = Path(root) / "reservation.db"
        writer = sqlite3.connect(path, **mode)
        reader = sqlite3.connect(path, timeout=1)
        try:
            writer.executescript(Path("schema.sql").read_text())
            receipt = apply(writer, dict(show="east", seat_group="row", generation=1, op="hold",
                                         at=1, until=9, units=1, token="tok"))
            counts = [reader.execute("SELECT COUNT(*) FROM " + table).fetchone()[0]
                      for table in ("groups", "receipts", "outbox")]
            print(mode, receipt, "in_transaction", writer.in_transaction, "reader", counts)
            return receipt == "HELD" and not writer.in_transaction and counts == [1, 1, 1]
        finally:
            writer.close()
            reader.close()


if __name__ == "__main__":
    if sys.version_info < (3, 12):
        raise SystemExit("Requires Python 3.12+")
    raise SystemExit(not all([check({"isolation_level": None}), check({"autocommit": True})]))
