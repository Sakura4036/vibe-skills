# Vibe Skills

Vibe 是一个适用于 Codex 和 Claude Code 的编码技能。说清**要改什么、怎么验收、做到哪一步就停**。下面以 Codex 的 `$vibe` 为例。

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

直接说目标时，[`auto`](skills/vibe/references/playbooks.md) 会选择路径。你也可以只调用其中一步，例如 `$vibe review 审查当前改动，只报告问题`。

```mermaid
---
config:
  flowchart: { nodeSpacing: 14, rankSpacing: 36, padding: 8 }
---
flowchart TD
    A(["auto · 选择路径"]) -->|需求待定| G["grill<br/>讨论需求边界"]
    A -->|改动明确| I["implement<br/>实现或续做"]
    A -->|疑难故障| D["diagnose<br/>复现并定位"]
    G -->|确认并要求实现| I
    D -->|要求修复| I
    I --> V["verify<br/>验证实际结果"] --> R["review<br/>核对规格和规范"]
    R -->|按授权修复| I
    R -->|本地验收通过| L(["汇报结果"])
    R -->|通过且已授权开 PR| P(["创建或更新 PR<br/>核对远端和 CI"])
```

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

`$vibe <命令> <任务描述>`

[需求与决策](#需求与决策) · [开发与交接](#开发与交接) · [项目配置与维护](#项目配置与维护) · [命令示例](#命令示例)

### 需求与决策

```mermaid
---
config:
  flowchart: { nodeSpacing: 14, rankSpacing: 36, padding: 8 }
---
flowchart LR
    A("说清需求") -->|复述并等你确认| B["repeat"]
    A -->|厘清术语再改写| C["reframe"]
    D("判断方案") -->|提炼取舍原则| E["principles"]
    D -->|定义成功标准| F["goals"]
    D -->|用证据比较方案| G["research"]
    H("记录决策") -->|跨会话维护决策地图| J["wayfinder"]
    H -->|把共识写成规格| K["to-spec"]
```

**搜索值得加 50 ms 防抖吗？** 用 `principles` 明确结果正确性优先，用 `goals` 约定延迟上限和减少请求的目标，再用 `research` 回放同一组输入，比较显示结果、延迟和请求量。

[重要决定](skills/vibe/references/decisions.md)按要求记在已有规格、架构决策记录或工单里，保留理由、替代方案和决策者。决定变更后，沿链接复查受影响的任务与验收。

### 开发与交接

```mermaid
---
config:
  flowchart: { nodeSpacing: 14, rankSpacing: 36, padding: 8 }
---
flowchart LR
    A("安排工作") -->|拆出独立工单| B["to-tickets"]
    A -->|规划阶段与验收| C["to-plan"]
    A -->|分派剩余工作| D["subagent"]
    E("开发与验证") -->|找重构机会| F["sharpen"]
    E -->|比较接口设计| G["architect"]
    E -->|先写失败测试| H["tdd"]
    E -->|只读核查影响| I["blast-radius"]
    J("交接工作") -->|写进度和下一步| K["handoff"]
    J -->|起草 PR 文案| L["pr"]
```

工单适合独立分派，计划适合分阶段验收，也能沿用已有工单。两者都支持[保存到本地或工单系统](skills/vibe/references/planning-storage.md)。

Vibe 按需派工，主 agent 负责验收。想指定子 agent 协作，可在请求末尾加 `with subagents`，或在任务中途发 `$vibe subagent`。

### 项目配置与维护

```mermaid
---
config:
  flowchart: { nodeSpacing: 14, rankSpacing: 36, padding: 8 }
---
flowchart LR
    A("配置项目") -->|整理项目指引| B["setup"]
    A -->|建立验证技能| C["create-verification"]
    A -->|更新验证步骤| D["maintain-verification"]
    E("改进工作") -->|复盘会话| F["retro"]
    E -->|预防重复错误| G["correct"]
    E -->|挑战量化目标| H["moonshot"]
    I("精简内容") -->|润色文字| J["unslop"]
    I -->|清理冗余注释| K["no-comments"]
    I -->|精简 Agent 指令| L["no-prose"]
```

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

[工作流对照与局限](docs/vibe/workflow-trial.md) · [第三方技能来源与版本](docs/third-party-skills.md#vibe) · [MIT 许可](LICENSE)
