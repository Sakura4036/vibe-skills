# vibe ask 功能约定

2026-12-09 从 vibe 安装包移除 `ask` 命令及其 `with codex`、`with claude` 入口。下文记录移除前的设计。

## 2026-12-03：并入 vibe

用户确认废弃独立的 `ask-claude` 与 `ask-codex`，以 `$vibe ask` 为唯一入口，并新增 `implement` 与 `verify` 两种模式（不设 `test` 命令）。目的是让被调用的 Codex / Claude Code 在 vibe 工作流内工作：宿主按已确认的 spec、plan、阶段和仓库规范写 brief，helper 在各类回合首次附带对应的 vibe reference，宿主保留验收、进度和交付授权。

| 决定 | 内容 |
| --- | --- |
| 入口 | `$vibe ask [codex\|claude] [mode] [prompt]`；其他命令可加 `with codex\|claude` 映射到对应模式。省略 agent 时选与宿主不同的 CLI。 |
| 自动模式 | 省略 mode 时按 prompt 推断。会改文件或执行命令的模式（review-fix、implement、verify）必须是用户明确要求对方做的事，否则选最接近的只读模式。vibe 的 auto 路由从不主动委派。 |
| implement | 对方在 `--path` 写范围内实现一次，宿主核对 diff、`changed_paths` / `out_of_scope`、跑验证并双轴审查，确认的问题最多两次 fix。 |
| verify | 对方只运行 `--verify-command` 列出的命令，按 PASS / FAIL / BLOCKED 逐项结构化返回；回合内工作区有改动即停止。浏览器、网络服务等沙箱外检查留给宿主或报 BLOCKED。 |
| plan | 委派的 task 代替实现子 agent，一个 task 一个 ask 任务，因共享工作区而串行；进度与阶段验收仍归 lead。 |
| helper | 两份 helper 合并为 `skills/vibe/scripts/ask_agent.py`，`--agent codex\|claude` 选择后端；状态目录改为 `<git-dir>/vibe-ask/<task>/`，状态版本 2，通过状态统一为 `agent_pass`。 |

评估过的代价：vibe 包变大并跟随两个 CLI 的版本变化；不装 vibe 无法单独使用 ask。用户选择废弃独立技能以避免两套规则与 helper 副本漂移。

## 沿用的 2026-11-30 约定

- 每件任务一个会话，cwd 不变，串行调用；新任务新会话。Codex 从 `thread.started` 取 thread ID 后显式 resume；Claude Code 预分配 `--session-id` 后 `--resume`。不用 `--last`、`--continue`、fork 或 ephemeral。
- 咨询与 advice 首次回答加默认两次追问；review / review-fix 初审加最多两次复审。到上限停止，由用户决定；用户明确续接后在原会话开启下一段有界流程并记录原话。
- 默认模型 Codex `gpt-6.2-sol`、Claude Code `claude-opus-5-5`，high effort；用户指定时覆盖。模型不可用或证据不匹配时报告，不自动降级。
- 对方的 pass 只是输入证据。确认需要修复的问题关闭、争议解决、相关验证通过，宿主核对后才报告通过。
- Codex 每轮显式设置 sandbox：咨询与审查 read-only，写入与执行命令的回合 workspace-write 且禁网；核对本地 rollout 的模型、cwd、sandbox 和 approval policy。Claude Code 以 `--safe-mode --restricted` 运行，按回合限定 Read/Glob/Grep、Edit/Write 和仅限验证命令的 Bash，核对 session ID、权限拒绝和模型使用记录。
- helper 负责 CLI 参数、文件输入、串行锁、会话绑定、范围快照、回合类型、轮数和结果校验；它不是操作系统沙箱，也不判断授权原话真伪或历史问题是否被合理关闭，这些由宿主核对。

接口调查：[Claude Code](claude-research.md) · [Codex](codex-research.md)

## Claude Code 首轮恢复

- 首轮仍由 Vibe 预分配 UUID。Claude Code 的 `--resume` 判定原对话能否继续。回合是否通过 Vibe 验收和会话能否恢复各有证据，不能从已尝试、已有 ID 或已有 `.jsonl` 推断。
- 普通 `continue` 只续接原 ID。Claude Code 明确报告找不到会话且任务没有完成过回合时，用户可以另行授权 `--retry-first-turn`。它用新 UUID 重发首轮，在原任务内保留新旧 ID、授权、范围和失败回执。验证过仅含元数据的旧文件可以占用 UUID，同时无法恢复。
- 失败的实现、修复和验证回合保留工作区检查结果。重发这类首轮前，宿主先核对文件变更和命令影响。旧版状态从已保存的回合记录判断是否完成过工作，续接使用原配置目录。
