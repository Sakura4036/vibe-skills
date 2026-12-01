# Vibe Skills

我的个人 skill 集合。核心是 `$vibe` 编码工作流：用一个入口完成项目配置、需求讨论、实现、验证和代码审查。小改动直接做；复杂需求先确认 spec，需要分阶段验收或跨会话时再拆 plan。

集合里另有 `ask-claude`、`ask-codex` 和 `html-deck`，各自独立安装、互不依赖；`$vibe` 运行时不调用它们。

## 技能一览

| 技能 | 用途 | 调用 |
| --- | --- | --- |
| `vibe` | 项目配置、需求澄清、spec / plan、实现、验证、review、PR 和文字整理。 | `$vibe` |
| `ask-claude` | 通过本机 Claude Code CLI 咨询、讨论决策，或执行代码审查与有界修复。 | `$ask-claude` |
| `ask-codex` | 通过本机 Codex CLI 咨询、讨论决策，或执行代码审查与有界修复。 | `$ask-codex` |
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

`--skill` 换成 `ask-claude`、`ask-codex` 或 `html-deck` 可单独安装对应技能。安装到 `~/.agents/skills/`；其他客户端替换 `--agent`，Windows PowerShell 无法运行 `npx` 时使用 `npx.cmd`。从本地克隆安装时，可直接指向技能目录，例如 `npx skills add ./skills/html-deck --agent codex`。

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
| `$vibe review` | 对照规格和项目规范审查改动，报告问题与验证情况。 |
| `$vibe pr` | 根据实际 diff 和验证结果准备 PR 标题与正文，按授权发布。 |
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

## ask-claude

独立的 `ask-claude` 通过本机 Claude Code CLI 调用 Opus 5.5，保持同一任务的会话。需要 Python 3.10+、Git 和已经登录的 Claude Code，支持 macOS / Linux / WSL。

```sh
npx skills add Sakura4036/vibe-skills --agent codex --skill ask-claude
```

在 Codex 中使用 `$ask-claude`；支持斜杠技能的客户端使用 `/ask-claude`：

```text
$ask-claude 当前方案有哪些遗漏？
$ask-claude advice
$ask-claude review
$ask-claude review-fix 重点检查登录失败的回退路径
```

`advice` 由双方讨论后报告建议与分歧；`review` 由 Claude 审查、当前 agent 修复；`review-fix` 的审查和修复均由 Claude 完成。两种审查最多初审加两次复审，仍未解决就停止报告，由用户决策。prompt 可省略，默认从当前聊天提取任务。[完整使用约定](skills/ask-claude/SKILL.md) · [设计与来源调查](docs/ask-claude/research.md)

## ask-codex

独立的 `ask-codex` 沿用四种协作模式，通过本机已登录的 Codex CLI 调用，默认 `gpt-6.2-sol`，可按用户要求指定模型。需要 Python 3.10+、Git 和 Codex CLI 0.172.0+。

```sh
npx skills add Sakura4036/vibe-skills --agent claude-code --skill ask-codex
```

```text
/ask-codex [prompt]
/ask-codex advice [prompt]
/ask-codex review [prompt]
/ask-codex review-fix [prompt]
```

Codex 中使用 `$ask-codex`，其他 IDE 沿用各自的技能调用方式。`review` 由当前 agent 修复，`review-fix` 由 Codex 修复；初审后最多两次复审，仍有未决项就停止报告。每轮保持同一 thread，审查使用 read-only，修复使用 workspace-write，复审显式切回只读。[完整使用约定](skills/ask-codex/SKILL.md) · [接口与来源调查](docs/ask-codex/research.md)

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
