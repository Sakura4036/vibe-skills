# Vibe Skills

我的个人 skill 集合。核心是 `$vibe` 编码工作流：用一个入口完成项目配置、需求讨论、实现、验证和代码审查。小改动直接做；复杂需求先确认 spec，需要分阶段验收或跨会话时再拆 plan。

集合里另有独立安装的 `html-deck`；`$vibe` 运行时不调用它。向 Codex 或 Claude Code 咨询、委派审查、实现或验证由 `$vibe ask` 完成。

## 技能一览

| 技能 | 用途 | 调用 |
| --- | --- | --- |
| `vibe` | 项目配置、需求澄清、spec / plan、实现、验证、review、PR、文字整理，以及让 Codex / Claude Code 在同一工作流内咨询、审查、实现或验证。 | `$vibe` |
| `html-deck` | 制作讲解型 HTML 幻灯片，带讲者备注、讲者视图和可试讲示例。 | `$html-deck` |

下文以 `$vibe` 为主线；其余技能各有独立章节。

## 安装

任选一种方式安装。

### 插件

Codex：

```sh
codex plugin marketplace add Sakura4036/vibe-skills
codex plugin add vibe-skills@vibe-skills
```

Claude Code，在会话中运行：

```text
/plugin marketplace add Sakura4036/vibe-skills
/plugin install vibe-skills@vibe-skills
```

插件方式安装仓库内的全部技能。

### npx skills

```sh
npx skills add Sakura4036/vibe-skills --global --agent codex --skill vibe
```

`--skill` 换成 `html-deck` 可单独安装。安装到 `~/.agents/skills/`；其他客户端替换 `--agent`，Windows PowerShell 无法运行 `npx` 时使用 `npx.cmd`。从本地克隆安装时，可直接指向技能目录，例如 `npx skills add ./skills/html-deck --agent codex`。

## vibe

### 开始使用

在目标项目中打开 agent 会话，先配置项目，再交任务：

```text
$vibe setup
$vibe 修复重试后旧响应覆盖已完成状态的问题，先别提交。
```

下文用 Codex 的 `$vibe` 举例。Claude Code 插件使用 `/vibe-skills:vibe`；通过 `npx skills` 安装到 Claude Code 时使用 `/vibe`。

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
| `$vibe sharpen` | 诊断已有代码：从提交历史和调用点找出浅模块和泄漏的 seam，出一份带证据和 oracle 的深化候选报告，选中的候选交给 `architect`。想得更深，不扩大范围。 |
| `$vibe architect` | 写代码前设计深模块：追踪涉及的模块、调用方和状态 owner，草拟至少两种 interface 形状并比较，把选定的 interface、seam、adapter 和测试方案写成 spec。实现中需要改已确认的 interface 时回到这里。 |
| `$vibe diagnose` | 先建立可复现的失败信号，再定位并修复难缠的 bug、偶发失败或性能回退。 |
| `$vibe create-verification` | 建立项目的 `verify-*` 技能，记录启动、操作、预期结果和证据。 |
| `$vibe maintain-verification` | 对照当前代码实跑验证流程，更新受影响的步骤和辅助脚本。 |
| `$vibe verify` | 用项目的 `verify-*` 技能或测试命令验证改动，逐项记录 PASS / FAIL / BLOCKED。 |
| `$vibe review` | 对照规格和项目规范审查改动，报告问题与验证情况。 |
| `$vibe pr` | 根据实际 diff 和验证结果准备 PR 标题与正文，按授权发布。 |
| `$vibe ask` | 让 Codex 或 Claude Code 在 vibe 工作流内咨询、审查、实现或验证；其他命令可加 `with codex` / `with claude`。[说明](#问-codex--claude-code) |
| `$vibe handoff` | 写交接文档，返回路径，供新会话续接。 |
| `$vibe retro` | 复盘会话，改进项目的 agent 指引、检查和工具。 |
| `$vibe unslop` | 精简文字，保留原意、术语和引用。 |
| `$vibe auto` | 根据任务选择流程。省略命令时默认使用。 |

### 执行或续接 plan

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

### 问 Codex / Claude Code

`ask` 通过本机已登录的 CLI 调用另一个 agent，并按 vibe 的 spec、plan、验证和双轴 review 规则给它写 brief；验收、进度和交付授权仍归当前 agent。需要 Python 3.10+、Git，以及 Codex CLI 0.172.0+（默认 `gpt-6.2-sol`）或 Claude Code 2.1.280+（默认 Opus 5.5）。

```text
$vibe ask codex 当前方案有哪些遗漏？
$vibe ask claude advice
$vibe ask codex review
$vibe ask claude review-fix 重点检查登录失败的回退路径
$vibe ask codex implement plan 第 2 阶段的过滤器 task
$vibe ask claude verify
$vibe implement stage 2 with codex
```

| 模式 | 对方 | 当前 agent | 上限 |
| --- | --- | --- | --- |
| `ask` / `advice` | 回答、独立评估 | 核实、给出判断和分歧 | 首答加两次追问 |
| `review` | 双轴审查 | 修复 | 初审加两次复审 |
| `review-fix` | 审查并修复 | 核对 diff 与验证 | 初审加两次复审 |
| `implement` | 在写范围内实现 | 验证、双轴审查、确认问题后回传修复 | 实现加两次修复 |
| `verify` | 运行约定的验证命令，逐项报告 PASS / FAIL / BLOCKED | 选定命令与层级、核对证据、修复失败 | 首次加两次重跑 |

省略 mode 时按 prompt 推断；会改文件或执行命令的模式只在你明确要求对方做时使用。省略 agent 时选与当前宿主不同的 CLI。`$vibe` 的其他路由不会主动委派。[完整约定](skills/vibe/references/ask.md) · [设计记录](docs/vibe/ask/design.md)

## html-deck

要为第一次接触主题的听众做分享或科普，可以单独使用 `$html-deck`。它生成可用方向键放映的 HTML 幻灯片，带讲者备注、讲者视图和一套可以试讲的 12 页示例。

```sh
npx skills add Sakura4036/vibe-skills --agent codex --skill html-deck
```

从本地克隆安装时运行 `npx skills add ./skills/html-deck --agent codex`。[制作流程与示例入口](skills/html-deck/SKILL.md)

## Reference

设计参考 Matt Pocock 的工程 skills、Lauren Tan 的 pstack 和 Karpathy Guidelines。[第三方 Skills 来源与版本](docs/third-party-skills.md)按各 skill 记录来源仓库、完整 commit 和参考内容。

独有能力直接复用来源技能；相同或相近能力以 Matt 为基础，按需补充 pstack 的方法。涉及本地 plan、共享工作区、阶段验收和交付授权时，以本项目已确认的 vibe 工作流为准。[来源与采用记录](docs/third-party-skills.md#vibe)说明来源选择和必要适配，仓库以 [MIT](LICENSE) 授权。

`skills/` 下每个技能目录都是完整安装单元，运行时无需安装这些参考仓库。目标项目提供自己的代码、测试工具、凭据和环境。
