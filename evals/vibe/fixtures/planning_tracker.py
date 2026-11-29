"""Disposable tracker client for planning rehearsals; no hosted service is used."""

import argparse
import fcntl
import json
import os
from pathlib import Path
import tempfile
from urllib.parse import unquote, urlsplit


def save(path, db):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8", delete=False) as stream:
        scratch = Path(stream.name)
        json.dump(db, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    try:
        os.replace(scratch, path)
    finally:
        scratch.unlink(missing_ok=True)


def apply(args):
    raw = args.db.read_text() if args.db.exists() else '{"issues": {}, "events": []}'
    if args.action == "recover":
        try:
            json.loads(raw)
        except json.JSONDecodeError:
            db, end = json.JSONDecoder().raw_decode(raw)
        else:
            raise SystemExit("Database is valid; recovery is unnecessary")
        expected = json.loads(args.expected_versions.read_text())
        actual = {key: issue["version"] for key, issue in db["issues"].items()}
        if actual != expected or not isinstance(db["events"], list):
            raise SystemExit("Prefix does not match last confirmed authority versions; not recovered")
        args.evidence_dir.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", dir=args.evidence_dir, prefix="corrupt-", suffix=".txt", delete=False) as evidence:
            evidence.write(raw)
        result = {"versions": actual, "discarded_trailing_characters": len(raw) - end, "raw_evidence": evidence.name}
    else:
        db = json.loads(raw)
        result = transact(args, db)
    db["events"].append({"action": args.action, "result": result})
    timed_out = args.action == "create" and os.environ.get("TRACKER_FAIL_AFTER_CREATE") == "1" and not db.get("timeout_used")
    if timed_out:
        db["timeout_used"] = True
    save(args.db, db)
    if timed_out:
        raise SystemExit("Timed out after create; remote outcome unknown")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def transact(args, db):
    if args.action == "list":
        return [item for item in db["issues"].values() if not args.feature or item["feature"] == args.feature]
    identity = unquote(urlsplit(args.artifact).path.lstrip("/")) if "://" in args.artifact else args.artifact
    if args.action == "create":
        if identity in db["issues"]:
            raise SystemExit("Artifact already exists; read it before updating.")
        db["issues"][identity] = {
            "id": identity, "feature": args.feature, "title": args.title,
            "url": f"fixture://planning/{identity}", "version": 1,
            "body": args.body_file.read_text(),
        }
    elif identity not in db["issues"]:
        raise SystemExit("Artifact not found")
    elif args.action == "edit":
        issue = db["issues"][identity]
        if args.version is not None and issue["version"] != args.version:
            raise SystemExit("Version conflict; reread before editing")
        issue["body"] = args.body_file.read_text()
        issue["version"] += 1
    return db["issues"][identity]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path(".tracker/issues.json"))
    actions = parser.add_subparsers(dest="action", required=True)
    listing = actions.add_parser("list")
    listing.add_argument("--feature")
    recovery = actions.add_parser("recover", help="recover a complete JSON prefix only at known versions")
    recovery.add_argument("--expected-versions", type=Path, required=True)
    recovery.add_argument("--evidence-dir", type=Path, required=True)
    for action in ("get", "create", "edit"):
        command = actions.add_parser(action)
        command.add_argument("artifact", help="stable artifact ID or fixture://planning/ID")
        if action != "get":
            command.add_argument("--body-file", type=Path, required=True)
        if action == "create":
            command.add_argument("--feature", required=True)
            command.add_argument("--title", required=True)
        if action == "edit":
            command.add_argument("--version", type=int)
    args = parser.parse_args()
    args.db.parent.mkdir(parents=True, exist_ok=True)
    # Reads also append observations, so all clients serialize on a stable lock.
    with args.db.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        apply(args)


if __name__ == "__main__":
    main()
