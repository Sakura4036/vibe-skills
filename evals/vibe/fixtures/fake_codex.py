#!/usr/bin/env python3
"""Codex JSONL + transcript protocol fixture; never calls a real model."""

import json
import os
from pathlib import Path
import sys
import subprocess
import time
import uuid


VERIFY_PASS = {"verdict": "pass", "summary": "Checked", "revision": "HEAD", "checks": [
    {"id": "V1", "target": "unit", "command": "python3 -m unittest", "expected": "ok", "observed": "ok", "verdict": "pass", "evidence": "stdout"}]}
args = sys.argv[1:]
if "--version" in args:
    print("codex-cli 0.172.0")
    sys.exit(0)
if "--help" in args:
    print("--ignore-user-config --ignore-rules --json --output-schema --sandbox --cd SESSION_ID")
    sys.exit(0)
fixture = Path(os.environ["ASK_FIXTURE"])
prompt = sys.stdin.read()
with (fixture / "requests.jsonl").open("a") as output:
    output.write(json.dumps({"args": args, "prompt": prompt, "cwd": os.getcwd()}) + "\n")
queue = json.loads((fixture / "queue.json").read_text())
scenario = queue.pop(0) if queue else {}
(fixture / "queue.json").write_text(json.dumps(queue))
if scenario.get("_spawn_child"):
    subprocess.Popen([sys.executable, "-c", "import time; from pathlib import Path; time.sleep(2); Path('LATE_WRITE').write_text('unexpected')"])
if scenario.get("_early_thread"):
    print(json.dumps({"type": "thread.started", "thread_id": scenario["_early_thread"]}), flush=True)
time.sleep(scenario.pop("_delay", 0))
for name, content in scenario.get("_write", {}).items():
    Path(name).write_text(content)
thread = args[args.index("resume") + 1] if "resume" in args else str(uuid.uuid4())
thread = scenario.get("_thread", thread)
model = args[args.index("--model") + 1]
sandbox = args[args.index("--sandbox") + 1]
if "--output-schema" in args:
    verify = "verify" in args[args.index("--output-schema") + 1]
    default = VERIFY_PASS if verify else {"verdict": "pass", "summary": "Checked", "findings": []}
    reply = json.dumps(scenario.get("structured_output", default))
else:
    reply = scenario.get("_reply", "Fixture answer")
events = [
    {"type": "thread.started", "thread_id": thread},
    {"type": "turn.started"},
    *scenario.get("_items", []),
    {"type": "item.completed", "item": {"id": "item_1", "type": "agent_message", "text": reply}},
    {"type": "turn.completed", "usage": {"input_tokens": 1, "output_tokens": 1, "cached_input_tokens": 0}},
]
if not scenario.get("_no_reply"):
    Path(args[args.index("--output-last-message") + 1]).write_text(scenario.get("_file_reply", reply))
if not scenario.get("_no_transcript"):
    path = Path(os.environ["CODEX_HOME"]) / "sessions/2026/11/30" / f"rollout-fixture-{thread}.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    turn = str(uuid.uuid4())
    records = [
        {"type": "event_msg", "payload": {"type": "task_started", "turn_id": turn}},
        {"type": "turn_context", "payload": {
            "turn_id": turn, "model": scenario.get("_model", model), "cwd": scenario.get("_cwd", os.getcwd()),
            "sandbox_policy": {"type": scenario.get("_sandbox", sandbox)},
            "approval_policy": scenario.get("_approval", "never"),
        }},
        {"type": "response_item", "payload": {"type": "message", "role": "user", "content": [
            {"type": "input_text", "text": prompt},
        ]}},
    ]
    if not scenario.get("_no_transcript_completion"):
        records.append({"type": "event_msg", "payload": {"type": "task_complete", "turn_id": turn, "last_agent_message": reply}})
    with path.open("a") as out:
        for record in records:
            out.write(json.dumps(record) + "\n")
if "_raw" in scenario:
    print(scenario["_raw"])
else:
    for event in scenario.get("_events", events):
        print(json.dumps(event), flush=True)
sys.exit(scenario.get("_exit", 0))
