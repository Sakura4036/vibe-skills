# Codex CLI 操作

在目标项目运行下面的命令，把 `SKILL_DIR` 换成实际安装目录。helper 使用 Python 标准库，支持 Python 3.10+ 和 macOS / Linux / WSL。需要 Codex CLI 0.172.0+，且支持 doctor 检查的参数。首次运行只检查 CLI，不调用模型：

```sh
SKILL_DIR="/absolute/path/to/ask-codex"
python3 "$SKILL_DIR/scripts/ask_codex.py" doctor
```

CLI 缺失时按 [官方安装说明](https://developers.openai.com/codex/cli) 安装。登录由用户运行 `codex login`；helper 不读取、复制或重设凭据。本包调用已登录的本机 CLI，保留原 `CODEX_HOME`，不安装插件或全局 companion skills。

## 创建与调用

```sh
python3 "$SKILL_DIR/scripts/ask_codex.py" start --cwd . --task cache-design --mode advice
```

默认明确传入 `gpt-6.2-sol` 和 high effort，用户指定其他模型或 reasoning effort 时覆盖。模型不可用就报告，不自动替换。启动不发起模型调用；第一轮从 `thread.started.thread_id` 取得真实 session ID，后续 `codex exec resume ID -` 始终恢复该 ID。

`start` 输出的 `state` 是证据目录。Git 项目默认保存在当前 checkout 的 Git 目录 `ask-codex/<task>/`，非 Git 项目使用系统临时目录。可用 `--state` 指定新的持久目录，已有目录不会覆盖。把实际位置记入任务进度或 handoff。

使用文件工具将 brief 写入该目录，再发送：

```sh
TASK_STATE="/absolute/path/from/start-output"
python3 "$SKILL_DIR/scripts/ask_codex.py" send --state "$TASK_STATE" --kind consult --prompt-file "$TASK_STATE/brief.txt"
```

helper 把文件完整内容通过 stdin 传入，不经过 shell 解释。下一轮只更换 brief，继续使用同一 state。咨询默认首次回答加最多两次追问，用户明确指定更多轮时在 start 使用 `--max-followups N`。

## 审查与修复

```sh
python3 "$SKILL_DIR/scripts/ask_codex.py" start --cwd . --task login-fix --mode review-fix --base BASE_COMMIT --path src/auth --path tests/auth --verify-command "python3 -m unittest tests.auth.test_login"
```

基线由宿主根据本次任务选择，会冻结成完整 SHA；`--path` 是字面相对路径，可重复。每次审查均重新打包工作区、index 与未跟踪文件的 patch，覆盖本任务的已提交与未提交修改。不会默默截断。

```sh
python3 "$SKILL_DIR/scripts/ask_codex.py" send --state "$TASK_STATE" --kind review --prompt-file "$TASK_STATE/review.txt"
# review 模式由宿主修复；review-fix 用下面的 fix 回合。
python3 "$SKILL_DIR/scripts/ask_codex.py" send --state "$TASK_STATE" --kind fix --prompt-file "$TASK_STATE/fix.txt"
python3 "$SKILL_DIR/scripts/ask_codex.py" send --state "$TASK_STATE" --kind review --prompt-file "$TASK_STATE/rereview.txt"
```

两种 review 始终初审加最多两次复审，仍有未决项就停止。`fix` 只允许在 review-fix 的未通过审查后、下一次复审前执行一次。修复需要新增范围外文件时，向用户简述与任务的关系，再追加范围；旧范围、基线和轮数保留：

```sh
python3 "$SKILL_DIR/scripts/ask_codex.py" scope --state "$TASK_STATE" --path tests/new_regression.py
```

每次调用的 CLI 参数都在 `resume` 前显式指定 cwd 与沙箱。咨询和审查为 read-only，只有 fix 使用 workspace-write。这一点必须保留，因为 Codex 的 resume 默认会继承原 session 的沙箱权限。`--verify-command` 写入修复 brief，供 Codex 运行相关验证；它不是程序级 shell allowlist。workspace-write 仍允许工作区内的其他写操作，宿主需核对最终 diff 和测试证据。

原生 `codex review` / `codex exec review` 可用于独立审查，但目标参数与 prompt 的组合有限；本流程用 `exec` 加自带 schema，保持四种模式共享同一显式 thread 和范围。

## 记录与续接

```sh
python3 "$SKILL_DIR/scripts/ask_codex.py" status --state "$TASK_STATE"
```

`state.json` 保存模型、cwd、原 `CODEX_HOME` 路径、session ID、基线、范围和轮数。每个 `turn-*/` 保存 prompt、实际参数、stdout JSONL、stderr、最终 `reply.txt` 和选取出的 session 元数据。不要提交这些本地记录。`codex_pass` 只表示 Codex 报告通过，宿主还要核对所有问题、diff 与相关验证。

用户明确要求继续后，把原话写入授权文件：

```sh
python3 "$SKILL_DIR/scripts/ask_codex.py" continue --state "$TASK_STATE" --authorization-file "$TASK_STATE/authorization.txt"
```

这会保留前段计数和授权原文，在同一 session 开始另一段有界流程。原会话丢失时停止，由用户决定新建；第一次失败且尚未取得 thread ID 时，也不会静默重跑并创建新会话。禁止用 `--last`、fork 或 `--ephemeral` 替代当前任务身份。

宿主需要允许 CLI 初始化本机 app-server，并保存原 `CODEX_HOME` 下的 session 与状态数据库。外层沙箱若阻止这些内部写入，应通过宿主支持的授权机制解决，不通过复制认证文件或改换账户目录绕过。内部会话写入与模型的 read-only 沙箱是两回事。`running` 状态禁止并发或重放；强制终止后先核对进程、输出和工作区，再按用户决定恢复。

`send --timeout` 默认 600 秒；超时或中断会终止本次本地进程组并保留证据，不自动重试修改。宿主可后台等待该进程并报告有意义进展，不再套第二套 background 机制。

## 配置与结果边界

helper 为可预测执行使用 `--ignore-user-config`、`--ignore-rules`，身份认证仍由原 CLI 环境处理。不会载入普通用户 config 中的自定义 provider / profile；需要此类环境时先适配并验证，不能擅自复制其中凭据。用户或组织必须生效的限制仍需遵守，忽略 execpolicy 文件不等于扩大任务授权。

临时 CLI 覆盖关闭 MCP、普通 hooks、plugins、apps、memory、技能目录说明、联网搜索和派生 agent；目标项目按 untrusted 处理以跳过项目 `.codex` 层，不保存 trust。项目代码规范和适用的 AGENTS.md 要求由宿主写入 brief。fix 限定 workspace-write，禁用模型命令联网与额外可写根；批准策略为 never，不请求权限绕过。组织管理策略仍可能导致调用拒绝，应报告而非移除限制。

JSONL 需要包含原 thread ID、一次 turn.started 和一次 turn.completed，并提供与最终 agent_message 一致的非空输出。error、turn.failed、明确拒绝的工具、无效或缺失结果都不能当作通过。审查另验证本包 schema 的 verdict 和 findings，存在未修复必修问题或争议时不接受 pass。

helper 只读取当前 thread 对应的本地 rollout，核对最近 turn_context 的模型、cwd、approval_policy 和 sandbox_policy，再保存选取的元数据。缺失或不匹配时保守停止；这验证的是 CLI 记录的配置，不是服务端实际路由的独立证明。宿主仍负责判断工具覆盖不足、必要验证是否完成，以及历史问题有没有被不合理地删除。
