#!/usr/bin/env python3
"""Protocol fixture. Never calls a network service or real model."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
import time

args = sys.argv[1:]
if "--version" in args:
    print("2.1.333 (fixture)")
    sys.exit(0)
if "--help" in args:
    print("--safe-mode --restricted --resume --session-id --json-schema --tools --permission-prompts")
    sys.exit(0)
fixture = Path(os.environ["ASK_FIXTURE"])
request = {"args": args, "prompt": sys.stdin.read(), "cwd": os.getcwd()}
with (fixture / "requests.jsonl").open("a") as output:
    output.write(json.dumps(request) + "\n")
session_flag = "--resume" if "--resume" in args else "--session-id"
session_id = args[args.index(session_flag) + 1]
sessions = fixture / "sessions"
sessions.mkdir(exist_ok=True)
session = sessions / session_id
if session_flag == "--resume":
    if not session.is_file() or session.read_text() != "conversation":
        print(f"No conversation found with session ID: {session_id}", file=sys.stderr)
        sys.exit(1)
elif session.exists():
    print(f"Error: Session ID {session_id} is already in use.", file=sys.stderr)
    sys.exit(1)
queue = json.loads((fixture / "queue.json").read_text())
scenario = queue.pop(0) if queue else {}
(fixture / "queue.json").write_text(json.dumps(queue))
session_content = scenario.pop("_session", "conversation")
if session_flag == "--session-id" and session_content != "missing":
    session.write_text(session_content)
for name, content in scenario.pop("_write", {}).items():
    Path(name).write_text(content)
time.sleep(scenario.pop("_delay", 0))
model = args[args.index("--model") + 1]
payload = {
    "type": "result", "subtype": "success", "is_error": False,
    "session_id": session_id, "modelUsage": {model: {}}, "permission_denials": [],
    "result": "Fixture answer", "structured_output": {"verdict": "pass", "summary": "Checked", "findings": []},
}
if "--json-schema" in args and '"checks"' in args[args.index("--json-schema") + 1]:
    payload["structured_output"] = {"verdict": "pass", "summary": "Checked", "revision": "HEAD", "checks": [
        {"id": "V1", "target": "unit", "command": "python3 -m unittest", "expected": "ok", "observed": "ok", "verdict": "pass", "evidence": "stdout"}]}
raw = scenario.pop("_raw", None)
code = scenario.pop("_exit", 0)
history = scenario.pop("_history", session_content)
payload.update(scenario)
if history != "missing":
    cwd_bytes = os.getcwd().encode("utf-16-le")
    code_units = (int.from_bytes(cwd_bytes[i:i + 2], "little") for i in range(0, len(cwd_bytes), 2))
    project_name = os.environ.get("CLAUDE_CODE_PROJECT_DIR_NAME") or re.sub(r"[^a-zA-Z0-9]", "-", "".join(map(chr, code_units)))
    if len(project_name) > 200:
        project_name = project_name[:200] + "-fixture-hash"
    project = Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects" / project_name
    project.mkdir(parents=True, exist_ok=True)
    records = [{"type": "api-request-route", "sessionId": session_id}]
    if history in ("conversation", "rewrite"):
        records.extend([
            {"type": "user", "sessionId": session_id, "timestamp": datetime.now(timezone.utc).isoformat(),
             "message": {"content": request["prompt"]}},
            {"type": "assistant", "sessionId": session_id, "message": {"content": [{"type": "text", "text": payload["result"]}]}},
        ])
    with (project / f"{session_id}.jsonl").open("w" if history == "rewrite" else "a") as transcript:
        for record in records:
            transcript.write(json.dumps(record) + "\n")
print(raw if raw is not None else json.dumps(payload))
sys.exit(code)
