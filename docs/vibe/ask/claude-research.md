# Claude Code 与同类技能调查

调查日期 2026-11-30。本机实读 `claude --version` 为 2.1.333，`--help` 确认下述参数。具体模型访问和参数组合由独立的 live rehearsal 验证，不能仅凭文档认定已实测。

## 官方能力与采用方式

| 能力 | 官方资料 | 本 skill 的选择 |
| --- | --- | --- |
| 非交互执行、JSON、恢复会话 | [Programmatic usage](https://code.claude.com/docs/en/headless) | `-p --output-format json`；首次指定 UUID，后续显式 `--resume`，记录实际返回 ID。 |
| 模型固定与 fallback | [Model configuration](https://code.claude.com/docs/en/model-config) | 默认 `claude-opus-5-5`，逐回合传入，不请求 fallback；核对 `modelUsage`，累计元数据有歧义时保守停止。Opus 5.5 需 >=2.1.280。 |
| 工具、safe/restricted 模式 | [CLI reference](https://code.claude.com/docs/en/cli-reference)、[Permissions](https://code.claude.com/docs/en/permissions) | `--tools` 限制 built-in；`--allowedTools` 只批准所选工具；另关闭 MCP；只在 fix 开放编辑和指定验证命令。普通项目指令由宿主提供。 |
| 原生 review | [Review locally](https://code.claude.com/docs/en/code-review-local) | 确认 `/review` 是 `/code-review` 别名，print 模式可前台返回结果，`--fix` 请求修改、`--comment` 发布评论。本 skill 采用自带 brief/schema，不依赖这个工作流。 |
| 不完整结果 | [SDK result messages](https://code.claude.com/docs/en/agent-sdk/typescript#sdkresultmessage)、[Errors](https://code.claude.com/docs/en/errors) | 分别判断退出码、JSON、success/error、session、权限拒绝、模型证据和结构化 verdict；缺失或失败不算通过。 |

`--continue` 选择最近的会话，不适合作为并行任务的身份标识。`--no-session-persistence` 会使后续恢复失效。system prompt 可能在首次请求时快照，因此每轮变化的要求放入 user brief。

## GitHub 与目录站调查

四个候选的 installable skill 内容已固定 commit 下载到 `references/`，由 `npx skills add --copy` 的安装结果归档，未保存完整仓库或 Git 历史。版本和安装范围见 [参考索引](../../../references/README.md)。

| 候选 | 结论 |
| --- | --- |
| devdroid / ask | 直接支持 Codex → Claude；采用同任务同会话、文件 prompt 与调用记录。原 skill 范围含其他 provider、远程通信和外部发现，且默认全权限，裁掉这些部分。Apache-2.0。 |
| hunvreus / second-opinion | 采用 proposal → feedback → 宿主核实与解释采纳/拒绝的方法；原版单轮，扩展为用户确认的多轮上限。MIT。 |
| oh-my-codex / ask | 调查后未采用内容。依赖 `omx` 包，adapter 无明确 session 恢复合同，并有由任务文本触发的权限绕过分支。MIT。 |
| Trail of Bits / second-opinion | 调查后未采用文本、schema 或实现。调用方向不同，部分 provider 使用 ephemeral；采用 CC-BY-SA-4.0。此处仅作候选比较。审查范围与失败处理由本项目约定和官方 CLI 合同实现。 |

[skills.sh 的 ask-claude 条目](https://www.skills.sh/materialofair/oh-my-codex/ask-claude) 是 OMX fork，仍依赖 wrapper。[SkillHub 的 hunvreus 条目](https://www.skillhub.club/skills/hunvreus-skill-issue-second-opinion) 和 [Trail of Bits 条目](https://www.skillhub.club/skills/trailofbits-skills-second-opinion) 可用于发现项目，但以固定 GitHub 源码为准。

已存在的 Matt `ask-matt` 是技能路由器，`claude-handoff` 是后台任务移交；pstack `arena` 依赖宿主多候选与 judge。它们不实现这里的 Claude CLI 双向讨论与两种修复分工，因此未用作本 skill 的底座。来源适配记录见[第三方记录](../../third-party-skills.md)。
