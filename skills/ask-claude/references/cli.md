# Claude Code CLI 操作

以下命令在目标项目运行。`SKILL_DIR` 替换成实际安装目录，不依赖本仓库路径。helper 使用 Python 标准库，支持 macOS / Linux / WSL 的文件锁。先检查本机 CLI，不触发模型调用：

```sh
SKILL_DIR="/absolute/path/to/ask-claude"
python3 "$SKILL_DIR/scripts/ask_claude.py" doctor
```

需要支持 helper 所用参数的 Claude Code；Opus 5.5 至少需要 2.1.280。CLI 缺失时，按 [官方安装说明](https://code.claude.com/docs/en/setup) 安装；登录由用户在终端运行 `claude auth login`。helper 不负责安装、登录或修改配置。

## 创建和调用

通用咨询：

```sh
python3 "$SKILL_DIR/scripts/ask_claude.py" start --cwd . --task cache-design --mode advice
```

输出 `state` 是证据目录。Git 项目默认放在本 checkout 的 Git 目录下 `ask-claude/<task>/`；非 Git 目录默认使用系统临时目录。也可用 `--state /private/path/to/task` 指定持久位置。旧任务目录不会被覆盖。

把实际路径保存到 `TASK_STATE`。使用文件工具写入 `$TASK_STATE/brief.txt`，再调用：

```sh
TASK_STATE="/absolute/path/from/start-output"
python3 "$SKILL_DIR/scripts/ask_claude.py" send --state "$TASK_STATE" --kind consult --prompt-file "$TASK_STATE/brief.txt"
```

下一轮写新的 brief，仍对同一目录发送。不要在 shell 参数里拼接用户文本，helper 将完整文件内容通过 stdin 传给 CLI，不经过 shell 解释。单次调用可能较慢，可使用宿主的后台进程/轮询能力，保持向用户报告有意义进展；避免重叠调用。

两种审查模式创建时都明确基线、范围和项目相关验证命令：

```sh
python3 "$SKILL_DIR/scripts/ask_claude.py" start --cwd . --task login-fix --mode review-fix --base BASE_COMMIT --path src/auth --path tests/auth --verify-command "python3 -m unittest tests.auth.test_login"
```

`BASE_COMMIT` 是当前 agent 根据本次任务确定的修复前 commit，或目标分支的合适 merge-base；会冻结到完整 SHA。`--path` 是相对仓库根目录的字面路径，可以重复。

修复需要新增范围外文件时，先向用户简述其与当前任务的关系，再追加到同一任务；不会移除旧范围、改变基线或重置轮数：

```sh
python3 "$SKILL_DIR/scripts/ask_claude.py" scope --state "$TASK_STATE" --path tests/new_regression.py
```

```sh
python3 "$SKILL_DIR/scripts/ask_claude.py" send --state "$TASK_STATE" --kind review --prompt-file "$TASK_STATE/review.txt"
# review 模式由当前 agent 在工作区修复；review-fix 用以下 fix 回合。
python3 "$SKILL_DIR/scripts/ask_claude.py" send --state "$TASK_STATE" --kind fix --prompt-file "$TASK_STATE/fix.txt"
python3 "$SKILL_DIR/scripts/ask_claude.py" send --state "$TASK_STATE" --kind review --prompt-file "$TASK_STATE/rereview.txt"
```

helper 强制 mode、回合类型、复审和追问上限；`fix` 只允许出现在 review-fix 的未通过审查之后，每次复审前至多一次。`claude_pass` 仅表示 Claude 报告通过，当前 agent 继续核对实际结果。

`--max-followups N` 只在用户明确要求更多咨询轮数时调整；review 始终初审加最多两次复审。`--max-turns` 是每次 CLI 调用内部的 agentic turns 上限，默认 100，与这些业务轮数无关。`send --timeout` 默认 600 秒，超时会停止并保留证据。

## 记录和续接

```sh
python3 "$SKILL_DIR/scripts/ask_claude.py" status --state "$TASK_STATE"
```

`state.json` 保存 cwd、模型、session ID、冻结基线、范围和轮数；`turn-*/` 保存实际 prompt、参数、CLI stdout 和 stderr。不要提交这些记录。任务状态目录应记录到当前进度或 handoff，换宿主聊天后也能恢复。临时目录可能被系统清理，长任务优先使用 Git 内目录或指定持久目录。

用户明确指示继续后，将其原话写入 `$TASK_STATE/authorization.txt`：

```sh
python3 "$SKILL_DIR/scripts/ask_claude.py" continue --state "$TASK_STATE" --authorization-file "$TASK_STATE/authorization.txt"
```

这会记录授权和上一段计数，重开一段相同上限的流程，**保持原 session ID**，不创建 Claude 会话。调用失败后的重试同样使用该 ID。原 session 不存在时会继续失败并报告；用户决定新建后使用新的 task，brief 带上恢复摘要并说明上下文已中断。

`running` 状态不允许继续。若宿主或 CLI 被强制终止，先核对进程、stdout 和工作区，向用户报告不确定的执行结果，再根据用户决定恢复记录；不要自动重放可能已经执行的修改。

宿主的沙箱需要允许 Claude Code 保存自己的会话记录。实测某些沙箱会让首轮返回成功，却阻止默认 `~/.claude` 下的 transcript 落盘，下一轮报 `No conversation found`。首轮成功不能证明可恢复；遇到此情况报告环境限制，使用宿主支持的授权方式允许会话持久化。原记录确实未保存时，由用户决定新建，不把它伪装成原会话。不要通过复制凭据或改变认证目录规避限制。

## 权限与结果

- 每次请求都显式选择模型。首次使用预分配 UUID 的 `--session-id`，后续使用 `--resume`，不用会选“最近一次”的 `--continue`。同一任务的本地锁拒绝并发写；用户直接操作同一个 Claude 会话时，也应先暂停本流程。
- helper 用 `--safe-mode` 关闭普通插件、skills、hooks、MCP、自动记忆和 CLAUDE.md 自动加载，项目要求由当前 agent 写入 brief。加 `--restricted` 限定文件工具的工作目录，禁用自动 MCP 加载并显式拒绝 MCP 工具。组织管理策略仍可能生效。
- 咨询和审查只提供 Read/Glob/Grep。修复提供 Edit/Write，仅在记录了验证命令时增加 Bash 并为这些命令设置批准规则。`dontAsk` 和 `--permission-prompts none` 使需要额外确认的动作被拒绝并记录。`--allowedTools` 只决定自动批准，真正的 built-in 工具清单由 `--tools` 限定。
- 这些是 CLI 工具与权限限制，不是操作系统沙箱。项目范围、保留无关改动和授权仍由 brief 与宿主核对共同落实。测试命令本身可能写文件；只传入项目已有、此次授权范围内的验证命令。
- helper 不请求权限绕过或模型 fallback。退出码、JSON result、session ID、工具拒绝、模型使用元数据和结构化审查结论分别验证，失败时保留证据并停止。模型元数据可能累计历史使用；helper 对不匹配采取保守停止，不能据此断言当前回合一定发生了 fallback。

原生 `/code-review` 能在 print 模式执行，也提供 `--fix`，但其默认目标、插件/指令加载及输出结构与本流程不同。本 skill 使用显式 brief 和 schema，统一控制会话、范围和轮数，无需依赖原生命令。
