# Vibe Skills

用一个 `$vibe` 入口完成项目配置、需求讨论、实现、验证和代码审查。小改动直接做；复杂需求先确认 spec，需要分阶段验收或跨会话时再拆 plan。

## 安装

任选一种方式安装。

### npx skills

```sh
npx skills add Sakura4036/vibe-skills --global --agent codex --skill vibe
```

安装到 `~/.agents/skills/`。其他客户端替换 `--agent`；Windows PowerShell 无法运行 `npx` 时使用 `npx.cmd`。

### Codex 插件

```sh
codex plugin marketplace add Sakura4036/vibe-skills
codex plugin add vibe-skills@vibe-skills
```

### Claude Code 插件

在 Claude Code 会话中运行：

```text
/plugin marketplace add Sakura4036/vibe-skills
/plugin install vibe-skills@vibe-skills
```

下文用 Codex 的 `$vibe` 举例。Claude Code 插件使用 `/vibe-skills:vibe`；通过 `npx skills` 安装到 Claude Code 时使用 `/vibe`。

## 开始使用

在目标项目中打开 agent 会话，先配置项目，再交任务：

```text
$vibe setup
$vibe 修复重试后旧响应覆盖已完成状态的问题，先别提交。
```

之后直接描述任务，或指定下表中的命令。

| 命令 | 用途 |
| --- | --- |
| `$vibe setup` | 从项目代码、配置和 CI 提取命令与约定，补齐项目指引。 |
| `$vibe repeat` | 复述目标、约束和成功示例，等你确认。 |
| `$vibe grill` | 结合代码逐项讨论需求中的未决问题。 |
| `$vibe to-spec` | 将谈定的需求写入 `docs/vibe/specs/`，形成可确认的规格。 |
| `$vibe to-plan` | 从已确认的 spec 拆出分阶段任务，写入 `docs/vibe/plans/`。 |
| `$vibe implement` | 实现单个 task、一份 spec，或执行、续接整份 plan。 |
| `$vibe tdd` | 按测试先失败、再通过的顺序实现行为。 |
| `$vibe create-verification` | 建立项目的 `verify-*` 技能，记录启动、操作、预期结果和证据。 |
| `$vibe maintain-verification` | 对照当前代码实跑验证流程，更新受影响的步骤和辅助脚本。 |
| `$vibe review` | 对照规格和项目规范审查改动，报告问题与验证情况。 |
| `$vibe pr` | 根据实际 diff 和验证结果准备 PR 标题与正文，按授权发布。 |
| `$vibe unslop` | 精简文字，保留原意、术语和引用。 |
| `$vibe auto` | 根据任务选择流程。省略命令时默认使用。 |

## 执行或续接 plan

把路径换成自己的计划索引：

```text
$vibe implement 按整个 plan 执行 docs/vibe/plans/2026-11-28-filter/00-index.md
```

主 agent 按阶段派工、验收，全部阶段通过后安排独立 review。默认使用当前工作区；无依赖且改动文件不重叠的 task 可并行。阶段验收失败、受阻或需要改 spec 时，会报告给你。

换会话后继续用 `implement`，提供计划索引。阶段中途还需提供 handoff，保留待完成的任务和验收项；完整阶段已有详细提交记录时，可根据 plan 和 commits 续接。

要交付 PR，明确写出终点和目标分支：

```text
$vibe implement 按 plan 执行到 PR：docs/vibe/plans/2026-11-28-filter/00-index.md，目标分支 main。
```

这条指令授权本次计划的提交、推送和创建或更新 PR。agent 在授权内修复明确缺陷并重验，完成独立复验后，核对远端 PR、当前 head 和适用 CI，再交给你审查。需求变更、合并和部署由你决定。

## Reference

设计参考 Matt Pocock 的工程 skills、Lauren Tan 的 pstack 和 Karpathy Guidelines。[第三方 Skills 来源与版本](docs/third-party-skills.md)记录各仓库、完整 commit、参考内容，以及课程介绍的其他技能。

`skills/vibe/` 是完整安装单元，运行时无需安装这些参考仓库。目标项目提供自己的代码、测试工具、凭据和环境。
