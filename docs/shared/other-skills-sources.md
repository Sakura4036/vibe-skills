# 其他常用 skills｜讲师备课资料

配合[第三讲讲稿](other-skills.md)，按 5、6、4 分钟备课。2026 年 11 月 28 日核对，外部链接固定到原作者仓库的具体提交。项目内可直接查阅的入口是 [$vibe](../../skills/vibe/SKILL.md)。

## 理解、复述与文字表达 · 5 分钟

| 课堂问题 | 可以怎样讲 | 来源 |
| --- | --- | --- |
| “用户希望操作前确认，还是操作后撤销？” | pstack 的 `/in-your-own-words` 请助手用自己的话复述**用户的目标和要解决的问题**。本地 `$vibe repeat` 还要求复述约束、未决事项，给出可观察的成功例，并等用户确认。讲稿用“确认”和“撤销”说明：同一个“操作保护”需求，复述时才听得出 agent 对操作时机的理解。 | [pstack 的 in-your-own-words](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/in-your-own-words/SKILL.md) · [vibe 的 repeat 约定](../../skills/vibe/references/development.md#repeat-and-grill) |
| “刚才那段回复，能说人话吗？” | pstack 的 `/bro` 简化**助手自身的上一条回复**。若上一句是“前端状态与持久化状态不一致”，可以改成“页面显示已保存，重新打开后却看到了旧正文。” | [pstack 的 bro](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/bro/SKILL.md) |
| “这段 PR 说明能让评审者看懂吗？” | 给 `unslop` 一段原文和已有验证记录。可以删去“全面优化”一类泛称，保留原文的“只重试超时项”和“断网恢复尚未验证”。pstack 提供逐条写作规则，本地 `$vibe unslop` 特别要求保留作者的术语、语气、不确定性与引用。 | [pstack 的 unslop](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/unslop/SKILL.md) · [vibe 的 unslop 约定](../../skills/vibe/references/development.md#review-pr-and-unslop) |
| “请求超时后重试，可能发生什么？” | `answer-me-with-html` 适合把涉及多步的答案留作一页。可并排呈现客户端和服务端的事件顺序、重试结果与判断依据。模型写扩展 Markdown 草稿，随包的 `am` 工具负责渲染 HTML。 | [QingYunA 的技能入口与渲染步骤](https://github.com/QingYunA/answer-me-with-html/blob/4ad397361bcb59b0791b84783ed99ef91d4b2f07/skills/answer-me-with-html/SKILL.md) |

**讲者提示。** pstack 原仓库给上述三个技能都设置了 `disable-model-invocation: true`。讲命令时可沿用上游的 Cursor 写法；在 Claude Code 以插件安装时，原作者给出的规则会添加 `pstack:` 前缀，例如 `/pstack:in-your-own-words`。若听众问起“换会话怎么复述”，Matt Pocock 的 `handoff` 面向接手工作的下一个 agent，把会话要点写入临时目录，并引用已有 spec、plan 或 commit。[pstack 的宿主说明](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/README.md) · [Matt 的 handoff](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/productivity/handoff/SKILL.md)

## UI 设计与规范 · 6 分钟

讲稿分别用文档首页、设置页和账户表单说明三个入口。

| 输入和问法 | 技能如何处理、讲师看什么 | 来源 |
| --- | --- | --- |
| 官网需求：“首页怎样让开发者看懂这个工具能做什么？” | Leonxlnx 的仓库叫 `taste-skill`，技能登记名是 `design-taste-frontend`。它按业务类型组织页面内容、视觉素材、构图和动效。给出真实的产品截图和读者的首要任务，桌面与手机的首屏由此有了检查依据。这个版本的检查流程需要 Node 22+ 和 Chrome、Edge 或 Chromium。 | [taste-skill 的实际入口和运行条件](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md) |
| 已有设置页：“用户会在哪个选项上犹豫？” | 用 `impeccable critique` 评估行动层级与使用体验。若疑点变成窄屏布局或可访问性，选 `audit`；已确定设计、准备交付时，用 `polish` 收尾。Codex 的调用示例可以写成 `$impeccable critique 设置页的通知选项`。 | [pbakaus 的命令与用途](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/plugin/skills/impeccable/SKILL.md) · [宿主调用格式](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/README.md) |
| 现有组件：“两组字段看起来像一组，哪处样式负责分组？” | `refactoring-ui` 会先查已有组件、框架与样式变量。讲解时关注组内与组间应选哪些间距档位，以及调整应落在哪个公共组件。该技能是 edisonmbli 根据 Adam Wathan 与 Steve Schoger 的《Refactoring UI》独立整理的实现。 | [独立项目与原书署名](https://github.com/edisonmbli/refactoring-ui-skill/blob/6a699669ce391c7901ca74a9935bc3641eceb496/README.md) · [技能入口与规则](https://github.com/edisonmbli/refactoring-ui-skill/blob/6a699669ce391c7901ca74a9935bc3641eceb496/skills/refactoring-ui/SKILL.md) |

## 架构沟通与技术分享 · 4 分钟

| 要回答的问题 | 输入、产物和检查方法 | 来源 |
| --- | --- | --- |
| “导出请求入队后，由谁执行，状态回写到哪里？” | 给 `archify` 相关仓库和导出任务的起止点，用时序图说明请求返回与后台任务执行的先后关系。它可以从描述作图；讲现有系统时，上游流程要求固定代码版本，沿源码找调用和持久化依据，再生成可交互 HTML。可以用一个问题说明图是否可核对：“状态回写这条箭头能指回哪个代码入口？” | [tt-a1i 的技能入口与图型](https://github.com/tt-a1i/archify/blob/b42e7d7fd769f47159b5894609b25201b4ce6064/archify/SKILL.md) · [仓库图的取证规则](https://github.com/tt-a1i/archify/blob/b42e7d7fd769f47159b5894609b25201b4ce6064/archify/references/repository-authoring.md) |
| “下次技术分享，怎样让听众跟得上？” | `html-ppt-skill` 的技能名是 `html-ppt`，交付形态是静态 HTML/CSS/JS 演示稿。作者提供技术分享模板、键盘翻页和演讲者视图。讲稿用“开发组、八分钟、一次选型取舍”说明怎样交代听众、时间和内容依据。 | [lewislulu 的技能入口、模板与演讲者操作](https://github.com/lewislulu/html-ppt-skill/blob/fd1629067909ff55b36b905476de4e5f26062a1f/SKILL.md) |

讲者收束时可回到读者的使用方式：自己查答案，适合单页说明；追调用链，适合有源码依据的图；在固定时间里讲清一个取舍，适合按顺序翻页的分享。
