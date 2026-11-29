# 开源开发流程 · 讲师资料

本页按 2026 年 11 月 28 日核对的两个提交备课。Matt Pocock 的 `ask-matt` 适合讲“怎么把一段讨论交给实现者”。Lauren Tan（poteto）的 pstack 适合讲“怎样从真实产品取得证据，以及谁负责把 PR 推进到哪一步”。下文沿用作者文档的技能名。课堂可以用中文给任务，技能名、文件路径和 PR 状态保留原文，便于学员对照。[Matt 的流程入口](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/ask-matt/SKILL.md) · [pstack 的入口与安装说明](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/README.md)

## Matt 的主线怎样交接

| 讲到哪一步 | 对照上游时看什么 |
| --- | --- |
| 首次进入项目 | `/setup-matt-pocock-skills` 确认项目用什么 tracker、如何记录状态、到哪里读术语表和 ADR。它内置 GitHub、GitLab 和本地 Markdown 约定，也可以记录团队另选的 tracker。后续命令说“发布到 tracker”时，实际动作由这个选择决定。[项目设置](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/setup-matt-pocock-skills/SKILL.md) |
| 有些需求还说不清 | 有项目目录时用 `/grill-with-docs`，先查代码能够回答的问题，再问开发者需要决定的事。没有工作目录时可用 `/grill-me`。遇到要运行才知道的交互、状态或业务规则，可用 `/handoff` 将一个问题带到独立会话做 `/prototype`，再把观察结果带回讨论。[分流规则](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/ask-matt/SKILL.md) · [原型的范围与交接](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/prototype/SKILL.md) |
| 决定是否落文档 | 一次会话能做完的工作可以就地 `/implement`。跨会话的工作先用 `/to-spec` 汇总已有决定，和开发者确认从哪些接口验证行为，然后将用户故事、实现和测试决定、范围写入 tracker。[规模判断](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/ask-matt/SKILL.md) · [spec 模板](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/to-spec/SKILL.md) |
| 把 spec 拆成可领的票 | `/to-tickets` 让每张票交付一项可以独立演示或验证的行为，写出验收条件和依赖，开发者确认粒度后才发布。跨全库的机械迁移可先增加兼容形式，再分批迁移调用点，最后删除旧形式。逐票运行 `/implement` 时，每张票启动前可清空上下文，工作完成后 review 并提交到当前分支。[拆票规则与模板](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/to-tickets/SKILL.md) · [单次实现的结束动作](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/implement/SKILL.md) |
| 复查和复盘 | `/code-review` 固定比较基点，用 `git diff <fixed-point>...HEAD` 取得差异。独立上下文分别查仓库规范和原始规格；如果找不到规格，会如实标记。交付后可用 `/retro` 回看哪项反复发生的失误值得加成工具检查或项目规则。[双维度审查](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/code-review/SKILL.md) · [复盘](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/retro/SKILL.md) |

**学员问“能只用本地文件吗？”** 可以。选择 Local Markdown 后，一项功能的需求写在 `.scratch/<feature-slug>/spec.md`；实现票放在同目录的 `issues/<NN>-<slug>.md`，从 `01` 起按依赖顺序编号，每票一个文件。票内的 `Blocked by` 记前置票号或标题。使用支持原生依赖的远端 tracker 时，团队在 issue 之间建立阻塞关系。两种载体都能判断某张票今天能否开工。[本地 tracker 约定](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md) · [发布票和依赖的方法](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/to-tickets/SKILL.md)

### 选择整份 spec 时，谁负责哪次合并

`/implement-spec` 接受已拆票的 spec。讲师可以画三张票，A 和 C 没有前置票，B 依赖 A。以下时间点都能从技能正文的九个步骤查到。[调度与交付原文](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/implement-spec/SKILL.md)

1. 主 agent 读依赖、建集成分支。A、C 可由两个全新上下文的实现者同时开工。每张票各有自己的分支和 worktree，以集成分支为起点，按 `/tdd` 实现。
2. 完工的实现者先把最新集成分支合入自己的分支，再由负责合并的子 agent 把票的结果合回集成分支。A 合入后，B 已具备开工条件，即使 C 仍在进行。
3. 当 tracker 靠 PR 关票，或开发者要求 PR，第一次合入集成分支后就开 draft PR，关联 spec 和票。所有票合入后，在集成分支运行一次 `/code-review`，交给一名新的实现者集中修复发现。
4. 有 draft PR 就将它标为 ready for review；其余情况按 tracker 的规则结票，报告集成分支。最后清理各票的 worktree。这里两次“合并”的目标都是开发分支；向主干交付的 PR 此时交给评审者。[实现者、合并者与 PR 生命周期](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/implement-spec/SKILL.md)

`/pr` 负责写 PR 正文。模板要求用能看懂改动的最小图或差异片段做摘要，给出前后证据，再交代回滚难度和影响面。讲者可用两句话分别说明“功能改了什么”和“评审者如何复核”。[PR 正文模板](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/pr/SKILL.md)

## pstack 怎样选流程和终点

在 Cursor 里从技能菜单选 `/poteto-mode`，写清目标、可判定的完成条件、希望看到的证据，以及需要停下来的地方。它会按任务选择 playbook。下表的英文名是 playbook 名，可随目标写进请求。在 Claude Code 安装 pstack 插件时，用 `/pstack:poteto-mode`，其他插件技能也遵循同一命名规则。Cursor 专有功能在 Claude Code 的可用性与替代方式由上游适配说明逐项列出。[任务入口](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/docs/guide/02-poteto-mode.md) · [Claude Code 命令、路径及能力映射](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/docs/harness/claude-code.md)

| 开发者要求 | pstack 文档规定的动作和终点 |
| --- | --- |
| 实现功能并开 PR | Feature 安排设计、实现和真实入口验证，转入 Opening a PR。它默认开 **ready** 的 PR，在正文写明动机、具体改动和验证依据。开 PR 后，需要持续跟进时再进入 Babysit。[Feature](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/playbooks/feature.md) · [Opening a PR](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) |
| 查状态或把已有 PR 看护到可合并 | Babysit 的 `check` 做一轮查询，`threads-only` 只处理评审讨论，`drive` 持续推进到 merge-ready。按冲突、评审线程、CI 的顺序排查；发现冲突或 base 过期就报告需要 rebase 的分支。看护止于可合并。[Babysit 的三种模式](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/playbooks/babysit.md) |
| 准备一组 PR，交给开发者审、合 | Autopilot-stack 负责构建和验证，等每个 PR 当前 head 的 CI 通过后交回。只有确实依赖另一张 PR 才叠在其分支上。交接后再次推送需要操作者放行。[Autopilot-stack](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) |
| 授权合并一组相互独立的 PR | Autopilot-full 让每张 PR 有一位负责人，独立验证者从真实入口复查；每次更新 head 都需相应的绿色 CI。合并授权只覆盖指定队列；开发者明确留给自己合并的 PR 停在 merge-ready，代码托管平台强制要求的审批照常生效。[Autopilot-full 的授权与验证](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/playbooks/autopilot-full.md) |
| 现在合并已有的 PR 栈 | Shipping 为每张 PR 分配未写过这项改动的验证者。自底向上只合并连续通过验证的部分，遇到第一张未通过的 PR 停下；合并后读回远端状态与目标分支，排队中的 PR 继续等实际结果。[Shipping](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/playbooks/shipping.md) |

课堂可以用“把 PR 准备好，我来合”演示 Autopilot-stack 的交接点，再把要求改成“这些独立 PR 经复验后可以合并”讨论 Autopilot-full。两句话都是教学示例。它们授权的工作止于各自指定的 PR 状态；部署另有操作和权限。[作者对授权与部署的说明](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/SKILL.md) · [验证与交付指南](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/docs/guide/06-verify-and-ship.md)

## 项目自己的 verify 从哪里来

| 上游技能（Cursor 写法） | 讲师可以让学员查看的产物 |
| --- | --- |
| `/create-verification-skill` | 在目标项目生成 `.cursor/skills/verify-<app>/`。读启动、健康检查、操作、采证和清理步骤，以及 `features/` 中的功能索引。交付前要实跑一项已登记功能，并确认清理后证据仍在。Claude Code 对应的项目目录是 `.claude/skills/`。[生成器](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/create-verification-skill/SKILL.md) · [路径映射](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/docs/harness/claude-code.md) |
| `/maintain-verification-skill` | 从源码逐个核对登记的功能，再从真实入口逐个运行。修正验证文档或脚本后实跑确认，最多交一张修正 PR。若发现产品行为确实损坏，将复现与预期交还给开发者，保留原验收条件。[维护与结果定义](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/maintain-verification-skill/SKILL.md) |
| `/create-formal-verification-skill` | 选择真实代码承诺的一项性质，例如“重试仍只写入一次”，记录工具、假设、检查边界和对应提交。在临时改坏的真实代码上证明它能发现问题，再撤销临时改动，复查基线。[形式化验证生成器](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/create-formal-verification-skill/SKILL.md) |
| `/maintain-formal-verification-skill` | 对比上次同步的提交和当前源码，更新模型或验证程序，再运行检查。出现反例就按步骤在真实代码上核实，区分模型与代码脱节、产品确实违反性质两种结果。[形式化验证维护](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/maintain-formal-verification-skill/SKILL.md) |

给学员举例时，若项目把自己的技能命名为 `verify-notes`，可以要求“用 `/verify-notes` 编辑一条笔记，重开后给我看它保存的正文”。这是课程拟定的项目名和操作。生成器属于 pstack 插件（Claude Code 中为 `/pstack:create-verification-skill`），生成的技能归项目，使用它时应按项目实际登记的名称调用。pstack 的验证指南给出了直接调用 `/verify-<app>` 的示例。[从生成验证说明到调用项目技能](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/docs/guide/06-verify-and-ship.md) · [插件命名规则](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/docs/harness/claude-code.md)

## 定位、测试与续接时翻哪一页

- 症状清楚但原因未知，先取得能检出该错误的运行信号。进入实现后，从与开发者确认的公开接口开始，每次一个行为，经历红到绿。上游此版本将重构取舍放到审查环节。[诊断流程](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/diagnosing-bugs/SKILL.md) · [TDD 的测试边界与循环](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/tdd/SKILL.md)
- 启动后查的是实例是否可用，操作后查的是用户实际得到什么。跨会话时从既有记录、分支与提交恢复，再从真实产物核实继承的结论。提交前后对齐 PR head 和证据是本讲给两套工具补的交接要求。[真实产物的验证原则](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/principle-prove-it-works/SKILL.md) · [Session pickup](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/playbooks/session-pickup.md)
- GitHub 的 pull_request 工作流可能检出模拟合并提交。回读必需检查时，还要确认运行针对哪组 head 与 base。[GitHub 的合并引用说明](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#how-the-merge-branch-affects-your-workflow) · [GitHub CLI 的 PR checks](https://cli.github.com/manual/gh_pr_checks)
