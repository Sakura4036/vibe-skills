# Vibe 技能采用记录

2026-11-28，按用户确认的来源优先级维护本包：某一参考仓库独有的能力直接复用其技能和必要资源；相同或相近能力以 Matt 为基础，吸收 pstack 中具体有用的补充。独有是指本包提供的工作流能力，无须把参考仓库的全部技能加入命令表。

直接复用保留原方法和完成条件，只适配宿主、包内路径及 vibe 已确认的流程。相近能力保留主来源的方法，避免压成两者各取几句的概述。版本与许可见[第三方来源记录](../third-party-skills.md)。

| 命令或内部流程 | 基础来源 | 保留的方法、补充与必要适配 |
| --- | --- | --- |
| `setup` | Matt `setup-matt-pocock-skills` | 从仓库发现配置，保留既有指引、术语和 ADR。适配为短根指引与项目默认保存方式；外部 tracker 配置按请求执行。保留本包的项目命令与验证入口发现。 |
| `repeat` | pstack `in-your-own-words`，独有 | 复用原文复述要求；补充 vibe 的约束、成功示例和等待确认。 |
| `grill` | Matt `grilling` / `grill-with-docs` | 恢复 design tree、frontier、分轮提问与确认。事实由 agent 查证，独立查证可委派；本包使用已有术语和决策记录，结论进入本地 spec。 |
| 交互或逻辑原型 | Matt `prototype` 及 `UI.md`、`LOGIC.md` | 随包保留两个分支的完整方法。适配为确认 spec 后再实现；用本地路径保存问题和结论，归档分支遵守已有 Git 授权。 |
| `to-spec` | Matt `to-spec` | 恢复 problem、solution、stories、implementation/testing decisions、out-of-scope 结构。支持项目默认本地 / tracker，每次可覆盖；保存草稿不替代用户确认，记录确认版本。 |
| `to-plan` | Matt `to-tickets` | 保留 dependency graph、行为切片、宽重构例外及本地 / tracker 载体。适配分阶段验收、预计文件、项目默认与单次覆盖；初始化唯一权威的任务、阶段验收和 review 进度。 |
| `tdd` | Matt `tdd` 及 `tests.md`、`mocking.md` | 保留公共 seam、red/green、逐个行为、反例和外部边界替身。已有确认不重问；从 pstack 验证原则补充持久化独立读回，避免把存储补证一概视为反模式。测试规模服从项目规则。 |
| 单项 `implement` | Matt `implement` | 保留任务定位、约定 seam、定向测试、类型检查及完成后 review。适配为按实际风险使用 TDD、按授权提交和运行完整套件。 |
| 整份 plan / 执行到 PR | Matt `implement-spec` 的依赖调度为参考，vibe 工作流为执行规则 | 当前工作区、写集冲突串行、阶段放行、独立 review、候选 SHA、PR 回读、当前 CI 与恢复。覆盖 Matt 默认每票 worktree、merger 和提前 draft PR 的流程。 |
| `review` | Matt `code-review` | 恢复 Standards / Spec 独立子 agent、完整 smell baseline 和分轴结论。适配本地 spec、plan 比较点及未提交文件；补充调用链、影响范围、具体触发条件和 pstack 式真实入口复验。 |
| `pr` | Matt `pr` | 保留 Summary / Evidence / Merge Danger 和可视化选择，保留 Dex Horthy / Humanlayer 原署名。优先遵循项目模板，并接入 vibe 的交付授权、候选 SHA 与当前 CI。 |
| `create-verification` | pstack `create-verification-skill`，独有 | 复用完整发现、launch、doctor、drive、evidence、cleanup、feature map 和实跑交付要求；随包带原示例。适配 Codex/Claude 项目路径，保留本包 L1–L4 与关键断言故障对照。 |
| `maintain-verification` | pstack `maintain-verification-skill`，独有 | 保留源码检查、协调者串行 live pass、三项清理/证据约束、产品回归与脚本漂移区分。适配按请求限定范围、无子 agent 时直接读源码、仅按授权发 PR；受阻仍为 BLOCKED。 |
| `unslop` | pstack `unslop`，独有 | 保留原文规则及稳定编号；补充事实、术语、引用和代码原文保护。 |
| 疑难 bug | Matt `diagnosing-bugs` | 保留六阶段诊断和 human-loop 脚本，改为包内相对链接。沿用秘密脱敏、真实失败信号和回归要求。 |
| handoff / retro | Matt 同名技能 | handoff 引用原始材料、保护敏感信息；plan 交接放在计划目录，保留阶段和授权。retro 保留环境改进分类，包内说明写作规则，按需运行并沿用项目知识分层。 |

本次直接复用和改写以固定 Matt、pstack 快照为实际输入。所需原文例子和 helper 一并进入 `skills/vibe/`；原始许可文本与署名随包分发。`references/` 保存安装快照，不因包内适配而改写。未来更新时逐项检查源文件、补充和必要适配，优先保留上游方法及其完成条件。

保存方式与进度扩展的后续验证见[专项记录](planning-storage-verification.md)，覆盖项目默认、逐次覆盖、唯一进度归属、执行及跨会话恢复。下节记录此前来源复用调整时的验证范围。

## 来源复用调整的验证与边界

- 安装副本通过 skill-creator 的入口校验，100 个包内链接和锚点可解析。删除副本中的必需 TDD 示例后，包检查器能拒绝缺件，恢复后通过。
- PR 快照脚本的 4 项定向回归通过；human-loop helper 通过 Bash 语法检查。Humanlayer 参考目录与 CLI 实际安装内容的文件、摘要和执行权限一致。
- 独立执行者在 `tests/cases/` 的一次性 Pocket notes 项目中，仅使用打包副本创建并维护 `verify-pocket-notes`。正常创建后，新 CLI 进程读回标题与正文；隔离故障副本仍返回 Saved、仍可列出标题，但新进程读回正文失败。该故障被检查识别。维护重跑通过，清理后证据仍在；产品源码、用户已有 README 改动和 fixture 提交历史均保留。
- 独立源码审查未发现与第一、二阶段工作流冲突的可操作问题。新增的双轴 review、已确认 seam 的 TDD 情景已列入 eval 定义，尚未作为新 agent 场景逐项执行。

这次实跑覆盖 CLI 验证技能的创建、故障对照和维护。浏览器、真实托管 PR、CI 恢复及其他命令没有在本轮重新演练，既有演练记录不替代本次版本的完整验收。
