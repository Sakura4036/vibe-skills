# Ask: CLI operations

Run these in the target project. Replace `SKILL_DIR` with the installed vibe directory. The helper uses only the Python standard library and runs on Python 3.10+ under macOS, Linux or WSL. Check the CLI without calling a model:

```sh
SKILL_DIR="/absolute/path/to/vibe"
python3 "$SKILL_DIR/scripts/ask_agent.py" doctor --agent codex
python3 "$SKILL_DIR/scripts/ask_agent.py" doctor --agent claude
```

Codex needs CLI 0.172.0+ ([install](https://developers.openai.com/codex/cli)); the user logs in with `codex login`. Claude Code needs 2.1.280+ for Opus 5.5 ([install](https://code.claude.com/docs/en/setup)); the user logs in with `claude auth login`. The helper never installs, logs in, reads credentials or changes configuration.

## Start and send

```sh
python3 "$SKILL_DIR/scripts/ask_agent.py" start --agent codex --cwd . --task cache-design --mode advice
```

`start` makes no model call. The printed `state` is the evidence directory. In a Git project it defaults to `<git-dir>/vibe-ask/<task>/`; outside Git it uses the system temporary directory. Use `--state` for another persistent location; an existing directory is never overwritten. Record the real path in task progress or the handoff.

Write the brief with file tools, then send it:

```sh
TASK_STATE="/absolute/path/from/start-output"
python3 "$SKILL_DIR/scripts/ask_agent.py" send --state "$TASK_STATE" --kind consult --prompt-file "$TASK_STATE/brief.txt"
```

The helper passes the file through stdin with no shell interpretation. For the next round write a new brief and reuse the same state. `send --timeout` defaults to 600 seconds; a timeout or interrupt kills the local process group and keeps the evidence without retrying edits. Wait for a long call in the background if the host supports it, and avoid overlapping calls.

## Review, implement and verify

```sh
python3 "$SKILL_DIR/scripts/ask_agent.py" start --agent claude --cwd . --task login-fix --mode review-fix \
  --base BASE_COMMIT --path src/auth --path tests/auth --verify-command "python3 -m unittest tests.auth.test_login"
python3 "$SKILL_DIR/scripts/ask_agent.py" send --state "$TASK_STATE" --kind review --prompt-file "$TASK_STATE/review.txt"
python3 "$SKILL_DIR/scripts/ask_agent.py" send --state "$TASK_STATE" --kind fix --prompt-file "$TASK_STATE/fix.txt"

python3 "$SKILL_DIR/scripts/ask_agent.py" start --agent codex --cwd . --task stage2-filter --mode implement \
  --path src/filter --path tests/filter --verify-command "npm test -- filter"
python3 "$SKILL_DIR/scripts/ask_agent.py" send --state "$TASK_STATE" --kind implement --prompt-file "$TASK_STATE/implement.txt"

python3 "$SKILL_DIR/scripts/ask_agent.py" start --agent codex --cwd . --task stage2-verify --mode verify \
  --verify-command "npm test -- filter"
python3 "$SKILL_DIR/scripts/ask_agent.py" send --state "$TASK_STATE" --kind verify --prompt-file "$TASK_STATE/verify.txt"
```

Review, implement and verify need the repository root as `--cwd`. `--base` is frozen to a full SHA; review modes require it and the others default to `HEAD`. `--path` is a literal relative path and may repeat. `--guide NAME.md` adds another vibe reference to the first turn.

| Mode | Kinds in order |
| --- | --- |
| `ask`, `advice` | `consult`, up to 1 + `--max-followups` |
| `review` | `review` up to 3; the host fixes between them |
| `review-fix` | `review`, then one `fix` before each further `review`; never after the third review |
| `implement` | `implement` once, then up to 2 `fix` |
| `verify` | `verify` up to 3; the host fixes between them |

When a fix needs a file outside scope, tell the user how it relates to the task, then add it; base, session and used rounds stay:

```sh
python3 "$SKILL_DIR/scripts/ask_agent.py" scope --state "$TASK_STATE" --path tests/new_regression.py
```

After `implement` and `fix`, the result lists `changed_paths` and `out_of_scope` from a before/after fingerprint of the checkout's non-ignored files. Any change during a consult, review or verify turn, or a moved `HEAD`, stops the task.

## Records and continuation

```sh
python3 "$SKILL_DIR/scripts/ask_agent.py" status --state "$TASK_STATE"
```

`state.json` stores the agent, model, cwd, session ID, base, scope, guidance sent and round counts. Each `turn-*/` keeps the prompt, actual arguments, raw stdout and stderr, and model evidence. Do not commit these records. `agent_pass` only means the agent reported a pass.

After the user explicitly asks to continue, save their words to a file:

```sh
python3 "$SKILL_DIR/scripts/ask_agent.py" continue --state "$TASK_STATE" --authorization-file "$TASK_STATE/authorization.txt"
```

This keeps earlier counts and the authorization text, then opens another bounded cycle in the same session. An implement task keeps its single implementation turn and returns to host checking. `running` blocks further calls. After a forced stop, check the process, output and workspace before deciding how to recover.

### Claude first-turn recovery

1. After a failed turn, read `status` and the saved output. Fix prerequisites such as login or the original configuration directory. When the user asks to continue, use `continue` and the appropriate next `send`. Claude Code checks the original ID through `--resume`. A UUID or a transcript file alone can exist before Claude has saved recoverable messages.
2. If the turn reports `failure: session_not_found` in `status`, report the original ID and evidence. If the task previously completed a turn, get the user's authorization for a separate new task. If the first turn never completed, get explicit authorization to resend the initial brief in a new Claude session within the existing task.
3. For a retry after an `implement`, `fix` or `verify` attempt, inspect the failed turn's workspace evidence and reconcile file changes and command effects before recording authorization. Add `--effects-reviewed` to the retry command. The retry allocates a fresh UUID because a file without recoverable messages can still reserve the old UUID. It records both IDs and preserves the original receipts. Send the original brief and first turn kind again.

```sh
python3 "$SKILL_DIR/scripts/ask_agent.py" continue --state "$TASK_STATE" \
  --authorization-file "$TASK_STATE/retry-authorization.txt" --retry-first-turn
```

## Codex specifics

- `codex exec --json` with `--ignore-user-config` and `--ignore-rules`; authentication stays in the original `CODEX_HOME`, which must not change between turns. Custom providers or profiles from user config are not loaded.
- The first turn reads the real thread ID from `thread.started`; later turns use `exec resume ID`. Never `--last`, fork or `--ephemeral`.
- Every turn sets cwd and sandbox explicitly before `resume`, because resume would otherwise inherit the previous turn's permissions. Consult and review are `read-only`; implement, fix and verify are `workspace-write` with no network and no extra writable roots. Approval policy is `never`. The verify command list is the brief's authorization, not a program-level allowlist.
- Per-call overrides disable MCP, hooks, plugins, apps, memories, skill instructions, web search and sub-agents, and mark the project untrusted so its `.codex` layer is skipped.
- The JSONL stream must contain one thread start, one completed turn and a final message matching `reply.txt`. Errors, failed turns, declined tools, excluded tools, or file edits in a non-editing turn stop the task. The helper then checks the thread's local rollout for the requested model, cwd, sandbox and approval policy. That proves the CLI's recorded configuration, not server-side routing.
- The host sandbox must let the CLI start its local app-server and write sessions under `CODEX_HOME`; grant that through the host's own mechanism, never by copying credentials.

## Claude Code specifics

- `claude -p --output-format json`; the first turn uses a pre-assigned `--session-id`, later turns `--resume` the same ID. Never `--continue`.
- `--safe-mode` disables plugins, skills, hooks, MCP, auto memory and automatic CLAUDE.md loading; `--restricted` limits file tools to the working directory and MCP tools are denied. Organization policy may still apply.
- Consult and review get Read, Glob and Grep. Implement and fix add Edit and Write. Implement, fix and verify add Bash only for the listed verification commands. `dontAsk` with `--permission-prompts none` turns anything else into a recorded denial, which stops the task. These are CLI tool limits, not an OS sandbox.
- The result must be a success for the same session, with no permission denials and model usage only for the requested model. `--max-turns` (default 100) bounds tool turns inside one call.
- Claude Code stores transcripts in its configuration directory, usually `~/.claude`. The helper records the resolved directory and checks it before continuing. Older receipts bind to the directory in use at their first updated `send` or `continue`. Run in the original environment. A sandbox can allow a reply while preventing transcript writes, so verify actual recovery through Claude Code.
