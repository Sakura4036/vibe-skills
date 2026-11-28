# 第一阶段个人开发工作流

第一阶段要练习的是由开发者带着 agent 完成一次交付。开发者确认预期行为、审阅 PR、决定合并和部署；agent 根据任务规模完成实现、验证和审查。即使把整份 plan 交给多个 agent 执行，这些决策也仍有明确的负责人。

## 1. 从需求选择起点

| 接到的工作 | 我的做法 |
| --- | --- |
| 范围明确的小改动，或原因已经定位的 bug | 直接交给 agent 改并验证。 |
| 新功能涉及多个模块，行为边界还需要讨论 | 先 grill。交互拿不准时做一个可操作的 UI 原型，体验后确定交互，再把谈定的行为写进 spec，由我确认。 |
| spec 已确认，一个会话能做完，也无需分阶段验收 | 直接把 spec 交给 agent 实现。 |
| 需要分阶段验收，或预计跨会话执行 | 从已确认的 spec 写本地 plan，按阶段拆 task 文件。每个 task 就是一个可交给 agent 的 Matt ticket，无须另建 issue。 |

## 2. 如何写一份能直接执行的 plan

沿用仓库已有的“总索引 → 阶段索引 → task 文件”。总索引指向已确认的 spec，说明阶段顺序；阶段索引列出本阶段要交付的行为、task 和验收项。每个 task 写清交付内容、前置依赖、预计改动文件和可观察的完成条件。主 agent 凭这些信息判断哪些任务现在就能派，哪些要等。

**写 plan 时定好每阶段要证明什么、从哪里观察；执行时由 agent 选择具体测法。** 只改筛选函数，现有单测能覆盖输入与输出就够了。若改到页面交互、页面状态或前后端联动，验收项就应写清用户在真实页面做什么、应该看到什么。已有的测试命令可以直接引用。实际改动越过预计范围时，执行 agent 补上相应验证。

## 3. 一句“按整个 plan 执行”意味着什么

| 时点 | 负责人 | 默认动作 |
| --- | --- | --- |
| 开始一个阶段 | 主 agent | 读 spec、阶段索引和 task，只派当前阶段内前置依赖已满足的 task。 |
| 安排并行 | 主 agent | 默认复用当前工作区。同阶段 task 之间无依赖、预计改动文件也不重叠时可以并行；会改同一文件就排先后。实际发现文件重叠时也按此重排。只有我明确要求隔离时才开 worktree。 |
| 交回 task | 实现子 agent | 说明实际改了什么、跑了哪些测试、观察到什么结果，以及还有什么问题。 |
| 放行阶段 | 主 agent | 对照阶段验收项，逐项确认合在一起的改动达到了预期。通过后记录结果，直接进入下一阶段。验收过不了，或需要调整 spec 时，停下来向我说明原因。 |
| 完成整个 plan | 主 agent | 默认启动独立 reviewer 子 agent，对照 spec 审查整个 plan 的改动，再处理审查发现。 |

例如，阶段要求“用户切换筛选条件后，列表显示匹配项”。即使两个子 agent 分别完成了筛选逻辑和页面接线、各自测试通过，主 agent 仍要看到真实页面上切换条件后的列表结果，才能放行。若真实页面起不来，这项验收仍待完成，要向我说明阻塞。

## 4. 阶段留痕与跨会话交接

**每阶段验收通过后，主 agent 用 handoff 文档或详细的阶段提交，留下完成状态、验收结果和遗留问题。** 新会话先读 plan。接下来读哪份材料、从哪一步继续，取决于上一次停在哪里。

| 上次停在哪里 | 交给新会话什么 | 从哪里继续 |
| --- | --- | --- |
| 阶段中途，例如代码已改完、页面验收还没做 | plan + handoff。标明阶段和 task、已做改动、已有验证、待做验收、遗留问题和下一步；涉及未提交改动时注明位置。 | 对照当前工作区，从本阶段未完成的 task 或验收项继续。 |
| 阶段已验收，使用 handoff | plan + handoff。注明通过的阶段、验收结果、遗留问题，以及下一个阶段。 | 从下一个未完成阶段开始。 |
| 阶段已验收，仅使用 commits | plan + 能还原阶段结果的详细 commits。提交说明应能对应到阶段、已完成的行为、实际验收结果及遗留问题。 | 对照 plan 和 commits 确认最近一个完整的阶段边界，再从下一个未完成阶段开始。 |

只靠 commits 接手的前提是**上一个阶段已完整验收**。task 做完、代码已提交、单测通过，都可能早于这个边界。阶段中途要换会话就写 handoff。选择 handoff 时也不要求为交接额外提交；若记录只证明“已实现”，新 agent 应把缺少证据的验收项保留为待办。

## 5. 审查、交付与复盘

| 审查路径 | 发现问题后怎么处理 |
| --- | --- |
| 整份 plan 默认走独立 reviewer 子 agent | reviewer 列出问题；主 agent 派子 agent 修复、补测试；reviewer 对照 spec 和测试结果复查，通过后关闭。 |
| 我另开 review 会话 | 明确的问题直接在该会话修复并验证。发现需要改 spec 时问我。 |
| 我请其他模型供应商审查 | 我把审查结论交回实现 agent。它对照 spec、代码和测试逐条判断，修复成立的问题，再审一轮，通过后关闭。 |

Review 通过后，我通常会让 agent 提交、推送、创建 PR。PR 写清改了什么、怎么验证的。我再看一遍 PR，合并和部署分别等我明确指示。

顺利交付就结束。反复返工、漏验或同类问题多次出现时才做 retro。项目通用且开工必读的规则在根目录 `AGENTS.md` 简述；较详细的项目规则、历史经验和架构或模块决策写进 `docs/agents/`，由根指引按需链接。可直接检查的漏项补进项目验证。跨项目都适用的经验再提炼进 `vibe-skills`。

## 6. 按优先级核对技能实现

优先检查会改变产品行为、工作区或交付状态的决定，再检查规划和项目指引是否便于复用。下面的入口也可用于培训时按情景查找规则。

| 优先级 | 要核对的行为 | 技能入口与验证 |
| --- | --- | --- |
| P1 · 执行范围 | 单个 task 沿已确认的验收入口修改和验证。整份 plan 将文件归属、验收面、测试和 Git 范围交给子 agent，主 agent 决定阶段放行。 | [单项实现](../skills/coding-workflow/references/development.md#tdd-and-implement) · [整份 plan](../skills/coding-workflow/references/implement-plan.md) · [可执行的 CLI 演练](../skills/coding-workflow/evals/plan_smoke.py) |
| P1 · 验收与续接 | 单测通过后仍需完成 plan 指定的真实页面验收。中途交接保留待验项；完整阶段提交可作为接续点。只要求 handoff 时，写完交接即交回控制。 | [验收证据](../skills/coding-workflow/references/verification.md#test-tiers) · [交接与恢复](../skills/coding-workflow/references/implement-plan.md#resume-in-a-new-session) |
| P1 · 需求与计划 | 需要阶段验收就拆 plan，即使一个会话能做完。计划及其 task 中的行为验收均能追溯到已确认的决定。待确认的交互通过可操作原型解决，spec 由开发者确认。 | [路由](../skills/coding-workflow/SKILL.md#auto) · [需求澄清](../skills/coding-workflow/references/development.md#repeat-and-grill) · [spec 和 plan](../skills/coding-workflow/references/planning.md) |
| P1 · 审查与交付 | 独立 reviewer 复查修复；另开会话可直接修复明确问题；其他模型的意见逐条与 spec 核对。PR 包含改动和验证证据，合并和部署由开发者分别授权。 | [审查与 PR](../skills/coding-workflow/references/development.md#review-pr-and-unslop) |
| P2 · 项目知识 | setup 和 retro 都保持根指引简短。项目规则、历史经验和决策按需链接，重复且可复现的问题进入验证，跨项目经验再进入 vibe-skills。 | [setup](../skills/coding-workflow/references/setup.md) · [项目指引](../skills/coding-workflow/references/portable-agent-guide.md#maintain-these-instructions) |

[情景用例](../skills/coding-workflow/evals/evals.json)记录预期判断。复核时要检查生成的文件、实际工作区和验收结果；用例定义本身只说明要测什么。
