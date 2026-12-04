# Codex CLI 与来源调查

2026-11-30 实读本机 Codex CLI 0.172.0 的 `--help`、`exec --help` 和 `exec resume --help`。本机配置模型是 `gpt-6.2-sol`，本技能将其作为明确默认值。实际调用以隔离演练为准。

## 已核实的接口

- `codex exec --json -` 从 stdin 接收 prompt，以 JSONL 输出事件；`--output-last-message` 单独保存最终回答。
- `exec resume ID -` 保持同一 thread。cwd 和 sandbox 需放在 resume 前显式指定；不使用 --last、fork 或 --ephemeral。
- `--output-schema` 支持结构化审查结论；本机 resume 也支持它。
- `--ignore-user-config` 保留原 CODEX_HOME 的认证，但跳过普通用户 config；`--ignore-rules` 跳过普通 execpolicy 文件。每轮配置独立限制沙箱与外部功能。

接口依据是 [非交互模式](https://developers.openai.com/codex/noninteractive)、[CLI 参数](https://developers.openai.com/codex/cli/reference) 与实际本机 help。输出状态的含义另对照了 OpenAI 官方源码 [exec_events.rs](https://github.com/openai/codex/blob/main/codex-rs/exec/src/exec_events.rs) 和参数定义 [cli.rs](https://github.com/openai/codex/blob/main/codex-rs/exec/src/cli.rs)。配置键对照 [官方配置参考](https://developers.openai.com/codex/config-reference) 和本机实测。

本次只读核对官方工具接口，没有复制其源码或引入新的第三方技能仓库。

## 复用的 skill 方法

直接底座是本仓库 ask-claude 的用户确认约定与原有 helper，逐项适配成 Codex exec/JSONL/thread/sandbox。每个安装包独立包含所需资源，二者之间没有运行时依赖。

保留已有的两个方法来源：

| 已归档来源 | 用于 ask-codex 的内容 |
| --- | --- |
| devdroid / ask，`26a97560d68e98df5650bd28ac343c9c9ea4bb63` | 同任务同 thread、文件 brief、串行调用和结果记录。使用原生 exec，未引入其 Codex daemon、跨会话消息或全权限默认。 |
| hunvreus / second-opinion，`5d02207741cc3bb801298815ad6747f990b032fa` | proposal → feedback → 宿主核实后采纳或拒绝并解释理由，扩展成用户确认的有界多轮。 |

上述 installable payload 已在 `references/devdroid/ask/` 与 `references/skill-issue/second-opinion/`，版本没有变更。Apache-2.0 / MIT 来源记录见[第三方记录](../../third-party-skills.md)。

此前已归档的 OMX 与 Trail of Bits 继续仅作候选比较，没有采用其文本、schema 或实现。尤其未沿用 ephemeral 会话或自动模型替换规则。具体来源、补充与适配登记在 [第三方记录](../../third-party-skills.md)。
