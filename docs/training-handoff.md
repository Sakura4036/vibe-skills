# Vibe Coding 开发培训 · 会话交接

## 项目和接续点

两小时开发者课程已整理为四份讲稿和四份讲师资料。授课顺序与文档入口见[课程大纲](training-outline.md)。本页保留最初选题、两阶段个人工作流和真实 PR 演练记录，供后续修订时查阅。

当前规划流程已支持项目默认本地 / tracker、每次命令覆盖和唯一权威进度记录。执行与续接优先读取索引或 tracker 的任务、阶段验收和 review 状态，再用提交与 handoff 核对历史。下文早期本地演练描述保留为历史记录。[当前规划规则](../skills/vibe/references/planning.md) · [进度规则](../skills/vibe/references/progress.md)

此前面向产品、设计、开发、测试和运维的团队分享，以作者指定的同级仓库 `ai-sharing/02_演示文稿/v6/index.html` 为准。

## 最初提供的课程素材

以下保留选题、原始术语和资料入口。关于消息优先级、上下文阈值、产品能力、价格和套餐的说法属于备课笔记，形成讲义时按具体宿主、模型和版本核实。

- **认识 agent。** agent = model + harness；harness 可从 runtime、context、tools、memory、env、observability 六个角度介绍。讲 agent loop 与 ReAct loop。[最初提供的 harness 讨论](https://chatgpt.com/share/6b0ad6c5-e74c-83ee-b70e-99d19edccbad)
- **模型与开发工具。** GPT、Claude、Gemini、DeepSeek、Qwen、Kimi、HY4。按前端、后端、UI 设计、科研、写作、聊天比较。讨论价格、速度、能力和可用下限（原笔记称“斩杀线”），以及 Plus、Pro、Max、Ultra 和 token plan。开发环境候选有 Codex、Claude、Qoder、Zcode、Kimi Code、Trae、CodeBuddy。
- **上下文工程。** 原提纲按 system prompt、memory files、AGENTS.md / CLAUDE.md、skills 的 name / description、MCP tools、用户输入与历史 messages 展开。备课时区分消息权限、注入顺序和占用长度。保留原问题“200k–300k 的 smart zone 与之后的 dumb zone”，以实测或来源确定适用范围。演示项目文档索引、给出相关路径以及控制会话内容的方法。
- **会话选择。** continue 继续当前上下文；handoff 持久化已知事实、证据、未决事项和下一步；subagent 用独立上下文工作；compact 压缩当前会话，可指定保留重点。阶段中途可以带 handoff 切换；只靠 plan 和 commits 续接，要在已验收的完整阶段边界。
- **开发流程。** 需求澄清/grilling → UI 交互原型 → spec → plan/tickets → build/implement → test/verify → review → PR/merge → ship/deploy → 按需 retro 或改进架构。Matt Pocock 的技能主线与 Lauren Tan（poteto）的 pstack 是最初的学习对象。[AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) · [Matt Pocock skills](https://github.com/mattpocock/skills) · [pstack](https://github.com/cursor/plugins/tree/main/pstack)
- **测试与审查。** 端到端测试、属性测试、差分测试；L1–L4 分层；pstack verification skills；原笔记中的“codex dots 测试验证 PR”（名称与用法待核）；提交前运行测试的 Git hook；分目录的 REVIEW.md。[Claude 团队的 verification 文章](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) · [Claude Code review 自定义规则](https://code.claude.com/docs/en/code-review-customize)
- **其他示例 skills。** pstack 的 unslop、in-your-own-words，Matt 的 handoff；用 HTML 答疑、做演示稿；UI 设计规范与交互架构图。[answer-me-with-html](https://github.com/QingYunA/answer-me-with-html) · [html-ppt-skill](https://github.com/lewislulu/html-ppt-skill) · [taste-skill](https://github.com/Leonxlnx/taste-skill) · [impeccable](https://github.com/pbakaus/impeccable) · [refactoring-ui-skill](https://github.com/edisonmbli/refactoring-ui-skill) · [archify](https://github.com/tt-a1i/archify)
- **工具候选。** 原提纲将 magpie、cc-switch、T3 Code 列在 agent/token 路由一组，将 CodexBar、token-monitor 列在用量监控一组。[magpie](https://github.com/yetone/magpie) · [cc-switch](https://github.com/farion1231/cc-switch) · [T3 Code](https://github.com/pingdotgg/t3code) · [CodexBar](https://github.com/steipete/codexbar) · [token-monitor](https://github.com/Javis603/token-monitor)

## 改造后的 vibe-skills

仓库与插件名是 `vibe-skills`，技能入口是 `$vibe`。最初的版本组合调用外部技能；现行版本将工作流实现在 `skills/vibe/`，该目录可以单独安装。目标项目提供自己的构建命令、依赖、测试环境及凭据。通用工作流负责生成、维护和使用项目级 `verify-*`。[仓库约定](../AGENTS.md) · [安装与命令](../README.md) · [技能入口](../skills/vibe/SKILL.md)

1. **第一阶段，由开发者带 agent 交付。** 明确的小改动或已定位的 bug 直接改并验证。复杂需求先 grill，只有需要体验 UI 时做可点击原型。spec 经开发者确认后，单会话可完成就直接实现；需要分阶段验收或跨会话时才拆本地 plan 和 task，每个 task 是本地 ticket。普通 `$vibe implement` 接 task、spec 或整份 plan。整份 plan 由主 agent 分阶段派工，共享工作区，无依赖且写入不重叠才并行，共用测试状态时串行验收。阶段通过自行推进，失败、受阻或需改 spec 时找开发者。最后独立 review、派修、补测、复查，也支持另开会话或跨模型审查。反复返工、漏验或问题重复才 retro；短规则进 AGENTS.md，详细项目经验和决策进 docs/agents/，跨项目经验进 vibe-skills。[第一阶段底稿](vibe/phase-one-development-workflow.md)
2. **第二阶段，从已确认的 plan 到可审查 PR。** 明确说 `$vibe implement 按 plan 执行到 PR`，授权范围内的提交、推送与创建或更新 PR。开工前核对仓库、base、工作分支、验证和发布条件。明确缺陷自动派修并重验，BLOCKED 先尝试授权内恢复。独立 reviewer 在最终候选提交上复验；发布后回读 PR head、审查证据和 CI。中断后按来源与目标仓库及分支找回同一 PR，head 有变化时更新审查结论与受影响的验收。PR 交给开发者审查，合并和部署分别由开发者明确决定。[第二阶段底稿](vibe/phase-two-development-workflow.md)
3. **实证案例。** 真实浏览器曾看到 Saved，但重开仍读出旧正文。修复后，重开、新会话和磁盘值一致。私有演练 PR #1 从旧 head `d45be32` 恢复到 `bc49486`，独立 Chrome 复验及同一 head 的 GitHub Actions HTTP 回归通过。真实演练仓库放在根目录忽略的 `tests/cases/`。第二阶段底稿提交为 `5832e47`；P1 恢复与 CI 为 `0aacdf5`，P0 plan-to-PR 为 `02298f1`，自包含与 verify 重构为 `860ef47`。[私有演练 PR](https://github.com/Sakura4036/vibe-plan-to-pr-drill-20261128/pull/1) · [CI 作业](https://github.com/Sakura4036/vibe-plan-to-pr-drill-20261128/actions/runs/46166055989/job/141043709682)
