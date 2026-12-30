# 第三方 Skills 来源与版本

本页记录 `skills/vibe/` 的第三方来源。链接固定到完整 commit，便于回查原文；登记日期为 2026 年 11 月 28 日。安装和执行时无需这些仓库，也不会自动同步上游。本地归档副本见[参考资料索引](../references/README.md)。

## vibe

`skills/vibe/` 的工作流设计来源：

| 仓库与作者 | 参考 commit | 参考内容与本包对应文件 |
| --- | --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills)，Matt Pocock | [`bbadaa631c37af594e5a05c9cefacd9956136b18`](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18) | `ask-matt`、项目 setup、grill、spec、任务拆分、implement、TDD、架构诊断、深模块词汇、review、PR 和 handoff。对应 [sharpen](../skills/vibe/references/sharpen.md)、[architect](../skills/vibe/references/architect.md)、[setup](../skills/vibe/references/setup.md)、[planning](../skills/vibe/references/planning.md)、[development](../skills/vibe/references/development.md) 和 [implement-plan](../skills/vibe/references/implement-plan.md)。 |
| [cursor/plugins · pstack](https://github.com/cursor/plugins/tree/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack)，Lauren Tan（poteto） | [`b7b93c36be9bcc36a74db438e0fd385d660bc559`](https://github.com/cursor/plugins/commit/b7b93c36be9bcc36a74db438e0fd385d660bc559) | 从真实入口验证结果、创建和维护项目验证技能、复述需求、`sharpen` 的深化追问、`architect` 的设计流程、精简文字及会话恢复。对应 [verification](../skills/vibe/references/verification.md)、[architect](../skills/vibe/references/architect.md)、[development](../skills/vibe/references/development.md) 和 [pr-ci-resume](../skills/vibe/references/pr-ci-resume.md)。commit 属于 `cursor/plugins`，技能位于 `pstack/`。 |
| [humanlayer/skills · show-me](https://github.com/humanlayer/skills/tree/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/plugins/show-me)，Dex Horthy / Humanlayer | [`4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329`](https://github.com/humanlayer/skills/tree/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329) | Matt 的 `pr` 技能可视化说明的来源。保留该署名，下载此插件的 installable skill 用于回查；未新增独立 `$vibe` 命令。此快照不代表 Matt 原作者当时参考的版本。 |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)，Karpathy Guidelines 的技能整理项目 | [`2c606141936f1eeef17fa3043a72095b4765b9c2`](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) | [karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md) 中的先澄清假设、保持简单、限制改动范围和定义可验证目标。对应 [SKILL.md](../skills/vibe/SKILL.md) 和 [portable-agent-guide](../skills/vibe/references/portable-agent-guide.md)。该项目根据 Andrej Karpathy 的观察整理技能。 |
| [LearnPrompt/big-ask](https://github.com/LearnPrompt/big-ask)，LearnPrompt | [`ca178df849028aa056035e6794848b88c1786b05`](https://github.com/LearnPrompt/big-ask/tree/ca178df849028aa056035e6794848b88c1786b05) | [只读检查](../references/big-ask/big-ask/references/briefs.md)与[测试缓存案例](../references/big-ask/big-ask/SMOKE-TEST.md)。归档包含 `big-ask`，见 [MIT 许可](licenses/big-ask.txt)。 |

Matt 和 pstack 的版本沿用早期实现记录的固定引用。早期实现没有完整记录每次参考的上游版本，因此这两项表示可回查的参考基线，并非逐段导入记录。Karpathy Guidelines 的早期引用仅记录仓库和 `main` 路径，原始参考 commit 未记录；上表是本次通过远端 HEAD 解析并核对技能文件的参考快照，不代表历史导入版本。

按用户确认的来源优先级：某一参考仓库独有的能力直接复用其技能和必要资源；相同或相近能力以 Matt 为基础，吸收 pstack 中具体有用的补充。独有是指本包提供的工作流能力，无须把参考仓库的全部技能加入命令表。直接复用保留原方法和完成条件，只适配宿主、包内路径及 vibe 已确认的流程；相近能力保留主来源的方法，避免压成两者各取几句的概述。

| 命令或内部流程 | 基础来源 | 保留的方法、补充与必要适配 |
| --- | --- | --- |
| [多代理派工](../skills/vibe/SKILL.md#delegation) | 来自用户的执行偏好，沿用 vibe 的共享工作区和验收规则。各命令按工作量和可拆分程度自动判断，也可用 `with subagent(s)`、`by subagent(s)` 明确指定，或用 `$vibe subagent` 中途切换。写法不区分单复数，子 agent 数量由主 agent 决定，零碎收尾由主 agent 直接完成。未引入新上游。 |
| `setup` | Matt `setup-matt-pocock-skills` | 从仓库发现配置，保留既有指引、术语和 ADR。适配为短根指引与项目默认保存方式；外部 tracker 配置按请求执行。保留本包的项目命令与验证入口发现。 |
| `repeat` | pstack `in-your-own-words`，独有 | 复用原文复述要求；补充 vibe 的约束、成功示例和等待确认。 |
| [reframe](../skills/vibe/references/reframe.md) | pstack [reframe](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/reframe/SKILL.md)，独有 | 保留显式调用、原始材料辨析、按实现影响排序的 8–12 个术语、逐条核验出处、2–3 个相邻领域的类比与局限、遗漏和重写。适配为默认在对话中交付，分开已知约束与待定问题，来源不足时说明缺口。 |
| `grill` | Matt `grilling` / `grill-with-docs` | 恢复 design tree、frontier、分轮提问与确认。事实由 agent 查证，独立查证可委派；本包使用已有术语和决策记录，结论进入本地 spec。 |
| 交互或逻辑原型 | Matt `prototype` 及 `UI.md`、`LOGIC.md` | 随包保留两个分支的完整方法。适配为确认 spec 后再实现；用本地路径保存问题和结论，归档分支遵守已有 Git 授权。 |
| `to-spec` | Matt `to-spec` | 恢复 problem、solution、stories、implementation/testing decisions、out-of-scope 结构。支持项目默认本地 / tracker，每次可覆盖；保存草稿不替代用户确认，记录确认版本。 |
| `to-plan` | Matt `to-tickets` | 保留 dependency graph、行为切片、宽重构例外及本地 / tracker 载体。适配分阶段验收、预计文件、项目默认与单次覆盖；初始化唯一权威的任务、阶段验收和 review 进度。 |
| `tdd` | Matt `tdd` 及 `tests.md`、`mocking.md` | 保留公共 seam 定义、interface 形状存疑时引用 `codebase-design` 词汇（改为转到 `architect`）、red/green、逐个行为、反例和外部边界替身。已有确认不重问；从 pstack 验证原则补充持久化独立读回，避免把存储补证一概视为反模式。测试规模服从项目规则。 |
| 单项 `implement` | Matt `implement` | 保留任务定位、约定 seam、定向测试、类型检查及完成后 review。适配为按实际风险使用 TDD、按授权提交和运行完整套件。 |
| 整份 plan / 执行到 PR | Matt `implement-spec` 的依赖调度为参考，vibe 工作流为执行规则 | 当前工作区、写集冲突串行、阶段放行、独立 review（一次完整审查加一次修复复审，仍有重要问题交用户决定）、候选 SHA、PR 回读、当前 CI 与恢复。覆盖 Matt 默认每票 worktree、merger 和提前 draft PR 的流程。高风险模块可提前交叉检查，最终审查保留独立性。合并须明确授权并复核候选版本和门禁，合并后按授权核对工单。 |
| `review` | Matt `code-review` | 恢复 Standards / Spec 独立子 agent、完整 smell baseline 和分轴结论。适配本地 spec、plan 比较点及未提交文件；补充调用链、影响范围、具体触发条件和 pstack 式真实入口复验。借鉴 big-ask 对缓存写入的提醒，只读审查在包含本地改动的临时副本中运行可能写文件的检查。 |
| `pr` | Matt `pr` | 保留 Summary / Evidence / Merge Danger 和可视化选择，保留 Dex Horthy / Humanlayer 原署名。优先遵循项目模板，并接入 vibe 的交付授权、候选 SHA、当前 CI 及合并前后核对。 |
| `create-verification` | pstack `create-verification-skill`，独有 | 复用完整发现、launch、doctor、drive、evidence、cleanup、feature map 和实跑交付要求；随包带原示例。适配 Codex/Claude 项目路径，保留本包 L1–L4 与关键断言故障对照。 |
| `maintain-verification` | pstack `maintain-verification-skill`，独有 | 保留源码检查、协调者串行 live pass、三项清理/证据约束、产品回归与脚本漂移区分。适配按请求限定范围、无子 agent 时直接读源码、仅按授权发 PR；受阻仍为 BLOCKED。 |
| `unslop` | pstack `unslop`，独有 | 保留原文规则及稳定编号；补充事实、术语、引用和代码原文保护。 |
| `sharpen` | Matt `improve-codebase-architecture` 的诊断部分，词汇取自 Matt `codebase-design`，报告取自 `HTML-REPORT.md` | 保留热点优先的 scope、organic explore、deletion test、HTML before/after 报告、强度标记、ADR 冲突规则和否决候选时提议 ADR。从 pstack `sharpen` 补充“更深而非更大”的四问简报（顶级做法、最原始材料、方法与工具、外部 oracle），并要求每个候选附原始证据和 oracle。适配为只做诊断：不提 interface、不写 spec，依赖分类移到 `architect`，用户选中的候选卡片交给 `architect`。无子 agent 时自行探索。Mermaid CDN 固定到 `11.4.1`。 |
| `architect` | pstack `architect`（正向设计流程独有），词汇与方法取自 Matt `codebase-design` 及 `DEEPENING.md`、`DESIGN-IT-TWICE.md`，并承接 Matt `improve-codebase-architecture` 的设计后半段 | 流程骨架取自 pstack：写代码前追踪所有涉及的系统、草拟至少两种形状、按“每份状态一个 owner、每件事一种做法、调用方需知最少”挑选、反复出现变通写法就重新设计、实现期保持跟进。与 Matt 的 depth、locality、seam 位置、“一个 adapter 只是假想 seam”并列比较；依赖分类与 replace-don't-layer 测试策略取自 `DEEPENING.md`；能实验决定的选择先 spike 或原型，偏好类交给用户；glossary 维护取自 Matt。适配：要求行为已定（否则先 `grill`）；默认由当前 agent 写两种形状，大型或有争议的设计用包内 design-it-twice 替代 pstack `arena`；产出 vibe spec 而非代码；`implement` 需要改已确认 interface 或再次出现变通写法时回到本命令。`codebase-design.md` 作为共用词汇保持 Matt 原文。 |
| [blast-radius](../skills/vibe/references/blast-radius.md) | pstack [blast-radius](https://github.com/cursor/plugins/blob/b4dd22336193349fc85f21956cda8abb8e7ae0cb/pstack/skills/blast-radius/SKILL.md)，独有 | 保留五级证据、六个步骤、先找并证明安全所依赖的关键事实，以及交付结构。适配为只出报告、证明脚本放临时目录并使用隔离数据、要求脚本能够失败；默认范围含未提交文件，也可评估尚未实现的改动。`arena` 改为按 vibe 派工规则安排独立审查者，无子 agent 时从使用方出发再查一遍。`review` 在改动安全性取决于 diff 之外的事实时引用。 |
| 疑难 bug | Matt `diagnosing-bugs` | 保留六阶段诊断和 human-loop 脚本，改为包内相对链接。沿用秘密脱敏、真实失败信号和回归要求。 |
| handoff | Matt 同名技能 | 引用原始材料、保护敏感信息，plan 交接放在计划目录，保留阶段和授权。 |
| [retro](../skills/vibe/references/retro.md) | Matt [retro](https://github.com/mattpocock/skills/blob/8497ce434abe59d36dc159ef47d46b4f84912c4f/skills/engineering/retro/SKILL.md) | 保留会话原始证据、七类环境问题、按严重度排序和实施与审查的分工。默认只提建议，重复错误交给 `correct`。 |
| [correct](../skills/vibe/references/correct.md) | pstack [correct](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/correct/SKILL.md)，独有 | 保留历史归类、两次发生、已有规则失守、逐类修复、旧错回放与规则执行表。将类型与自动化检查拆开，形成共享的[五层约束](../skills/vibe/references/constraints.md)。允许指向已有规则表，接口设计、逐类提交和 CI 执行按 vibe 的确认与授权范围处理。 |
| [moonshot](../skills/vibe/references/moonshot.md) | Lauren Tan（poteto）的 X 提示词「your prompts should feel a little delusional」 | 沿用提速、删代码、历史 bug 属性测试和不变量证明四类挑战。补充无目标时的候选选择，以及优化、重设和消除工作三条路径。参考 pstack 的 `principle-attack-the-premise`、`principle-explain-the-number` 与 `benchmark-checklist` 核验瓶颈和实际工作量。 |
| [no-comments](../skills/vibe/references/no-comments.md) | pstack [no-comments](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/no-comments/SKILL.md) 和 [Comment Sicko](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/agents/comment-sicko.md)，独有 | 将审查规则合入包内，保留差异范围、例外举证、复核重试、根因修复和约束编码审批。无独立审查条件时在本地分轮执行。增加只读审计，按授权修改代码，先验证再移除影响正确性的抑制指令。 |
| [no-prose](../skills/vibe/references/no-prose.md) | Lauren Tan（poteto）的 X 提示词「Audit all unstructured agent-facing text」及 pstack [no-prose](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/no-prose/SKILL.md)，独有 | 沿用 pstack 的逐条分类、先落实约束再删规则及 [Eval playbook](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/eval.md) 的盲评控制。将 `principle-encode-lessons-in-structure` 与[盲评](../skills/vibe/references/no-prose-eval.md)放在包内。增加只读审计和单独评估。先判断规则是否仍有用途，直接清理已核实的冗余、过期描述、空泛建议和无效流程。将短文件例外扩展到任意范围，仅对价值存疑的指令按需盲评，保护产品文档和有效契约。 |

本次三个命令核对的上游版本为 Matt [`8497ce434abe59d36dc159ef47d46b4f84912c4f`](https://github.com/mattpocock/skills/commit/8497ce434abe59d36dc159ef47d46b4f84912c4f) 和 cursor/plugins [`c6a1d764ee9eb0308ee099e17c04e566c76128b9`](https://github.com/cursor/plugins/commit/c6a1d764ee9eb0308ee099e17c04e566c76128b9)。仓库内 `references/` 保留原安装快照。

以上两条 X 提示词由用户提供，原帖链接未提供。它们单独署名，未引入新仓库。

本次直接复用和改写以固定 Matt、pstack 快照为实际输入。所需原文例子和 helper 一并进入 `skills/vibe/`；`references/` 的安装快照不因包内适配而改写。

保存方式与进度扩展的后续验证见[专项记录](vibe/planning-storage-verification.md)，覆盖项目默认、逐次覆盖、唯一进度归属、执行及跨会话恢复。

### 工作流整合

本轮核对 Matt [`8497ce4`](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f84912c4f/skills) 与 pstack [`c6a1d76`](https://github.com/cursor/plugins/tree/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills)。以下更新覆盖上表相应早期流程，仓库内原始安装快照保持不变。

| 位置 | 方法与本包适配 |
| --- | --- |
| [自动选择流程](../skills/vibe/references/playbooks.md) | 以 Matt `ask-matt` 的开发主线、原型分支、故障入口和复盘为基础。吸收 pstack `poteto-mode` 按目标选流程、先固定重构行为、实测性能和从断点恢复的方法。小改动直接验证，执行范围由用户决定，不需要插件、特定模型、额外任务列表或自动发布。 |
| [to-tickets](../skills/vibe/references/tickets.md) | 复用 Matt `engineering/to-tickets` 的上下文调查、先行重构、纵向切片、宽重构例外、阻塞关系、拆分确认、逐票保存和就绪判断。沿用项目模板、标签与本包存储约定，既能单独使用，也能采用已有 plan 的任务或供后续 plan 引用。已确认且要求保存的拆分直接写入。 |
| [领域建模](../skills/vibe/references/domain-modeling.md) | Matt `domain-modeling`、`GLOSSARY-FORMAT.md`、`ADR-FORMAT.md` 与 `grill-with-docs`。保留多上下文、挑战歧义、场景反例、核对代码、释义与 ADR 选择标准，格式要点内联。借用 pstack `principle-model-the-domain` 将领域约束落实到唯一所有者。尊重只讨论与文档编辑边界。 |
| [约束](../skills/vibe/references/constraints.md)、[恢复](../skills/vibe/references/recovery.md)与[验收](../skills/vibe/references/verification.md) | 将 Matt 诊断、公共接口与行为测试和 pstack `principle-attack-the-premise`、`principle-prove-it-works`、`principle-encode-lessons-in-structure`、`principle-build-the-lever` 结合。五层约束用于日常设计和历史纠错。两种交付终点共享有界修复，现有记录承载实际观察。独立审查、阶段放行、修复和发布权限分别判断。 |
| [复盘](../skills/vibe/references/retro.md) | 从 Matt 的会话环境建议出发，把真实摩擦分别交给项目导航、验证维护、历史纠错或指令审计。按范围建议，下次以同一症状核实收益。 |

### 2026-12-23 上游核对

核对 Matt [`688f28b1fffc493a91d0d92f4a41ec1a8a853194`](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194) 与 cursor/plugins [`b4dd22336193349fc85f21956cda8abb8e7ae0cb`](https://github.com/cursor/plugins/tree/b4dd22336193349fc85f21956cda8abb8e7ae0cb/pstack)。pstack 自 `c6a1d76` 起无改动。`references/` 安装快照保持不变。

| 本包位置 | 采用的 Matt 修订与适配 |
| --- | --- |
| [tdd](../skills/vibe/references/tdd.md) | `tdd` 的 mock drift 反例，原文采用。 |
| [review](../skills/vibe/references/review.md) | `code-review` 取消两个子 agent 报告的 400 字上限。 |
| [handoff](../skills/vibe/references/handoff.md) | `handoff` 开头写明日期时间，提醒先核对现状。 |
| [grill](../skills/vibe/references/grill.md) | `grilling` 的结束条件加入“所有事实已查证”。 |
| [领域建模](../skills/vibe/references/domain-modeling.md) | `domain-modeling` 的泛称名词限定。决策变化时新写 ADR 并删除旧文件，仅在项目没有自己的替代惯例时使用。 |

### 2026-12-29 项目判断与决策追踪

本轮核对 Matt Pocock 的 [skills `558baad362af1352fb24c7998d758ba15ed8d581`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills) 和 Lauren Tan 的 [pstack `572c11662fb2a377c3704d21a73bd0ab1034459f`](https://github.com/cursor/plugins/tree/572c11662fb2a377c3704d21a73bd0ab1034459f/pstack/skills)。授权分别见 [MIT © 2026 Matt Pocock](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/LICENSE) 和 [MIT © 2026 Lauren Tan](https://github.com/cursor/plugins/blob/572c11662fb2a377c3704d21a73bd0ab1034459f/pstack/LICENSE)。没有引入新仓库，`references/` 仍保存原安装快照。

Lauren 在[新项目实践](https://x.com/poteto/status/2137630422595231887)中提出三项能力。下表区分原帖思路、上游已有技能和 Vibe 的实现。四项命令按需使用，沿用 Matt [关于 grilling 首轮的决定](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/.out-of-scope/grilling-pre-round-steps.md)，没有统一增加前置环节。

| 包内位置 | 来源、补充与适配 |
| --- | --- |
| [principles](../skills/vibe/references/principles.md) | 据 Lauren 的原则提议和 Matt 的 `domain-modeling`、[减少不必要判断](https://x.com/mattpocockuk/status/2122316570852487441)与 [ADR 实例](https://x.com/mattpocockuk/status/2124058139477594142)编写。用实际取舍和例外检查原则，区分候选与项目已确认的规则。能机械落实的部分沿用包内约束层次。 |
| [goals](../skills/vibe/references/goals.md) | 据 Lauren 的项目及子系统目标提议、Matt [对代理指标的提醒](https://x.com/mattpocockuk/status/2120103371335962979)与 `to-spec` 的行为描述编写。从 pstack `principle-explain-the-number`、`benchmark-checklist` 补充工作量及测量条件。保留基线缺口，检查局部指标改善是否损害用户结果。 |
| [research](../skills/vibe/references/research.md) | 以 Matt [research](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/research/SKILL.md) 的独立调查、一手材料和逐项出处为基础。结合 Lauren 的实证研究提议和 Matt [在真实难例上验证选型的方法](https://x.com/mattpocockuk/status/2122618527840354327)。从 pstack `poteto-mode/playbooks/` 的 `investigation.md`、`hillclimb.md`、[eval.md](https://github.com/cursor/plugins/blob/572c11662fb2a377c3704d21a73bd0ab1034459f/pstack/skills/poteto-mode/playbooks/eval.md) 与 `principle-attack-the-premise` 补充现状对照、反证和停止条件。按 Vibe 派工，默认聊天，按要求保存单份研究笔记，实验使用隔离副本。 |
| [wayfinder](../skills/vibe/references/wayfinder.md) | 独有流程取自 Matt [wayfinder](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/wayfinder/SKILL.md) 和 [setup-matt-pocock-skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/setup-matt-pocock-skills) 中 `issue-tracker-{local,github,gitlab}.md` 的地图操作。保留目的、广度优先、五区索引、四类票、先建后连、研究阻塞人工讨论、每会话至多一张非调研票及未决项清空条件。按 Vibe 约定保存、认领、回读和恢复，使用已有项目客户端或本地文件。去掉自动推送研究分支和依赖其他技能的步骤。 |
| [决策追踪](../skills/vibe/references/decisions.md) | 从 Matt [决策实验 #1622](https://github.com/mattpocock/skills/pull/1622) 的 [`decisions.md`，`6e4d39b9e546c4ab7fd0f1ffb6906f97707a45af`](https://github.com/mattpocock/skills/blob/6e4d39b9e546c4ab7fd0f1ffb6906f97707a45af/skills/engineering/setup-matt-pocock-skills/decisions.md) 借用对外可见的选择、替代方案、可逆性、决策者和替代关系。该版本为草案。Vibe 在已有 spec、ADR 或工单保留理由，计划、验收、审查和交接按需引用。沿用阶段验收和交付授权，不迁移到集中仓库，也不将沉默视为批准。 |

本轮更新上次记录的 ADR 默认做法。没有项目惯例时，保留旧依据并指向已确认的替代决定，供已有链接和跨会话追溯使用。项目自己的约定优先。

## vibe ask

2026-12-09 从 vibe 安装包移除 `ask` 命令。以下保留原实现的来源记录。

`skills/vibe/` 的 `ask` 命令取代此前独立的 `ask-claude` 与 `ask-codex`（2026-12-03 用户确认废弃并并入）。两份 helper 合并为 `scripts/ask_agent.py`，按 `--agent` 选择 Codex 或 Claude Code 后端；新增的 `implement` 与 `verify` 模式复用 vibe 自身的 [TDD](../skills/vibe/references/tdd.md)、[verification](../skills/vibe/references/verification.md) 与 [review](../skills/vibe/references/review.md)，没有新增第三方来源或改变参考快照。

| 上游与固定 commit | 参考内容 | 采用与适配 |
| --- | --- | --- |
| [inbarajaldrin/devdroid](https://github.com/inbarajaldrin/devdroid/tree/26a97560d68e98df5650bd28ac343c9c9ea4bb63) · `26a97560d68e98df5650bd28ac343c9c9ea4bb63` | `plugins/session-tools/skills/ask`，归档 `references/devdroid/ask/` | 会话与调用方法的主要来源。同任务同 session、文件 prompt、串行调用和本地 receipt；移除其他 provider、SSH、消息通信、managed daemon、全局发现与默认权限绕过。helper 依据两个 CLI 的官方接口重新实现。Apache-2.0。 |
| [hunvreus/skill-issue](https://github.com/hunvreus/skill-issue/tree/5d02207741cc3bb801298815ad6747f990b032fa) · `5d02207741cc3bb801298815ad6747f990b032fa` | `skills/second-opinion`，归档 `references/skill-issue/second-opinion/` | advice 补充方法：proposal → feedback → 核实后采纳或拒绝并解释；从一次咨询适配成有界多轮讨论。MIT。 |
| [Yeachan-Heo/oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex/tree/e3d08fe5572c26eb059ca45a42514052ebec2de5) · `e3d08fe5572c26eb059ca45a42514052ebec2de5` | `skills/ask`，归档 `references/oh-my-codex/ask/` | 仅调查比较，未采用内容；外部 wrapper 依赖和缺少明确 session 合同不符合本包目标。MIT。 |
| [trailofbits/skills](https://github.com/trailofbits/skills/tree/149d7b21f4067765b82e67029730b42d228ef4b4) · `149d7b21f4067765b82e67029730b42d228ef4b4` | `plugins/second-opinion/skills/second-opinion`，归档 `references/trailofbits-skills/second-opinion/` | 仅调查比较，未采用文本、schema 或实现；调用方向与会话要求不同。上游技能采用 CC-BY-SA-4.0。 |

本地 Matt、pstack 的已有技能不覆盖跨 CLI 委派，因此不作为底座。Codex 后端按 OpenAI 官方接口适配为 exec / JSONL / 显式 resume 并逐轮核对 sandbox；Claude Code 后端使用 `--safe-mode --restricted` 和按回合限定的工具。[设计约定](vibe/ask/design.md) · [Claude Code 接口调查](vibe/ask/claude-research.md) · [Codex 接口调查](vibe/ask/codex-research.md)

## 许可与维护

本页只记录来源与采用范围，不能替代上游许可条款；仓库以 [MIT](../LICENSE) 授权。

更新参考版本时，同时记录完整 SHA、具体文件、采用的内容及本包对应位置。未确认的历史版本继续标为未记录。
