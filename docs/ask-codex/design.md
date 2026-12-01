# ask-codex 功能约定

2026-11-30，用户要求参考 ask-claude 同理制作。本技能沿用已经确认的四种模式、工作区分工、轮数与停止条件，独立安装到 `skills/ask-codex/`。

| 模式 | Codex 的职责 | 当前 agent 的职责 | 上限 |
| --- | --- | --- | --- |
| ask | 回答与按需澄清 | 整理问题、核实、转述并给出判断 | 首次回答加默认两次追问 |
| advice | 独立评估与多轮讨论 | 提出初步方案，核实反馈，报告建议和分歧 | 首次回答加默认两次追问 |
| review | 初审与复审 | 核实问题、修复和相关验证 | 初审加最多两次复审 |
| review-fix | 审查、修复、验证与复审 | 串行协调，检查最终 diff 和验证证据 | 初审加最多两次复审 |

prompt 可省略，宿主从当前聊天提取目标，说明理解后执行。当前任务范围明确时不重复确认。普通咨询和 advice 只讨论；review 类的本地修改与验证已获授权，其他交付动作沿用另外给出的授权。

默认模型选用本机现有配置中的 `gpt-6.2-sol`，默认 high effort，用户指定其他模型或 effort 时覆盖。每轮显式传入并记录，出现不可用或不匹配时报告，不自动降级。

每件任务一个 thread。首轮从 JSONL 的 thread.started 获取真实 ID；后续明确 resume，避免 --last 或 ephemeral。恢复失败和未知初始 ID 都不能被新会话替代。状态目录可从宿主 handoff 恢复；已停止的流程只有用户明确续接后才能在原 thread 开启下一段有界流程。

只有确认的必修问题全部关闭、争议解决、相关验证通过，才报告通过。Codex 的 pass 只是输入证据。第二次复审仍未解决时，保持工作区结果并报告问题、修复、证据和建议，由用户决策。

## Codex 适配

共享工作流和 Git 快照方法取自本仓库 ask-claude；运行所需代码、schema、指引和许可证独立随包，运行时不读取另一个 skill。

Codex 使用 JSONL，而非 Claude 的单个 JSON result。helper 验证 thread.started、turn.started、turn.completed、错误事件和最终 reply，再读取当前 thread 的最新 turn_context，核对模型、cwd、sandbox 和 approval_policy。该记录证明 CLI 的配置，不能独立证明服务端路由。

每次 resume 前都显式设置 cwd 与 sandbox，避免继承上一轮的写权限。咨询与审查使用 read-only，fix 使用 workspace-write，并限制命令联网、额外可写根和外部工具。验证命令是 brief 中的授权范围，不是程序级 shell allowlist。宿主负责核对范围和覆盖。

helper 使用原 CODEX_HOME 的认证与会话存储；普通用户 config、execpolicy、hooks、plugins、MCP 和派生 agent 不作为执行依赖。需要自定义 provider/profile 的环境须单独适配验证。宿主外层沙箱需要允许 CLI 内部状态落盘；这与被调用模型的只读沙箱分别生效。
