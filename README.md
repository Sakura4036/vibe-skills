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
| `$vibe setup` | 从项目代码、配置和 CI 提取命令与约定，补齐项目指引及默认保存方式。 |
| `$vibe repeat` | 复述目标、约束和成功示例，等你确认。 |
| `$vibe grill` | 结合代码逐项讨论需求中的未决问题。 |
| `$vibe to-spec` | 将谈定的需求保存为本地文件或 tracker 规格，支持本次覆盖。 |
| `$vibe to-plan` | 从已确认的 spec 拆出分阶段任务，支持独立选择保存位置并初始化进度。 |
| `$vibe implement` | 实现单个 task、一份 spec，或执行、续接整份 plan。 |
| `$vibe tdd` | 按测试先失败、再通过的顺序实现行为。 |
| `$vibe create-verification` | 建立项目的 `verify-*` 技能，记录启动、操作、预期结果和证据。 |
| `$vibe maintain-verification` | 对照当前代码实跑验证流程，更新受影响的步骤和辅助脚本。 |
| `$vibe review` | 对照规格和项目规范审查改动，报告问题与验证情况。 |
| `$vibe pr` | 根据实际 diff 和验证结果准备 PR 标题与正文，按授权发布。 |
| `$vibe unslop` | 精简文字，保留原意、术语和引用。 |
| `$vibe auto` | 根据任务选择流程。省略命令时默认使用。 |

## 执行或续接 plan

`setup` 沿用项目已记录的保存约定；未配置时询问本地文件或 tracker，并将选择写入项目指引。每次 `to-spec`、`to-plan` 都能覆盖：本次指定位置优先，其次沿用已有文档或当前功能的选择，再用项目默认。单次覆盖不改项目默认，也不迁移已有文档。

```text
$vibe to-spec 将这次规格保存到项目 issue tracker
$vibe to-plan 规格引用上面的 issue，这次计划保存在本地
```

新建本地功能默认聚合在 `docs/vibe/features/<feature-id>/`，spec、计划总索引、阶段索引和 task 放在一起；已有项目目录继续沿用。Tracker 模式使用规格 issue、计划总览及独立任务 issue。每份内容和状态只有一个权威位置，其他位置保存链接。[选择规则与示例](skills/vibe/references/planning-storage.md)

把路径换成自己的计划索引：

```text
$vibe implement 按整个 plan 执行 docs/vibe/features/2026-11-28-filter/00-index.md
```

主 agent 按阶段派工、验收，全部阶段通过后安排独立 review。默认使用当前工作区；无依赖且改动文件不重叠的 task 可并行。阶段验收失败、受阻或需要改 spec 时，会报告给你。

主 agent 持续更新任务、阶段验收和 review 进度。任务 done 不代表阶段 accepted；阶段通过后仍需独立 review。本地总索引记录阶段和 review，阶段索引记录任务及验收项；tracker 总览记录阶段和 review，各 task issue 记录自己的进度。实现子 agent 返回结果，由主 agent 更新公共记录。[进度规则](skills/vibe/references/progress.md)

换会话后继续用 `implement`，提供索引路径或 tracker URL。先读当前进度，再核对工作区和证据；handoff 保留未提交改动、授权和待观察项。只有旧计划缺少当前进度时，才通过详细提交和 handoff 重建有证据支持的状态。

要交付 PR，明确写出终点和目标分支：

```text
$vibe implement 按 plan 执行到 PR：docs/vibe/features/2026-11-28-filter/00-index.md，目标分支 main。
```

这条指令授权本次计划的提交、推送和创建或更新 PR。agent 在授权内修复明确缺陷并重验，完成独立复验后，核对远端 PR、当前 head 和适用 CI，再交给你审查。需求变更、合并和部署由你决定。

## 讲解型幻灯片

要为第一次接触主题的听众做培训或科普，可以单独使用 `$explainer-deck`。它生成可用方向键放映的 HTML 幻灯片，带讲者备注、讲者视图和一套可以试讲的 12 页示例。从本仓库安装时运行 `npx skills add ./skills/explainer-deck --agent codex`。[制作流程与示例入口](skills/explainer-deck/SKILL.md)

## Reference

设计参考 Matt Pocock 的工程 skills、Lauren Tan 的 pstack 和 Karpathy Guidelines。[第三方 Skills 来源与版本](docs/third-party-skills.md)记录各仓库、完整 commit、参考内容，以及课程介绍的其他技能。

独有能力直接复用来源技能；相同或相近能力以 Matt 为基础，按需补充 pstack 的方法。涉及本地 plan、共享工作区、阶段验收和交付授权时，以本项目已确认的 vibe 工作流为准。[逐项采用记录](docs/vibe/skill-adoption.md)说明来源选择和必要适配，所需署名和许可证随安装包分发。

`skills/vibe/` 是完整安装单元，运行时无需安装这些参考仓库。目标项目提供自己的代码、测试工具、凭据和环境。
