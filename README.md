# Vibe Skills

Vibe 是一个适用于 Codex 和 Claude Code 的编码技能，帮你把已确认的决策落实到代码和验收标准中。

[安装](#安装) · [开发流程](#一般开发流程) · [命令索引](#按任务选命令) · [示例](#命令示例) · [参考](#references)

<p align="center">
  <a href="docs/vibe/diagrams/overview.svg"><img src="docs/vibe/diagrams/overview.svg" width="480" alt="Vibe 的六层架构。项目知识指导调研和讨论，确认的决策指导开发与交付，再通过验证、审查和复盘持续改进。"></a>
</p>

图中的项目资料和方法按需选用。比如在 Codex 中修一个小问题，直接说清**要改什么、怎么验收、做到哪一步就停**。

```text
$vibe 修复搜索乱序，补回归测试，先别提交。
先搜 A 再搜 B，A 晚到也不能覆盖 B。
```

## 安装

在终端运行以下命令，即可在所有 Codex 项目中使用 `$vibe`。

```sh
npx skills add Sakura4036/vibe-skills --global --agent codex --skill vibe
```

<details>
<summary>Codex 插件、Claude Code 和本地安装</summary>

**Codex 插件**（在终端运行）

```sh
codex plugin marketplace add Sakura4036/vibe-skills
codex plugin add vibe-skills@vibe-skills
```

**Claude Code 插件**（在会话中运行，入口为 `/vibe-skills:vibe`）

```text
/plugin marketplace add Sakura4036/vibe-skills
/plugin install vibe-skills@vibe-skills
```

用 `npx skills` 安装到 Claude Code 时，把 `--agent codex` 换成 `--agent claude-code`，入口为 `/vibe`。Windows PowerShell 无法运行 `npx` 时可用 `npx.cmd`。

**从本地安装到单个项目**

在目标项目根目录运行。假设 `vibe-skills` 与目标项目位于同一父目录，其他布局请替换为本机的 [skills/vibe/](skills/vibe/) 路径。

```sh
npx skills add ../vibe-skills/skills/vibe --agent codex
```

Vibe 可独立安装，测试工具、凭据和运行环境由目标项目提供。

</details>

## 一般开发流程

直接说目标时，[`auto`](skills/vibe/references/playbooks.md) 会选择路径。改动明确就直接实现、验证、审查。需求未定先用 `grill` 讨论，疑难故障先用 `diagnose` 定位。

<p align="center">
  <a href="docs/vibe/diagrams/development.svg"><img src="docs/vibe/diagrams/development.svg" width="700" alt="从 auto 开始。需求未定先 grill，疑难故障先 diagnose。实现、验证和审查通过后，本地汇报或按授权交付 PR。"></a>
</p>

**分阶段开发**时，用 `to-spec` 写规格，确认后再用 `to-plan` 拆阶段。每个阶段都要验证各项改动能否一起工作，全部通过后再独立审查。

1. `$vibe to-plan 按已确认的 search/spec.md 分两阶段，先修正结果，再减少请求。`
2. `$vibe implement 执行 search/00-index.md，第一阶段验收通过就停，不提交。`

换会话前用 `handoff` 记录进度。继续时，把[计划索引或计划总览链接](skills/vibe/references/implement-plan.md#resume-in-a-new-session)交给 `implement`。

只需要 **PR 草稿**时用 `pr`。下面这条[执行到 PR](skills/vibe/references/plan-to-pr.md)的指令会授权提交、推送和创建或更新 PR。合并和部署需另行授权。

```text
$vibe implement 执行到 PR，目标分支 main。
计划见 search/00-index.md。
```

## 按任务选命令

只做其中一步时，用 `$vibe <命令> <任务描述>`，例如 `$vibe review 审查当前改动，只报告问题`。

[需求与决策](#需求与决策) · [开发与交接](#开发与交接) · [项目配置与维护](#项目配置与维护) · [命令示例](#命令示例)

### 需求与决策

<p align="center">
  <a href="docs/vibe/diagrams/decisions.svg"><img src="docs/vibe/diagrams/decisions.svg" width="700" alt="用 repeat 和 reframe 说清需求，用 principles、goals、research 判断方案，用 wayfinder 追踪未决问题，用 to-spec 写规格。"></a>
</p>

一次能谈完的选择用 `grill`。多个问题相互依赖，需要跨会话推进时，用 `wayfinder` 建立决策地图。

**搜索值得加 50 ms 防抖吗？** 用 `principles` 明确结果正确性优先，用 `goals` 约定延迟上限和减少请求的目标，再用 `research` 回放同一组输入，比较显示结果、延迟和请求量。

[重要决定](skills/vibe/references/decisions.md)按要求记在已有规格、架构决策记录或工单里，保留理由、替代方案和决策者。决定变更后，沿链接复查受影响的任务与验收。

### 开发与交接

<p align="center">
  <a href="docs/vibe/diagrams/delivery.svg"><img src="docs/vibe/diagrams/delivery.svg" width="700" alt="按任务选择 to-tickets、to-plan 或 subagent。用 sharpen、architect、tdd 设计和实现，用 blast-radius、handoff、pr 检查和交接。"></a>
</p>

工单适合独立分派，计划适合分阶段验收，也能沿用已有工单。两者都支持[保存到本地或工单系统](skills/vibe/references/planning-storage.md)。

Vibe 按需派工，主 agent 负责验收。想指定子 agent 协作，可在请求末尾加 `with subagents`，或在任务中途发 `$vibe subagent`。

### 项目配置与维护

<p align="center">
  <a href="docs/vibe/diagrams/maintenance.svg"><img src="docs/vibe/diagrams/maintenance.svg" width="700" alt="用 setup、create-verification、maintain-verification 配置项目，用 retro、correct、moonshot 改进工作，用 unslop、no-comments、no-prose 精简内容。"></a>
</p>

`no-comments` 和 `no-prose` 默认会修改文件。只想看建议时加 `audit`，例如 `$vibe no-prose audit AGENTS.md`。

## 命令示例

<details>
<summary>展开全部命令和示例</summary>

把两列连起来即可调用。点击示例查看执行规则。

| 命令 | 示例 |
| --- | --- |
| `$vibe auto` | [修复搜索乱序并补测试，先别提交](skills/vibe/SKILL.md#auto) |
| `$vibe setup` | [整理本项目的启动和测试指引](skills/vibe/references/setup.md) |
| `$vibe subagent` | [分头核对网页和命令行的调用方](skills/vibe/SKILL.md#delegation) |
| `$vibe repeat` | [先复述导出需求，等我确认](skills/vibe/references/repeat.md) |
| `$vibe reframe` | [如何准确描述用户收到两封邮件的问题？](skills/vibe/references/reframe.md) |
| `$vibe principles` | [搜索准确性和速度冲突时，现有原则怎么取舍？](skills/vibe/references/principles.md) |
| `$vibe goals` | [为搜索拟定可回放的成功标准，只讨论](skills/vibe/references/goals.md) |
| `$vibe research` | [结合 replay.csv 判断是否值得加 50 ms 防抖](skills/vibe/references/research.md) |
| `$vibe wayfinder` | [续接 migration/wayfinder/map.md，推进下一项](skills/vibe/references/wayfinder.md) |
| `$vibe grill` | [和我讨论取消请求后如何处理迟到的结果](skills/vibe/references/grill.md) |
| `$vibe to-spec` | [把谈定的搜索行为写进 search/spec.md](skills/vibe/references/planning.md#to-spec) |
| `$vibe to-tickets` | [按已确认的导出需求拆工单，只给草案](skills/vibe/references/tickets.md) |
| `$vibe to-plan` | [沿用这批工单，按单个导出和批量导出分阶段](skills/vibe/references/planning.md#to-plan) |
| `$vibe implement` | [只实现第一张工单，不提交](skills/vibe/references/development.md#tdd-and-implement) |
| `$vibe diagnose` | [定位重试时偶发的重复发送](skills/vibe/references/diagnosing-bugs.md) |
| `$vibe tdd` | [先写一个响应乱序的失败测试，再修复](skills/vibe/references/tdd.md) |
| `$vibe sharpen` | [从调用点找出最值得重构的模块](skills/vibe/references/sharpen.md) |
| `$vibe architect` | [比较两种重试接口，先不写代码](skills/vibe/references/architect.md) |
| `$vibe create-verification` | [建立导出功能的项目验证技能](skills/vibe/references/verification.md#create-verification) |
| `$vibe maintain-verification` | [检查新版 CLI 的验证步骤是否还有效](skills/vibe/references/verification.md#maintain-verification) |
| `$vibe verify` | [回放搜索乱序，记录实际显示的结果](skills/vibe/references/verification.md#record-a-run) |
| `$vibe review` | [按 spec.md 和项目规范审查当前改动](skills/vibe/references/review.md) |
| `$vibe blast-radius` | [新增一列会影响哪些 CSV 消费方？](skills/vibe/references/blast-radius.md) |
| `$vibe pr` | [根据当前改动起草 PR，暂不发布](skills/vibe/references/pr.md) |
| `$vibe handoff` | [写下当前进度，供下次会话继续](skills/vibe/references/handoff.md) |
| `$vibe retro` | [为什么这次花了这么久才找到测试入口？](skills/vibe/references/retro.md) |
| `$vibe correct` | [防止新命令再次漏登到 --help](skills/vibe/references/correct.md) |
| `$vibe moonshot` | [把安装包检查耗时降到十分之一，保持检测能力](skills/vibe/references/moonshot.md) |
| `$vibe unslop` | [精简发布说明，保留兼容性提醒](skills/vibe/references/unslop.md) |
| `$vibe no-comments` | [audit src/ 只列出建议删除的注释](skills/vibe/references/no-comments.md) |
| `$vibe no-prose` | [audit 只读检查 AGENTS.md 中的冗余指令](skills/vibe/references/no-prose.md) |

</details>

## References

Vibe 可独立使用，无需另装以下技能。

| Skill 仓库 | Vibe 参考的内容 |
| --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Matt Pocock 的需求讨论、Wayfinder、任务拆分、TDD 与代码审查 |
| [cursor/plugins](https://github.com/cursor/plugins) · [pstack](https://github.com/cursor/plugins/tree/572c11662fb2a377c3704d21a73bd0ab1034459f/pstack) | Lauren Tan 的架构设计、真实场景验证、影响分析与纠错 |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 澄清假设、保持简单、限制改动范围、明确验收标准 |
| [humanlayer/skills](https://github.com/humanlayer/skills) · [show-me](https://github.com/humanlayer/skills/tree/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/plugins/show-me) | Dex Horthy 的变更图示方法，经 Matt 的 `pr` 技能引入 |
| [LearnPrompt/big-ask](https://github.com/LearnPrompt/big-ask) | 只读审查时隔离测试缓存和其他文件写入 |

本页图示基于 [tt-a1i/archify](https://github.com/tt-a1i/archify) 绘制。

<details>
<summary>其他对照项目与历史参考</summary>

- 页面生成与界面设计的归档项目包括 [QingYunA/answer-me-with-html](https://github.com/QingYunA/answer-me-with-html)、[Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)、[pbakaus/impeccable](https://github.com/pbakaus/impeccable) 和 [edisonmbli/refactoring-ui-skill](https://github.com/edisonmbli/refactoring-ui-skill)。
- 已移除的 [`ask` 命令](docs/third-party-skills.md#vibe-ask)参考了 [inbarajaldrin/devdroid](https://github.com/inbarajaldrin/devdroid) 和 [hunvreus/skill-issue](https://github.com/hunvreus/skill-issue)，另对比了 [Yeachan-Heo/oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex) 和 [trailofbits/skills](https://github.com/trailofbits/skills)。

</details>

[改编说明](docs/third-party-skills.md#vibe) · [版本索引](references/README.md) · [工作流对照](docs/vibe/workflow-trial.md) · [MIT 许可](LICENSE)
