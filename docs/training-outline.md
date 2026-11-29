# 面向开发者的 AI Coding 培训大纲

讲稿按 [Vibe 版](vibe/README.md)和[开源版](open-source/README.md)分目录存放，通用的第一、三、四讲及备课资料放在 `shared/`。

**对象**　有日常开发、测试和代码审查经验，刚开始接触 AI coding 的开发者。

**形式**　120 分钟讲授。沿用大家熟悉的需求评审、任务拆分、实现、测试和 PR，讲清引入 agent 后，每一步开发者需要给它什么、可以委托什么、靠什么判断完成。四份讲稿各自从 00:00 计时。全场第 25、95、110 分钟换讲，第 120 分钟收束。短指令用于口述说明，资料链接和讲者速查表留作备查。

| 时间 | 主题 | 核心问题 |
| --- | --- | --- |
| 00:00–00:25 · 25 分钟 | 一、AI coding 基础知识 | 模型怎样借助开发环境读代码、改文件和跑测试？ |
| 00:25–01:35 · 70 分钟 | 二、常用开发流程和 skill **（重点）** | 接到需求后从哪一步开始？怎样把一个 task、一份 spec 或整份 plan 交给 agent？ |
| 01:35–01:50 · 15 分钟 | 三、其他常用 skills | 遇到解释、表达、UI 设计和架构沟通问题时，有哪些 skill 可用？ |
| 01:50–02:00 · 10 分钟 | 四、常用工具介绍 | 用什么管理开发环境、切换服务和查看用量？ |

## 一、AI coding 基础知识 · 25 分钟

本节配套材料：[25 分钟讲稿](shared/ai-coding-foundations.md) · [讲师资料页](shared/ai-coding-foundations-sources.md)

| 分钟 | 讲题 | 讲解要点 |
| --- | --- | --- |
| 8 | 从模型到 coding agent | 用“读代码 → 调工具 → 看运行结果 → 决定下一步”解释 agent loop 和 ReAct。用 model + harness 区分模型能力与宿主提供的运行时、上下文、工具、记忆、执行环境和可观察记录。引出 skill 的作用：把一类任务的做法写成 agent 可按需读取和执行的说明。 |
| 7 | 模型、订阅和开发环境怎么选 | 分开回答三个问题：任务需要什么能力，开发者从哪个客户端发起，费用按什么方式计算。结合 GPT、Claude、Gemini、DeepSeek、Qwen、Kimi 等模型，以及 Codex、Claude Code 等开发入口，讲代码理解、前后端实现和 UI 任务的选择依据。比较能力下限、速度、订阅额度和按量成本。 |
| 10 | 上下文与会话管理 | 解释一次请求中可能出现的系统指令、项目规则（AGENTS.md / CLAUDE.md）、记忆、skill 名称与描述、MCP 工具说明、对话和工具结果。讲清指令权限、信息来源和上下文占用是三个问题。说明如何给文档索引和相关路径，以及何时继续当前会话、压缩上下文（compact）、交接（handoff）或派独立上下文的子 agent。 |

## 二、常用开发流程和 skill · 70 分钟

本节有两份 70 分钟讲稿，同一时段任选一份。

- **个人工作流版**沿用下表，用 `$vibe implement` 讲普通实现和“按 plan 执行到 PR”。[讲稿](vibe/development-workflow.md) · [备课资料](vibe/development-workflow-sources.md)
- **开源版**用 Matt 的 `/implement` 带单票、用 `/implement-spec` 调度整份规格，再接 pstack 的项目验证和 PR 跟进。六段时长与下表一致。衔接第三讲时，复述和文字整理可直接举 pstack 的 `/in-your-own-words` 和 `/unslop`。[讲稿](open-source/open-source-development-workflow.md) · [备课资料](open-source/open-source-development-workflow-sources.md)

从一张需求单串起需求澄清、交互确认、spec、plan、实现、验证、review 和 PR。用 Matt Pocock 的 skills 讲清这条主线，用 pstack 引出按用户可观察的结果做验证，再用个人工作流说明如何取舍。下表为个人工作流版，指令取自自包含的 vibe-skills，统一入口是 `$vibe`。[技能入口](../skills/vibe/SKILL.md) · [第一阶段底稿](vibe/phase-one-development-workflow.md) · [第二阶段底稿](vibe/phase-two-development-workflow.md)

| 分钟 | 讲题 | 开发者需要掌握的判断与相关 skill |
| --- | --- | --- |
| 12 | 从哪里开始：直接改、grill，还是先写 spec | 范围明确的小改动、原因已定位的 bug，直接交给 agent 修改和验证。跨模块或行为边界不清时，用 `$vibe grill` 逐个谈定问题；只有交互拿不准才做可点击 UI 原型。用 `$vibe to-spec` 记录达成一致的行为，由开发者确认。 |
| 8 | 把已确认的 spec 交给 agent | 一次会话能完成且无需分阶段验收，直接 implement。需要分阶段验收或跨会话时才用 `$vibe to-plan`。本地 task 文件对应熟悉的 ticket，写清依赖、可能改动的文件、要交付的行为。计划阶段定好每阶段要证明什么，具体测法交给 agent。 |
| 15 | 第一阶段：普通 implement 怎样执行整份 plan | 同一个 `$vibe implement` 可以接 task、spec 或 plan。讲清整份 plan 下主 agent 的职责：按阶段派工，在当前工作区并行处理无依赖且写入不重叠的 task，汇总子 agent 的改动与测试，再逐项放行。阶段通过就继续，验收失败、受阻或需改 spec 时报告开发者。阶段中途靠 handoff 接手，只凭 plan 和 commits 接手则要有完整验收边界。 |
| 15 | 从“测试通过”到可信的验证 | 以团队熟悉的测试分层为起点，说明 agent 应提交哪些观察结果。本工作流用 L1 单元、L2 集成、L3 服务端到端、L4 真实浏览器；按待证明的行为选层。简述属性测试与差分测试各适合回答什么问题。用 `$vibe create-verification`、`$vibe maintain-verification` 讲项目级 verify skill 如何约定环境、数据、操作、预期和证据，以及怎样确认关键断言能检出故障。 |
| 8 | Review、交付和按需复盘 | 整份 plan 默认由独立 reviewer 审查，主 agent 派修、补测、交回复查。也可另开会话审，或将其他模型的审查意见交回实现 agent 核实。介绍 `$vibe review` 和用于准备 PR 正文的 `$vibe pr`。顺利交付即可结束；重复返工或漏验时，把可检查的教训补进验证，项目规则与决策记入 AGENTS.md 或 docs/agents/，跨项目经验再提炼为 skill。 |
| 12 | 第二阶段：明确授权“按 plan 执行到 PR” | 从已确认的 plan 和可独立复验的环境出发。主 agent 在授权内自动派修明确缺陷并重验，独立 reviewer 在候选提交上复验关键行为。提交、推送、创建或更新 PR 后，核对远端 head、审查证据与 CI。中断后找回已有 PR，从最新 head 继续。遇到需求变化、缺权限或反复失败且没有新线索时找开发者。开发者审 PR，分别决定合并和部署。 |

**两种 implement 的选择**（讲到整份 plan 时点明终点，第 58–70 分钟讲交付到 PR 的细节）

| 同一份已确认 plan 的两种指令 | 开发者交出去的工作 | 何时回到开发者手上 |
| --- | --- | --- |
| `$vibe implement 按整个 plan 执行 plan/00-index.md` | 分阶段调度、验收、独立 review 和审查问题修复。 | 阶段验收失败或受阻就带证据报告。最后独立 review 发现明确问题则派修并复查，交回审查结论。开发者可再指示提交、推送和开 PR。 |
| `$vibe implement 按 plan 执行到 PR，计划在 plan/00-index.md，目标分支 main。` | 在约定范围内逐阶段实现、自动修复和独立复验，直到交付可审查的 PR。 | 明确缺陷自动派修重验，环境阻塞先在授权内恢复。回读远端 PR，核对当前 head、独立复验和适用 CI，再交给开发者审查。 |

两种路径都由开发者决定 spec 变更、合并和部署。到 PR 的授权涵盖本次范围内的提交、推送、创建或更新 PR；若约定发布前确认仓库，仍停在该确认点。

## 三、其他常用 skills · 15 分钟

本节配套材料：[15 分钟讲稿](shared/other-skills.md) · [讲师备课资料](shared/other-skills-sources.md)

| 分钟 | 使用场景 | 讲解重点 |
| --- | --- | --- |
| 5 | 理解、复述与文字表达 | 用自己的话复述需求以暴露理解偏差，用 unslop 精简 PR 说明；当纯文字很难说清问题时，可用 answer-me-with-html 组织图文解释。 |
| 6 | UI 设计与规范 | 按产出来认识 taste、impeccable、refactoring-ui-skill：确定视觉方向、改善已有界面、把层级和间距等设计规则落实到代码。 |
| 4 | 架构沟通与技术分享 | 用 archify 讲解模块关系或改动路径，用 html-ppt-skill 组织面向团队的演示。 |

## 四、常用工具介绍 · 10 分钟

本节配套材料：[10 分钟讲稿](shared/developer-tools.md) · [讲师备课资料](shared/developer-tools-sources.md)

| 分钟 | 讲题 | 讲解重点 |
| --- | --- | --- |
| 6 | 多模型开发环境 | 围绕“在哪里工作、如何切换服务、请求如何路由”介绍 T3 Code、cc-switch、magpie。与第一部分的模型选择衔接，帮助听众按自己已有的客户端和服务判断是否需要这些工具。 |
| 4 | 用量与成本 | 介绍 CodexBar、token-monitor，说明订阅额度、重置时间和 token 消耗分别能回答哪些成本问题。 |

**备课索引**　原始提纲、参考仓库、团队分享 v6 及真实 PR 记录均可从交接文档查阅。模型与工具清单供讲者选材；具体套餐、价格、上下文阈值和宿主行为在编写对应讲义时按版本核实。[培训交接文档](training-handoff.md)
