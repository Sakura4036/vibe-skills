# 第三方 Skills 来源与版本

本页记录 vibe-skills 的设计来源，以及仓库课程中介绍的第三方技能。链接固定到完整 commit，便于回查原文。登记日期为 2026 年 11 月 28 日。

本地下载的技能副本见[第三方 skills 参考资料](../references/README.md)。

这些 commit 是参考资料的版本记录。`$vibe` 的工作步骤在本包内实现，安装和执行时无需安装或调用这些仓库，也不会自动同步上游。

## 工作流的设计来源

| 仓库与作者 | 参考 commit | 参考内容与本包对应文件 |
| --- | --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills)，Matt Pocock | [`bbadaa631c37af594e5a05c9cefacd9956136b18`](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18) | `ask-matt`、项目 setup、grill、spec、任务拆分、implement、TDD、review、PR 和 handoff。对应 [setup](../skills/vibe/references/setup.md)、[planning](../skills/vibe/references/planning.md)、[development](../skills/vibe/references/development.md) 和 [implement-plan](../skills/vibe/references/implement-plan.md)。 |
| [cursor/plugins · pstack](https://github.com/cursor/plugins/tree/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack)，Lauren Tan（poteto） | [`b7b93c36be9bcc36a74db438e0fd385d660bc559`](https://github.com/cursor/plugins/commit/b7b93c36be9bcc36a74db438e0fd385d660bc559) | 从真实入口验证结果、创建和维护项目验证技能、复述需求、精简文字及会话恢复。对应 [verification](../skills/vibe/references/verification.md)、[development](../skills/vibe/references/development.md) 和 [pr-ci-resume](../skills/vibe/references/pr-ci-resume.md)。commit 属于 `cursor/plugins`，技能位于 `pstack/`。 |
| [humanlayer/skills · show-me](https://github.com/humanlayer/skills/tree/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/plugins/show-me)，Dex Horthy / Humanlayer | [`4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329`](https://github.com/humanlayer/skills/tree/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329) | Matt 的 `pr` 技能原有署名指向 `show-me`。保留该署名，下载此插件的 installable skill 用于回查；未新增独立 `$vibe` 命令。此快照不代表 Matt 原作者当时参考的版本。 |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)，Karpathy Guidelines 的技能整理项目 | [`2c606141936f1eeef17fa3043a72095b4765b9c2`](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) | [karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md) 中的先澄清假设、保持简单、限制改动范围和定义可验证目标。对应 [SKILL.md](../skills/vibe/SKILL.md) 和 [portable-agent-guide](../skills/vibe/references/portable-agent-guide.md)。该项目根据 Andrej Karpathy 的观察整理技能。 |

Matt 和 pstack 的版本沿用本仓库既有备课资料中的固定引用。早期实现没有完整记录每次参考的上游版本，因此这两项表示可回查的参考基线，并非逐段导入记录。

Karpathy Guidelines 的早期引用仅记录仓库和 `main` 路径，原始参考 commit 未记录。上表是本次通过远端 HEAD 解析并核对技能文件的参考快照，不代表历史导入版本。

本项目将这些做法改为统一的 `$vibe` 入口、本地 spec 和分阶段 plan。整份 plan 默认共享当前工作区，按阶段验收；明确要求“执行到 PR”时，才按该流程的授权交付远端 PR。具体行为以本包规则为准。

后续按用户确认的保存与进度方案，恢复 Matt 的本地文件 / tracker 载体选择，增加项目默认、每次覆盖和已有文档归属继承。分阶段调度保留，任务、阶段验收和 review 状态由声明的索引或 tracker 字段维护；commits 与 handoff 用于追溯和恢复。具体适配见[采用记录](vibe/skill-adoption.md)。

2026-11-28 按用户确认的来源优先级调整：独有能力直接复用；相同或相近能力以 Matt 为基础，按需补充 pstack，并服从 vibe 已确认的工作流。[逐项采用记录](vibe/skill-adoption.md)列出具体技能、保留的方法和必要适配。本次改动以固定 Matt、pstack 快照为实际输入，历史版本不明的限制仅适用于更早实现。已核对两者及 Humanlayer 的 MIT 许可，原文许可和署名随 [安装包 NOTICE](../skills/vibe/NOTICE.md) 分发。

## 讲解型幻灯片的设计来源

`explainer-deck` 的模板和页面规则来自本地 `ai-sharing` 项目的 V7。核对版本为 `747ec3fcb6d80901348e960cb49cc57ff23d6abd`。第一、二章提供教学顺序和页面实例，`AGENTS.md` 与 `decks/v7/redesign/` 记录逐页修改后的版式、节奏、编辑器和讲者备注。安装包把其中的课程内容换成了独立的浏览器示例。[规则](../skills/explainer-deck/references/rules.md) · [示例页面](../skills/explainer-deck/assets/template/_parts/10-demo.html)

静态 HTML、键盘放映与讲者视图的设计另参考仓库已有的 `html-ppt` 快照。生成、运行和审查所需文件均随 `explainer-deck` 安装。[html-ppt 固定版本](https://github.com/lewislulu/html-ppt-skill/blob/fd1629067909ff55b36b905476de4e5f26062a1f/SKILL.md)

## 课程介绍的其他技能

以下版本来自本仓库的课程备课资料。这些技能供课程介绍和对照阅读，未打包为 `$vibe` 命令。

| 仓库 | 参考 commit | 课程中的用途 |
| --- | --- | --- |
| [QingYunA/answer-me-with-html](https://github.com/QingYunA/answer-me-with-html) | [`4ad397361bcb59b0791b84783ed99ef91d4b2f07`](https://github.com/QingYunA/answer-me-with-html/blob/4ad397361bcb59b0791b84783ed99ef91d4b2f07/skills/answer-me-with-html/SKILL.md) | 将解释组织为单页 HTML。 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | [`952435f63acece7d2fcb4b4d3c1786c1c43603e0`](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md) | 以 `design-taste-frontend` 建立页面视觉方向。 |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | [`2fc5e1459efbbf06d92c7306517c286bf12490cf`](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/plugin/skills/impeccable/SKILL.md) | 评估、审计和调整已有界面。 |
| [edisonmbli/refactoring-ui-skill](https://github.com/edisonmbli/refactoring-ui-skill) | [`6a699669ce391c7901ca74a9935bc3641eceb496`](https://github.com/edisonmbli/refactoring-ui-skill/blob/6a699669ce391c7901ca74a9935bc3641eceb496/skills/refactoring-ui/SKILL.md) | 将层级、间距和分组规则落实到组件。该技能是根据 Adam Wathan 与 Steve Schoger 的《Refactoring UI》整理的独立项目。 |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | [`b42e7d7fd769f47159b5894609b25201b4ce6064`](https://github.com/tt-a1i/archify/blob/b42e7d7fd769f47159b5894609b25201b4ce6064/archify/SKILL.md) | 生成可追溯源码依据的交互式架构图。 |
| [lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill) | [`fd1629067909ff55b36b905476de4e5f26062a1f`](https://github.com/lewislulu/html-ppt-skill/blob/fd1629067909ff55b36b905476de4e5f26062a1f/SKILL.md) | 用 `html-ppt` 编排 HTML 演示稿。 |

## 版本与归属记录

本页的 commit 固定参考内容，不能替代上游的许可证或授权条款。今后复制或改写第三方材料时，需核对所用版本的许可证，保留要求的署名及声明，并将所需归属说明随 `skills/vibe/` 一起分发。

更新参考版本时，同时记录完整 SHA、具体文件、采用的内容及本包对应位置。课程材料的版本记录与工作流的版本记录分别维护；未确认的历史版本继续标为未记录。
