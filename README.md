# Vibe Skills

把个人编码工作流带到不同项目。使用当前仓库的规范和验证入口，以最小改动交付可验证的结果。技能入口是 [coding-workflow](skills/coding-workflow/SKILL.md)。

小改动直接改并验证。交互拿不准时先试 UI 原型，由你确认 spec。已确认的功能需要分阶段验收或跨会话执行时，才拆本地 plan。各阶段的负责人、验收方式和交接边界见[第一阶段个人开发工作流](docs/phase-one-development-workflow.md)。

## 安装

从以下三种方式中任选一种。仓库公开可读。

### npx skills

```sh
npx skills add Sakura4036/vibe-skills --global --agent codex --skill coding-workflow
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

在目标项目用 `/vibe-skills:coding-workflow setup` 初始化。通过 `npx skills` 单独安装到 Claude Code 时，入口是 `/coding-workflow setup`。

## 常用入口

| 调用 | 用途 |
| --- | --- |
| `$coding-workflow setup` | 在目标仓库填充根目录 `AGENTS.md`，补齐缺失的 Karpathy、Matt 和 pstack 依赖，再启动 Matt 的项目配置。 |
| `$coding-workflow repeat` / `grill` | 核对理解，或讨论实质性的未决问题。 |
| `$coding-workflow to-spec` / `to-plan` | 写入本地 `docs/vibe/specs/` 或分阶段的 `docs/vibe/plans/`。 |
| `$coding-workflow create-verification` / `maintain-verification` | 建立或维护仓库级 `verify-*`，复用真实启动、测试和证据入口。 |
| `$coding-workflow tdd` / `implement` / `review` | 做测试驱动、实现或评审。`implement` 可接单个 task、已确认的 spec 或整份本地 plan。 |
| `$coding-workflow pr` / `unslop` | 按实际改动写 PR 描述，或在保留原意的前提下改写文字。 |
| `$coding-workflow auto` | 按任务选最短流程。省略命令也是此模式。 |

例如 `$coding-workflow 修复重试后旧响应覆盖已完成状态的问题，先别提交。`

## 执行和续接整份 plan

在目标项目中，把路径换成自己的计划索引即可。

```text
$coding-workflow implement 按整个 plan 执行 docs/vibe/plans/2026-11-28-filter/00-index.md
```

主 agent 读取 spec，按阶段派发 task。默认共享当前工作区，同阶段内没有依赖且改动文件互不重叠的 task 可以并行。子 agent 交回改动和测试结果，主 agent 核对整阶段的验收项，通过后继续。若真实页面验收未通过，或需要调整 spec，主 agent 会停下来说明情况。最后一个阶段通过后，独立 reviewer 审查整份改动，修复后再复查。

换会话时仍用 `implement`。先给新 agent 计划索引；阶段中途再给 handoff 路径，让它接着完成待办或验收。若已在完整阶段边界留下详细提交，新 agent 可以根据 plan 和 commits 继续。Review 通过后，可让 agent 提交、推送并创建 PR。合并和部署分别由你明确指示。详见[整份 plan 执行规则](skills/coding-workflow/references/implement-plan.md)。

### 在临时项目里试一次

从本仓库运行 `python3 skills/coding-workflow/evals/plan_smoke.py prepare`，它会打印一个临时 Git 仓库的路径。在那个目录开一个新会话。测试本地修改时，通过文件选择器引用本仓库的 `skills/coding-workflow/SKILL.md`；测试已安装的版本时，直接输入：

```text
$coding-workflow implement 按整个 plan 执行 plan/00-index.md，不提交、不推送、不开 PR。
```

完成后回到本仓库，运行 `python3 skills/coding-workflow/evals/plan_smoke.py check <临时仓库路径>`。它会实际调用 CLI，检查输出、已有的 README 改动和 Git 提交。要验证调度过程，再查看会话里的子任务派发、两阶段验收和独立 reviewer 的结论。[演练脚本](skills/coding-workflow/evals/plan_smoke.py)

## 上游分工

| 任务 | 工作流如何选择 |
| --- | --- |
| 澄清、排错、TDD、实现、评审、PR | 使用 Matt 的对应技能。整份 plan 借鉴 Matt 的 `implement-spec`，按本地 task、共享工作区和阶段验收规则调度。 |
| 规格与计划 | 规格可复用 Matt `to-spec` 的用户故事和测试边界。默认交付到本地 Markdown，计划按可独立验证的阶段组织。 |
| 项目验证 | 调用 pstack 的 `create-verification-skill` 或 `maintain-verification-skill`。针对改动时复验受影响的功能，明确要求全量审计时逐项验证。 |
| 文字与影响分析 | `unslop` 使用 pstack 原版。评审涉及共享契约时追踪实际调用方；明确要求影响分析且已安装时可用 `blast-radius`。 |

`setup` 复用宿主已发现的技能，只从上游安装缺项。验证创建、验证维护和 `unslop` 是默认 pstack 依赖，其他 pstack 技能按需使用。源文件位于 `skills/coding-workflow/`，三种安装方式共享同一份内容。

参考 [Matt Pocock 工程技能](https://github.com/mattpocock/skills/tree/main/skills/engineering)、[Karpathy Guidelines](https://github.com/multica-ai/andrej-karpathy-skills/tree/main/skills/karpathy-guidelines) 和 [pstack](https://github.com/cursor/plugins/tree/main/pstack)。
