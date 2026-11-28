# Vibe Skills

把个人编码工作流带到不同项目。使用当前仓库的规范和验证入口，以最小改动交付可验证的结果。技能入口是 [vibe](skills/vibe/SKILL.md)。

小改动直接改并验证。交互拿不准时先试 UI 原型，由你确认 spec。已确认的功能需要分阶段验收或跨会话执行时，才拆本地 plan。各阶段的负责人、验收方式和交接边界见[第一阶段个人开发工作流](docs/phase-one-development-workflow.md)。

第二阶段从已确认的 plan 开始，经过阶段验收、独立复验和 CI，交付一条由开发者审查的 PR。命令示例、续接方法和真实案例见[第二阶段开发工作流](docs/phase-two-development-workflow.md)。

## 安装

从以下三种方式中任选一种。仓库公开可读。

### npx skills

```sh
npx skills add Sakura4036/vibe-skills --global --agent codex --skill vibe
```

这条命令把技能装入 `~/.agents/skills/`。需要为其他受支持的客户端安装时，选择对应的 `--agent`。Windows PowerShell 无法运行 `npx` 脚本时可使用 `npx.cmd`。

### Codex 原生插件

```sh
codex plugin marketplace add Sakura4036/vibe-skills
codex plugin add vibe-skills@vibe-skills
```

可先用 `codex plugin list` 确认已配置的入口。已有个人版时，把它迁移到选定的安装渠道，保留已有自定义内容，并核对发现结果。

### Claude Code 插件

在 Claude Code 会话中运行：

```text
/plugin marketplace add Sakura4036/vibe-skills
/plugin install vibe-skills@vibe-skills
```

在目标项目用 `/vibe-skills:vibe setup` 初始化。通过 `npx skills` 单独安装到 Claude Code 时，入口是 `/vibe setup`。

## 常用入口

| 调用 | 用途 |
| --- | --- |
| `$vibe setup` | 从目标仓库的代码、配置和 CI 提取命令与约定，补齐项目指引，复用已有跟踪和领域文档。 |
| `$vibe repeat` / `grill` | 核对理解，或讨论实质性的未决问题。 |
| `$vibe to-spec` / `to-plan` | 写入本地 `docs/vibe/specs/` 或分阶段的 `docs/vibe/plans/`。 |
| `$vibe create-verification` / `maintain-verification` | 建立或维护仓库级 `verify-*`，复用真实启动、测试和证据入口。 |
| `$vibe tdd` / `implement` / `review` | 做测试驱动、实现或评审。`implement` 可接单个 task、已确认的 spec 或整份本地 plan。 |
| `$vibe pr` / `unslop` | 按实际改动写 PR 描述，或在保留原意的前提下改写文字。 |
| `$vibe auto` | 按任务选最短流程。省略命令也是此模式。 |

例如 `$vibe 修复重试后旧响应覆盖已完成状态的问题，先别提交。`

## 建立项目验证能力

在目标项目里输入 `$vibe create-verification 为编辑、保存、从列表重新打开这条路径生成验证 skill`。生成的 `verify-*` 记录如何启动正确版本、准备测试数据、走用户入口和保留证据。对保存这类关键副作用，首次建立或实质修改配方时，在临时副本制造一次“提示保存成功，重新打开却是旧值”的故障，检查同一配方能否检出。

整份 plan 的独立 reviewer 可用相同配方、新数据和独立证据目录复验待审版本。观察符合预期记为 `PASS`，实际行为偏离记为 `FAIL`，浏览器、账号等前置条件阻止观察记为 `BLOCKED`。页面或命令变化后，用 `$vibe maintain-verification` 复验受影响的流程。详见[项目验证规则](skills/vibe/references/verification.md)。

## 执行和续接整份 plan

在目标项目中，把路径换成自己的计划索引即可。

```text
$vibe implement 按整个 plan 执行 docs/vibe/plans/2026-11-28-filter/00-index.md
```

主 agent 读取 spec，按阶段派发 task。默认共享当前工作区，同阶段内没有依赖且改动文件互不重叠的 task 可以并行。子 agent 交回改动和测试结果，主 agent 核对整阶段的验收项，通过后继续。若真实页面验收未通过，或需要调整 spec，主 agent 会停下来说明情况。最后一个阶段通过后，独立 reviewer 审查整份改动，修复后再复查。

换会话时仍用 `implement`。先给新 agent 计划索引；阶段中途再给 handoff 路径，让它接着完成待办或验收。若已在完整阶段边界留下详细提交，新 agent 可以根据 plan 和 commits 继续。Review 通过后，可让 agent 提交、推送并创建 PR。合并和部署分别由你明确指示。详见[整份 plan 执行规则](skills/vibe/references/implement-plan.md)。

### 按 plan 执行到 PR

```text
$vibe implement 按 plan 执行到 PR：docs/vibe/plans/2026-11-28-filter/00-index.md，目标分支 main。
```

这句话同时授权本次计划的提交、推送和创建或更新 PR。主 agent 开工前核对目标仓库、分支、验证环境及发布权限。验收发现明确缺陷时，派修并重验当前阶段；环境阻塞时尝试已授权的恢复。需要改 spec、补权限或反复失败且没有新线索时，再找你决定。

阶段通过后，独立 reviewer 在最终候选提交上复验。主 agent 发布后从托管平台读回 PR，核对目标、来源分支、实际 head 和审查证据，再把 PR 链接交给你。你可以另加“发布前先和我确认测试仓库”，本地工作照常推进，到发布处等你确认。普通 `$vibe implement` 遇到阶段验收失败时仍按第一阶段约定停下。[完整交付规则](skills/vibe/references/plan-to-pr.md)

PR 创建后，主 agent 会等待这次改动应跑的 CI，并记录检查名称、运行链接、实际版本和结果。换会话时可以输入 `$vibe implement 从交接记录继续这份 plan 到 PR，核对当前 head 和 CI 后交给我审查`。新会话会找回已有 PR，检查上次审查以后是否又有提交；head 有变化时重新核对受影响的验收项。详情见[PR 中断恢复与 CI](skills/vibe/references/pr-ci-resume.md)。

### 在临时项目里试一次

从本仓库运行 `python3 skills/vibe/evals/plan_smoke.py prepare`，它会在本仓库忽略的 `tests/cases/` 下创建独立 Git 仓库并打印路径。后续测试和真实演练的仓库也放在这里。在那个目录开一个新会话。测试本地修改时，通过文件选择器引用本仓库的 `skills/vibe/SKILL.md`；测试已安装的版本时，直接输入：

```text
$vibe implement 按整个 plan 执行 plan/00-index.md，不提交、不推送、不开 PR。
```

完成后回到本仓库，运行 `python3 skills/vibe/evals/plan_smoke.py check <临时仓库路径>`。它会实际调用 CLI，检查输出、已有的 README 改动和 Git 提交。要验证调度过程，再查看会话里的子任务派发、两阶段验收和独立 reviewer 的结论。[演练脚本](skills/vibe/evals/plan_smoke.py)

## 自包含约定

`skills/vibe/` 是完整的安装单元。所有命令的工作步骤、需要的示例和辅助文件随它一起分发，三种安装方式使用同一份实现。新增能力时，在包内编写或改写所需内容；引入他人材料时保留所需归属说明。安装和运行各命令均无需其他技能仓库。

工作流的设计借鉴了 Matt Pocock 的工程技能、pstack 的验证方法和 Karpathy Guidelines。目标项目提供自己的构建命令、测试工具和运行环境。`$vibe create-verification` 将项目特有的操作步骤写成该项目可维护的 `verify-*` 技能。维护规则见[仓库指引](AGENTS.md)。
