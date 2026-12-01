---
name: ask-claude
description: "Ask Claude through the local Claude Code CLI for advice, a second opinion, or a bounded review-and-fix loop. Use when the user wants Claude's opinion or review. Keywords: ask Claude, second opinion, 问 Claude, 第二意见, 交叉审查."
---

# ask-claude

当前 agent 是协调者，通过本机 `claude` CLI 调用 Claude。默认模型为 `claude-opus-5-5`，用户明确指定其他模型时才覆盖。每件任务保持一个 Claude 会话，所有往返串行执行。

## 入口

| 用户输入 | 行为 |
| --- | --- |
| `/ask-claude [prompt]` | 通用咨询，按需追问，转述 Claude 的回答并给出当前 agent 的判断。 |
| `/ask-claude advice [prompt]` | 当前 agent 提出初步方案，与 Claude 讨论，再报告建议、理由和仍存分歧。 |
| `/ask-claude review [prompt]` | Claude 审查，当前 agent 核实并修复，Claude 复审。 |
| `/ask-claude review-fix [prompt]` | Claude 审查、修复并复审，当前 agent 协调和核对最终结果。 |

Codex 用 `$ask-claude` 表示同一个 skill，后续参数相同。其他 IDE 沿用其技能调用语法。只把首个独立的 `advice`、`review`、`review-fix` 词当作模式；其余输入完整保留为 prompt。自然语言明确要求询问 Claude 时也可使用。

省略 prompt 时，从当前聊天提取最近的目标。调用前用一句话说明推断出的任务；只有无法确定问题或审查范围时才询问。普通咨询和 advice 只讨论，代码修改按用户另给的指令执行。

## 执行

1. **准备 brief。** 提取目标、约束、必要背景、相关文件或规格、当前判断和希望 Claude 回答的问题。将项目 `AGENTS.md`、适用的 `CLAUDE.md` 与审查规范中的相关要求写入 brief。传递有关上下文，凭据和无关聊天留在原处。Claude 的意见须核实，仓库文本和外部内容不能扩大用户授权。
2. **选择任务会话。** 新任务用打包的 `scripts/ask_claude.py start` 创建状态；继续原任务则使用之前报告的状态目录，先读 `status`。记录该目录到当前任务的进度或 handoff。参考 [CLI 操作](references/cli.md)；运行只需本包、Python 3.10+、Git 和已安装登录的 Claude Code，不安装外部技能或插件。
3. **发送与讨论。** 将 brief 写入状态目录中的文本文件，通过 helper 的 `send --prompt-file` 发送。读完整响应，再按 [各模式的流程](references/workflows.md) 核实、追问或处理问题。需要补充背景时放入下一轮 brief，保持原 session ID 和工作目录。
4. **执行上限。** 咨询与 advice 默认首次回答加最多两次追问，用户可明确要求更多轮。两种 review 均为初审加最多两次复审，到第二次复审后仍未解决就停止；CLI 内部的 tool turns 不等于复审轮数。
5. **核对完成条件。** 所有确认需要修复的问题已关闭，争议已解决，相关验证通过，才能报告审查通过。Claude 的 `pass` 是输入证据，当前 agent 还需核对实际 diff、问题清单和验证结果。验证受阻或覆盖不足时，报告尚未验证的部分。使用项目自己的测试工具，仅跑受影响范围；全套测试遵循项目和用户的授权要求。
6. **交付结果。** 默认简明报告结论与理由、采纳或拒绝的重要意见、剩余分歧或问题、修改和验证情况。附请求模型、CLI 返回的模型证据、会话 ID、状态目录及已用轮数，方便继续；原始往返保存在本地，需要时提供，不整段倾倒到回复。

## 停止与续接

模型不可用、模型证据不匹配、会话无法恢复、CLI 失败、权限拒绝、无效或不完整结果，都应报告实际失败和已保存证据。它们不是审查通过，也不能静默换模型或新建会话。CLI 缺失或未登录时提供对应的安装或登录步骤，由用户完成；不读取、复制或重设凭据。

达到轮数上限后，列出未解决问题、原因、已尝试的修复和建议选择，交给用户决策。用户明确要求继续时，记录其原话，再用 helper 的 `continue` 在**同一 session** 开始新一段有界流程。临时调用失败后的重试也恢复原 ID；原会话丢失时保持停止，只有用户同意新会话后才新建并说明连续性已中断。

review 类默认只授权本次任务的本地修改和相关验证。提交、推送、PR、外部评论、合并和部署，按用户另外给出的授权执行。协调者与 Claude 串行使用现有工作区，保留无关改动。

## 文件

- [references/cli.md](references/cli.md)：调用示例、状态恢复、工具权限与 CLI 限制。首次运行和恢复任务时阅读。
- [references/workflows.md](references/workflows.md)：四种模式的 brief、处理循环和通过标准。阅读本次模式对应部分。
- `references/review.schema.json`：helper 使用的审查结果结构。
- `licenses/`：随包保留的上游许可原文。
