# Vibe Skills

我的个人 skill 集合。核心是 `$vibe` 编码工作流：用一个入口完成项目配置、需求讨论、实现、验证和代码审查。小改动直接做；复杂需求先确认 spec，需要分阶段验收或跨会话时再拆 plan。

集合里另有独立安装的 `html-deck`。

## 技能一览

| 技能 | 用途 | 调用 |
| --- | --- | --- |
| `vibe` | 项目配置、需求澄清、spec / plan、实现、验证、review、PR 和文字整理。 | `$vibe` |
| `html-deck` | 制作讲解型 HTML 幻灯片，带讲者备注、讲者视图和可试讲示例。 | `$html-deck` |

下文以 `$vibe` 为主线；其余技能各有独立章节。

## 安装

任选一种方式安装。

### 插件

Codex：

```sh
codex plugin marketplace add Sakura4036/vibe-skills
codex plugin add vibe-skills@vibe-skills
```

Claude Code，在会话中运行：

```text
/plugin marketplace add Sakura4036/vibe-skills
/plugin install vibe-skills@vibe-skills
```

插件方式安装仓库内的全部技能。

### npx skills

```sh
npx skills add Sakura4036/vibe-skills --global --agent codex --skill vibe
```

`--skill` 换成 `html-deck` 可单独安装。安装到 `~/.agents/skills/`；其他客户端替换 `--agent`，Windows PowerShell 无法运行 `npx` 时使用 `npx.cmd`。从本地克隆安装时，可直接指向技能目录，例如 `npx skills add ./skills/html-deck --agent codex`。

## vibe

### 开始使用

在目标项目中打开 Agent 会话，直接说明目标。首次整理项目指引时可以先运行 `$vibe setup`。

```text
$vibe setup
$vibe 修复重试后旧响应覆盖已完成状态的问题，先别提交。
```

下文用 Codex 的 `$vibe` 举例。Claude Code 插件使用 `/vibe-skills:vibe`；通过 `npx skills` 安装到 Claude Code 时使用 `/vibe`。

### 按目标工作

先理解问题，让设计减少误用。每一步都能单独验证，只用当前有效的证据判断完成。开发中出现实际阻力时，留下一个能让下一次更顺利的改进建议。

直接说目标和限制即可。[`auto` 的执行流程](skills/vibe/references/playbooks.md)按任务风险与未决问题选择下一步。改一个翻译可以直接改完验证。修复重试乱序会先复现，再检查状态由谁控制，最后重放原场景。若“取消”既可能指收到请求，也可能指执行已停止，先用迟到结果这样的[边界案例](skills/vibe/references/domain-modeling.md)厘清两者，再决定接口和测试。

日常设计优先从架构、类型、自动化检查、行为测试到文字指引选择最有效的[约束](skills/vibe/references/constraints.md)。按需组合，无须填写五项表格。小改动用一句实际观察交代结果即可，例如“补丁后的 CLI 不带参数运行，标准输出为 0 字节，符合预期”。分阶段工作复用原验收行或现有证据链接。

### 让主 agent 负责派工和验收

所有命令都会判断是否适合派工。比如 `implement` 的一份 spec 涉及多个模块，或 `no-prose` 需要分头核查多个目录，主 agent 会在分工收益大于协调成本时自动安排多个子 agent。开始后发现范围变大，也会重新判断。局部小改动通常直接完成。

想明确指定时，在请求里加上 `with subagent`、`with subagents`、`by subagent` 或 `by subagents`。四种写法效果相同，单数也表示安排多个子 agent。

```text
$vibe implement 按 spec.md 实现导出功能，补回归测试，不提交。with subagents
$vibe no-prose by subagent 精简根目录和各模块的 AGENTS.md，保留审批要求。
$vibe no-prose audit 只列出可以删除的内容和依据。by subagents
```

已经在做的任务，直接发 `$vibe subagent` 即可切换。主 agent 沿用已有改动、有效的验证结果和正在进行的分工，把剩余工作派出去。当前任务不明确时才询问。切换只对本次任务生效。也可以直接写 `$vibe subagent 按 spec.md 实现导出` 来指定新目标。

自动派工受客户端权限限制。若客户端要求用户明确授权，请使用上述修饰词或 `$vibe subagent`。客户端不支持子 agent 时，沿用各命令的本地处理方式，缺少独立审查者时会注明。

主 agent 负责调整分工、检查证据、安排返修和验收。子 agent 可并行查不同调用链、改不同文件，涉及同一文件的修改依次进行。只读、提交和发布限制照旧。

### 命令

需要控制某一步时可以直接指定命令。

| 命令 | 用途 |
| --- | --- |
| `$vibe setup` | 从项目代码、配置和 CI 提取命令与约定，补齐项目指引及默认保存方式。 |
| `$vibe subagent` | 将当前任务剩余工作交给多个子 agent，主 agent 负责监督和验收。 |
| `$vibe repeat` | 复述目标、约束和成功示例，等你确认。 |
| `$vibe reframe` | 从原始描述和代码中辨别问题，用有出处的专业术语和相邻领域的经验重写需求。仅显式调用。 |
| `$vibe grill` | 结合代码逐项讨论需求中的未决问题。 |
| `$vibe to-spec` | 将谈定的需求保存为本地文件或 tracker 规格，支持本次覆盖。 |
| `$vibe to-tickets` | 将讨论、规格或已有计划拆成可独立验收的工单，标明依赖，确认后按要求保存。 |
| `$vibe to-plan` | 从已确认的 spec 拆出分阶段任务，支持独立选择保存位置并初始化进度。 |
| `$vibe implement` | 实现单个 task、一份 spec，或执行、续接整份 plan。 |
| `$vibe tdd` | 按测试先失败、再通过的顺序实现行为。 |
| `$vibe sharpen` | 诊断已有代码：从提交历史和调用点找出浅模块和泄漏的 seam，出一份带证据和 oracle 的深化候选报告，选中的候选交给 `architect`。想得更深，不扩大范围。 |
| `$vibe architect` | 写代码前设计深模块：追踪涉及的模块、调用方和状态 owner，草拟至少两种 interface 形状并比较，把选定的 interface、seam、adapter 和测试方案写成 spec。实现中需要改已确认的 interface 时回到这里。 |
| `$vibe diagnose` | 先建立可复现的失败信号，再定位并修复难缠的 bug、偶发失败或性能回退。 |
| `$vibe create-verification` | 建立项目的 `verify-*` 技能，记录启动、操作、预期结果和证据。 |
| `$vibe maintain-verification` | 对照当前代码实跑验证流程，更新受影响的步骤和辅助脚本。 |
| `$vibe verify` | 用项目的 `verify-*` 技能或测试命令验证改动，逐项记录 PASS / FAIL / BLOCKED。 |
| `$vibe review` | 对照规格和项目规范审查改动，报告问题与验证情况。 |
| `$vibe pr` | 根据实际 diff 和验证结果准备 PR 标题与正文，按授权发布。 |
| `$vibe handoff` | 写交接文档，返回路径，供新会话续接。 |
| `$vibe retro` | 复盘会话，按影响列出项目导航、工具、检查和信息获取方面的改进建议。 |
| `$vibe correct` | 从历史记录归纳反复发生的错误，落实约束并用旧错误验证。 |
| `$vibe no-comments` | 清理过期、重复或误导性的代码注释。仅显式调用。 |
| `$vibe no-prose` | 清理冗余 Agent 指令，将有效规则落实为约束，仅对价值存疑的指令按需盲评。仅显式调用。 |
| `$vibe unslop` | 精简文字，保留原意、术语和引用。 |
| `$vibe moonshot` | 不带目标时，先从项目中找出值得挑战的问题供你选择。给出目标时，实测基线，尝试突破并验证结果。 |
| `$vibe auto` | 根据任务选择流程。省略命令时默认使用。 |

### 把想法说准确

```text
$vibe reframe 看一下 worker.py，同一条消息有时会让用户收到两封邮件。我该怎么描述这个问题？
```

它会先说明怎样区分重复投递和重复发送，再按对实现的影响介绍术语，逐条核对出处。最后给出一段可直接交给 Agent 的需求，把尚未决定的取舍单独列出。

### 复盘、预防重复错误与精简指令

```text
$vibe retro 刚才为什么花了这么久才找到测试入口？
$vibe correct 新命令已经两次忘记加到 --help，保留现有输出格式
$vibe no-comments audit src/
$vibe no-comments .
$vibe no-prose 精简 AGENTS.md 和 .cursor/rules/
$vibe no-prose audit 只看 AGENTS.md 和项目内的 skills
$vibe no-prose eval 比较三组指令对实际任务的影响
```

- `retro` 默认只给建议。发现重复错误时会列出证据，供 `correct` 使用。
- `correct` 不带参数时从仓库历史查找重复问题，指定问题时只处理该类。优先从架构上消除错误路径，再考虑类型、自动化检查、行为测试，最后才用文字说明需要判断的事项。比如从命令注册表生成帮助文本，随后重放旧的漏登案例。
- `no-comments` 默认清理当前分支和工作区的改动。指定路径可清理整个文件或目录，`.` 代表整个项目。加 `audit` 只看建议。保留许可证、公开 API 契约、工具指令和有依据的外部限制。发现注释掩盖的代码问题时，按授权范围处理。
- `no-prose` 默认会修改项目。核实后直接删除重复实现的描述、过期说明、空泛常识和无实际用途的流程。仍有效的规则先验证自动约束再删，必要的业务决策、外部限制和审批要求精简保留。`audit` 只读，`eval` 在隔离副本中评估或复核已有记录。完整盲评每个任务需要三组各三次独立运行、可核对的上下文记录和另一家模型提供商的独立评分。盲评条件不足时保留存疑指令，其他清理照常完成。

复盘时可以带上前一次的观察，例如上次花了多久才找到正确的检查命令。Agent 会用同一问题核对改进效果，再建议是否修订项目指引、维护验证步骤或治理重复错误。后续操作遵循你的授权范围。

### 挑战目标

```text
$vibe moonshot 把安装包检查耗时降到十分之一，保持 CLI 输出和错误检测能力
```

### 什么时候用 tickets，什么时候用 plan

- 需要独立分派的工作时选 [to-tickets](skills/vibe/references/tickets.md)。可以从已讨论的目标直接拆分，先看每张工单交付的行为和依赖，确认后按要求写入本地文件或 tracker。
- 需要控制阶段顺序、组合验收、跨会话恢复或整体审查时选 [to-plan](skills/vibe/references/planning.md#to-plan)。它能直接拆任务，也能采用已有工单。已有工单保留 ID 和进度归属，阶段索引通过链接引用。反过来给已有计划补工单时也只补缺项。
- 小而明确的改动直接实现，两者都可以省略。

```text
$vibe to-tickets 按上面确认的导出需求拆工单，只给我草案
$vibe to-tickets 同意这份拆分，保存到本地
$vibe to-plan 沿用这批工单，按单个导出、批量导出分两阶段验收
$vibe implement 只做第一张工单，不提交
```

### 执行或续接 plan

`setup` 沿用项目已记录的保存约定；未配置时询问本地文件或 tracker，并将选择写入项目指引。每次 `to-spec`、`to-tickets`、`to-plan` 都能覆盖：本次指定位置优先，其次沿用已有文档或当前功能的选择，再用项目默认。单次覆盖不改项目默认，也不迁移已有文档。

```text
$vibe to-spec 将这次规格保存到项目 issue tracker
$vibe to-plan 规格引用上面的 issue，这次计划保存在本地
```

新建本地功能默认聚合在 `docs/vibe/features/<feature-id>/`，spec、计划总索引、阶段索引和 task 放在一起；已有项目目录继续沿用。Tracker 模式使用规格 issue、计划总览及独立任务 issue。每份内容和状态只有一个权威位置，其他位置保存链接。[选择规则与示例](skills/vibe/references/planning-storage.md)

把路径换成自己的计划索引：

```text
$vibe implement 按整个 plan 执行 docs/vibe/features/2026-11-28-filter/00-index.md
```

主 Agent 按阶段派工、验收，默认在全部阶段通过后安排独立 review，指定终点时按要求停止。默认使用当前工作区；无依赖且改动文件不重叠的 task 可并行。无可用实现子 agent 时可在授权范围内串行实现，独立审查仍需新的审查者。

本地执行和交付到 PR 采用相同的[修复规则](skills/vibe/references/recovery.md)。实现范围内的明确缺陷会修复并重验。需要额外时间和运行成本时可指定尝试次数、预算或“失败即停”。连续两次修复依赖同一个失败假设时，先验证该假设。没有新证据、权限不足或需要改变已确认行为时暂停受影响的工作。只核验、只审查和只交接均不授权修复。

主 agent 持续更新任务、阶段验收和 review 进度。任务 done 不代表阶段 accepted；阶段通过后仍需独立 review。本地总索引记录阶段和 review，阶段索引记录任务及验收项（采用已有工单时指向原进度位置）；tracker 总览记录阶段和 review，各 task issue 记录自己的进度。实现子 agent 返回结果，由主 agent 更新公共记录。[进度规则](skills/vibe/references/progress.md)

换会话后继续用 `implement`，提供索引路径或 tracker URL。先读当前进度，再核对工作区和证据；handoff 保留未提交改动、授权和待观察项。只有旧计划缺少当前进度时，才通过详细提交和 handoff 重建有证据支持的状态。

要交付 PR，明确写出终点和目标分支：

```text
$vibe implement 按 plan 执行到 PR：docs/vibe/features/2026-11-28-filter/00-index.md，目标分支 main。
```

这条指令授权本次计划的提交、推送和创建或更新 PR。agent 在授权内修复明确缺陷并重验，完成独立复验后，核对远端 PR、当前 head 和适用 CI，再交给你审查。需求变更、合并和部署由你决定。

[查看工作流对照结果与局限](docs/vibe/workflow-trial.md)

## html-deck

要为第一次接触主题的听众做分享或科普，可以单独使用 `$html-deck`。它生成可用方向键放映的 HTML 幻灯片，带讲者备注、讲者视图和一套可以试讲的 12 页示例。

```sh
npx skills add Sakura4036/vibe-skills --agent codex --skill html-deck
```

从本地克隆安装时运行 `npx skills add ./skills/html-deck --agent codex`。[制作流程与示例入口](skills/html-deck/SKILL.md)

## Reference

设计参考 Matt Pocock 的工程 skills、Lauren Tan 的 pstack 和 Karpathy Guidelines。[第三方 Skills 来源与版本](docs/third-party-skills.md)按各 skill 记录来源仓库、完整 commit 和参考内容。

独有能力直接复用来源技能；相同或相近能力以 Matt 为基础，按需补充 pstack 的方法。涉及本地 plan、共享工作区、阶段验收和交付授权时，以本项目已确认的 vibe 工作流为准。[来源与采用记录](docs/third-party-skills.md#vibe)说明来源选择和必要适配，仓库以 [MIT](LICENSE) 授权。

`skills/` 下每个技能目录都是完整安装单元，运行时无需安装这些参考仓库。目标项目提供自己的代码、测试工具、凭据和环境。
