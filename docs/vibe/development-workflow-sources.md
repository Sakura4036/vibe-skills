# 常用开发流程和 skill · 讲师备课资料

核对日期为 2026 年 11 月 28 日。备课时先读 Matt 的 `ask-matt`，看他如何决定下一步。讲到“谁来判断功能做好了”时，再读 pstack 的验证指南。讲稿里的 `$vibe` 指令以本仓库打包的技能入口为准。[Matt 的流程原文](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/ask-matt/SKILL.md) · [pstack 验证指南](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/docs/guide/06-verify-and-ship.md) · [本课程的技能入口](../../skills/vibe/SKILL.md)

保存与进度采用后续确认的扩展：沿用 Matt 的本地 / tracker 两种载体，增加项目默认、每次覆盖、既有文档归属及唯一进度记录。下文本地计划示例不限制命令只能写本地文件。[运行规则](../../skills/vibe/references/planning-storage.md) · [任务、阶段及 review 进度](../../skills/vibe/references/progress.md)

## Matt Pocock 怎样从一个想法走到实现

| 讲者要回答的问题 | 上游做法与可引用的原文 |
| --- | --- |
| 什么时候问人，什么时候动手做原型？ | 在项目目录里用 `/grill-with-docs` 讨论开放问题，形成共享术语和可留存的决策。没有项目目录时可用 `/grill-me`。遇到谈话难以解决的状态、业务逻辑或 UI 问题，把一个具体问题用 `/handoff` 带到独立会话做 `/prototype`，再把结论带回原讨论。[主线与两种 grill](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/ask-matt/SKILL.md) · [原型的两种形态](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/prototype/SKILL.md) |
| 什么时候值得写 spec、拆 ticket？ | 单会话能完成的工作可就在原上下文 `/implement`。跨会话时用 `/to-spec` 整理已谈妥的用户故事、实现及测试决策，再用 `/to-tickets` 拆出各自可验证的行为，标明依赖。ticket 可放本地文件，也可写入项目的 issue tracker。选用哪种载体由项目配置决定。[spec 模板](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/to-spec/SKILL.md) · [拆票原则与两种模板](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/to-tickets/SKILL.md) |
| 谁来推进下一张票？ | 可以由开发者逐票启动 `/implement`，票与票之间清空上下文。也可以把整份 spec 交给 `/implement-spec`，由主 agent 读依赖图，为就绪的票分配独立分支和 worktree，再汇入集成分支。后者在 tracker 通过 PR 关票或开发者要求时开草稿 PR。[逐票实现](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/implement/SKILL.md) · [整份 spec 的调度与交付](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/implement-spec/SKILL.md) |
| 写完后查什么？ | 实现时用 `/tdd` 按行为逐步推进。`/code-review` 先确定比较点，再检查改动是否符合项目标准、是否实现原始规格。写 PR 时 `/pr` 组织变更、前后证据和合并风险。`/retro` 回看怎样改善 agent 下次工作的环境，包括检查、规范和工具。[审查的两个维度](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/code-review/SKILL.md) · [实现、PR 与复盘的衔接](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/ask-matt/SKILL.md) |

旧教程里的 `/to-prd`、`/to-issues` 可以在上游历史中找到。2026 年 7 月 2 日的提交将前者改名为 `/to-spec`，把规划与拆 issue 的工作合并到 `/to-tickets`。本课出现的 `$vibe to-plan` 是本项目命令，产出按阶段索引的本地计划。[上游改名与合并说明](https://github.com/mattpocock/skills/commit/386d4ff719a7c420ad1454232d0436b01f1b8c17) · [本地 plan 的结构](../../skills/vibe/references/planning.md)

## pstack 如何让下一位 agent 也能验证功能

| 原文 | 适合讲解的例子 |
| --- | --- |
| Prove It Works 要求直接观察所承诺的结果。 | CLI 改动运行真实命令，UI 改动走真实页面，承诺持久化就读回刚写入的值。用一句话就能点明两项观察的区别：界面提示成功后，重开时仍须读到刚写入的正文。[验证原则](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/principle-prove-it-works/SKILL.md) |
| `/create-verification-skill` 生成项目自己的 `.cursor/skills/verify-<app>/`。 | 把启动方式、实例健康检查、操作、证据和清理写清楚。功能索引把用户能做的事对应到验收结果。生成后先完整跑一个功能，在清理后检查证据仍可读取。[生成器](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/create-verification-skill/SKILL.md) · [从完成条件到实测的指南](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/docs/guide/06-verify-and-ship.md) |
| `/maintain-verification-skill` 将功能索引与源码对照，再实际运行已登记的功能。 | 按钮改名导致操作脚本找不到元素，修脚本后重跑。若能点击并得到 Saved，但重开读出旧值，记录产品回归，保留原来的预期值。[维护流程与结果定义](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/maintain-verification-skill/SKILL.md) |

## 课程作者在自包含的 `$vibe` 里做了哪些选择

| 课堂内容 | 本项目的依据 |
| --- | --- |
| 小改动直接做。交互拿不准时做可点击 UI 原型。开发者确认 spec 后，若需分阶段验收或跨会话，才用 `$vibe to-plan`，把 task 放在本地。 | [第一阶段的起点选择](phase-one-development-workflow.md) · [打包的规划流程](../../skills/vibe/references/planning.md) |
| 普通 `$vibe implement` 可接 task、spec 或整份 plan。整份 plan 默认共享当前工作区，同阶段无依赖且改动不重叠的 task 可并行。阶段验收通过后继续，失败或阻塞则报告。最后独立 review、修复与复查。 | [普通整份 plan 的执行与交接](../../skills/vibe/references/implement-plan.md) |
| 明确说“按 plan 执行到 PR”才委托该流程提交、推送并创建或更新 PR。在授权范围内修复明确缺陷并重验，由独立 reviewer 在候选提交复验，发布后对齐 PR head、审查证据和 CI。开发者分别决定合并和部署。 | [执行到 PR](../../skills/vibe/references/plan-to-pr.md) · [中断恢复与 CI 归属](../../skills/vibe/references/pr-ci-resume.md) |
| `$vibe create-verification`、`$vibe maintain-verification` 是本包入口。项目提供环境、数据和运行工具。L1 单元、L2 集成、L3 服务端到端、L4 浏览器是课程采用的分层。对持久化等关键断言，用一次正常保存和一次“应答成功但丢写”的受控故障检验，观察哪一步能将两者区分。 | [测试层级、项目 verify 与故障对照](../../skills/vibe/references/verification.md) · [两阶段课程案例](phase-two-development-workflow.md) |

## 深入阅读

- **生命周期。** Anthropic 的 playbook 以 Plan、Design、Build、Test、Deploy、Maintain 六阶段讨论人员分工与反馈。开场可以问，代码写快以后，谁确认需求、谁验证行为、谁作上线决定？[The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- **验证与审查。** Claude Code 团队文章把 E2E、属性与差分测试放在一起，也讨论怎样用历史缺陷评价检查本身，以及审查结论为何要绑定提交。可结合笔记例子讲清浏览器操作、重开读值和 reviewer 复验各自回答的问题。[How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- **属性测试。** 先写下应成立的关系，再让工具生成输入寻找反例。例如对支持的笔记格式，序列化后再解析应还原原来的标题与正文。Hypothesis 的入门示例在 0 到 200 之间生成整数，为“总是小于 50”找到了恰好等于 50 的反例。[Hypothesis 官方快速入门](https://hypothesis.readthedocs.io/en/latest/quickstart.html)
- **差分测试。** 对同一批输入运行两个可比较的实现，逐项比较结果。例如更换导入器时，把所有旧笔记样本送给新旧解析器，核对标题和正文。发现差异后再按规格判定是哪边有错，或是否属于已确认的行为变化。[McKeeman，Differential Testing for Software，1998](https://www.cs.tufts.edu/comp/150FP/archive/bill-mckeeman/DifferentailTesting.pdf)
- **PR 上的绿勾。** `gh pr checks --required` 可筛出平台报告的必需检查。对照仓库设置核对本应运行的检查，再定位具体 run、job 和被测版本。GitHub Actions 的 `pull_request` 工作流默认可检出模拟合并提交，此时应记录对应的 head、base 和实际测试的 merge SHA。[GitHub CLI 的 PR checks](https://cli.github.com/manual/gh_pr_checks) · [GitHub 的 PR 合并引用与检出行为](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#how-the-merge-branch-affects-your-workflow)
