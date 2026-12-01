#!/usr/bin/env python3
"""Protocol fixture. Never calls a network service or real model."""

import json
import os
from pathlib import Path
import sys
import time

args = sys.argv[1:]
if "--version" in args:
    print("2.1.333 (fixture)")
    sys.exit(0)
if "--help" in args:
    print("--safe-mode --restricted --resume --session-id --json-schema --tools --permission-prompts")
    sys.exit(0)
fixture = Path(os.environ["ASK_CLAUDE_FIXTURE"])
request = {"args": args, "prompt": sys.stdin.read(), "cwd": os.getcwd()}
with (fixture / "requests.jsonl").open("a") as output:
    output.write(json.dumps(request) + "\n")
queue = json.loads((fixture / "queue.json").read_text())
scenario = queue.pop(0) if queue else {}
(fixture / "queue.json").write_text(json.dumps(queue))
time.sleep(scenario.pop("_delay", 0))
session_flag = "--resume" if "--resume" in args else "--session-id"
session_id = args[args.index(session_flag) + 1]
model = args[args.index("--model") + 1]
payload = {
    "type": "result", "subtype": "success", "is_error": False,
    "session_id": session_id, "modelUsage": {model: {}}, "permission_denials": [],
    "result": "Fixture answer", "structured_output": {"verdict": "pass", "summary": "Checked", "findings": []},
}
raw = scenario.pop("_raw", None)
code = scenario.pop("_exit", 0)
payload.update(scenario)
print(raw if raw is not None else json.dumps(payload))
sys.exit(code)
