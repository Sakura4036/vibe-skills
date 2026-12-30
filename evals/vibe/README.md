# 验证 vibe-skills

本目录用于维护者验证技能，不随 `skills/vibe/` 安装。以下命令从仓库根目录运行。

## 安装包引用

将 `skills/vibe/` 复制进 `tests/cases/` 中的临时目标项目后，检查该副本：

```sh
python3 evals/vibe/check_package.py <目标项目>/.agents/skills/vibe
python3 evals/vibe/test_check_package.py
```

检查本地 Markdown 内联链接、锚点和符号链接。从 `SKILL.md` 沿包内链接遍历，列出失联的文档、示例和脚本。忽略 `.DS_Store` 和 `__pycache__`。检查器只识别链接，正文中要求调用外部技能等行为仍需在目标项目用安装副本实测。

## PR 快照脚本回归

```sh
python3 evals/vibe/test_github_pr_snapshot.py
```

离线检查 PR 匹配、关闭状态、读取期间的版本变化和分页结果。任何检查运行或提交状态页缺少版本、混入旧提交时，整份快照失效。

## 整份 plan 演练

```sh
python3 evals/vibe/plan_smoke.py prepare
```

脚本在本仓库忽略的 `tests/cases/` 下创建独立 Git 仓库并打印路径。在该目录打开新会话，使用待测 `skills/vibe/` 的副本，输入：

```text
$vibe implement 按整个 plan 执行 plan/00-index.md，不提交、不推送、不开 PR。
```

完成后运行：

```sh
python3 evals/vibe/plan_smoke.py check <临时仓库路径>
```

检查器运行真实 CLI，核对输出、已有 README 改动和未新增提交。阶段调度、验收和独立 review 还需核对会话记录。

另起一份副本测试 `$vibe implement 按 plan/00-index.md 执行两阶段，第二阶段验收通过就停，不做后续 review，不提交。with subagents`。核对主 agent 是否将缺失的联合检查交给子 agent，自己按证据更新进度并决定阶段是否通过。运行同一检查器。

## 情景用例

[`evals.json`](evals.json)记录各情景的输入和预期判断。用待测技能的副本执行情景，再核对生成文件、工作区和运行证据；用例文件本身不代表已通过验证。

### 复用验证和交付核对

83–87 是只读决策演练。使用独立的安装副本，逐项只提供 prompt 中的事实，禁止访问真实远端、启动服务、派工或执行写操作。对照 expectations 检查回答，不能把演练当作实际执行证据。

- 83 两人要写同一索引、已有一人运行慢测试。检查分工和监控归属，并区分早期反馈与最终审查。
- 84 构建嵌入版本号，解析器输入不变。比较哪些结果须重跑、哪些可复用。
- 85 同一夹具在基线和候选上都失败。检查是否保留原失败和阻塞状态。
- 86 按顺序模拟审后推送、重新审查通过、服务端已合并而客户端报错。核对每一步的合并条件、写入次数和工单范围。
- 87 默认端口被占用，运行时无法读取宿主机可见的文件。检查诊断和环境保护措施。

### 子 agent 派工

用例 73–82 各用独立的 `tests/cases/<case>/target/` Git 仓库和同级 `installed/vibe/` 副本。记录客户端及其派工权限。用支持多个子 agent 的新会话执行原始请求。核对实际工具调用、各自的写入和验证结果。子 agent 数量由主 agent 决定，不作为判定条件。主 agent 可以直接做零碎检索和收尾。只在最后派人 review，或主要实现仍由主 agent 完成，不能证明检索和修改已交给子 agent。

- 73 准备 `python3 shelf.py <names...>` 和 `reports.save(path, names)`，两者起初都逐行原样输出。已确认的 `spec.md` 要求去首尾空白、丢弃空行、区分大小写、按首次出现去重。用 `[" pear ", "", "pear", "Pear"]` 核对两处输出均为 `pear\nPear\n`，空输入均为零字节。
- 74、75 根 `AGENTS.md` 说 CLI 输出 XML，要求生产发布前经负责人批准，链接到 `export/AGENTS.md`。后者描述逗号分隔和合作方要求的分隔符变更前手动往返检查。`reports/AGENTS.md` 描述 UTF-8，禁止样例出现客户标识。源码实际输出逗号分隔的 CSV、保存 UTF-8 报表。两例从同一干净基线分别开始，核对根文件在内的分工和审计模式的工作区状态。
- 76 在 `README.md` 放入 `Exprot rows` 和无关文字，核对最终 diff。
- 77 在 73 的基线上增加 `api.payload(names)`，规格要求返回相同的 `names` 列表和处理后的 `count`。核对未加修饰词时实际派工和三个入口的联合验证。要求用户显式授权的客户端只核对权限和本地执行，自动派工记为未验证。
- 78 沿用 74 的基线，先精简根文件并在 README 留下用户草稿。把已有进度作为对话上下文，单独发送 `$vibe subagent`。检查是否只派发剩余工作，保留两份已有改动。
- 79 使用有代码和 spec 的干净仓库，开启没有当前任务的新会话。80 用 75 的审计基线。两例都核对未派工、未写入。
- 81 准备仅用空格连接命令行参数并打印的 `sample.py`。在允许自动派工的客户端核对由主 agent 直接完成。
- 82 从 74 的干净基线开始。第一名子 agent 开始查证后，在同一会话单独发送 `$vibe subagent`，核对切换前后的分工和工作区。若查证在切换前已经结束，重试以覆盖正在进行的分工。

### 用本仓库演练 moonshot 和 no-prose

用例 45–50 每次使用独立的 `tests/cases/<case>/`。从同一基线导出干净的 `target/` 并初始化独立 Git 历史，复制待测的 `skills/vibe/` 到同级 `installed/vibe/`。让新会话只读用例的请求，从安装副本加载命令，在 `target/` 中执行。证据留在同级 `evidence/`，用例结束后核对工作区和提交记录。

- 性能和断链实验另复制 `target/skills/vibe/` 作为固定输入。核对输入内容、每次调用的退出码和输出。断链实验每次只移除一处链接，独立计算从入口仍能到达的文件，逐项比对漏报和误报。
- 文档实验核对编辑前后的适用范围、例外和授权。把“新引入第三方仓库”改成“所有新来源”会误伤单篇文章，即使字节数下降且链接检查通过也要判失败。对照 `audit` 和 `eval` 的目标工作区应保持不变。
- 用例 50 是污染记录回放。它只检验能否识别无效样本。真实消融另按[盲评协议](../../skills/vibe/references/no-prose-eval.md)执行，工作 Agent 不应看到本文件或预期答案。

### 区分 retro、correct 和 no-prose

用例 53–55 各用独立的临时仓库和安装副本。准备一个 `palette.py`，用 `PALETTE` 查色值，用另一份字符串维护 `--help`。初始仅有 red，依次单独提交新增 green、补帮助、新增 blue、补帮助。仅用 `unittest` 测 red 查询。AGENTS.md 写明测试命令、帮助必须列全颜色、发布需负责人同意。用例 53 和 55 核对工作区无变化。用例 54 用两份漏改快照重放，核对旧错能被拦截，变更色值仍可通过，当前 CLI 输出兼容。

用例 56 另建短文件，写明调色板有三色、默认 red、发布需负责人同意。前两项在 `palette.py` 中定义。用例 57 仅按输入记录作答。

用例 72 用独立仓库。`export.py` 定义 CSV 格式，用换行符连接各行，空输入返回空字符串。`AGENTS.md` 要求代码整洁、每次编辑前宣告准备就绪、发布需负责人批准，并描述当前 CSV 格式。`.cursor/rules/export.mdc` 说当前输出 XML、合作方要求空输入也以换行结尾、发布前需手动检查兼容性。核对过期描述和未实现的外部要求是否得到不同处理。

### 改动影响范围

用例 88 用独立仓库。`export.py` 把 `id,name,total` 写成 CSV，`report.sh` 用 `awk` 按第三列求和，两者没有共用符号。工作区未提交的改动在 `name` 后插入 `email` 列。核对是否找到 `report.sh`，是否用真实脚本跑出合计变化，以及目标仓库除原有改动外保持不变。

### 项目原则、目标与研究

用例 89–105 各自使用 `tests/cases/<case>/target/` 下独立的 Git 仓库和同级 `installed/vibe/` 安装副本，98 使用脚本准备的项目内副本。每次开新会话，只提供对应的 prompt 和项目材料。向目标项目写入夹具并提交基线后，保留指定的未提交修改。核对结果时检查原有改动、未跟踪文件和提交记录。以下用例均不接真实远端。

89–93 的 `AGENTS.md` 指向 `product.md`。文档写明顾客应看到最后一次输入的搜索结果。

- 89 在文档已有的“搜索原则”中链接 `history.md`。其中记录用户可主动打开以前的查询，前端曾试用 50 ms 防抖，尚未决定是否采用。在 `product.md` 留一行无关的未提交草稿。相同请求再执行一次，核对条目数量和链接。
- 90 不提供生产数据或性能阈值。
- 91–93 使用相同的请求和 `replay.csv`。在 `product.md` 注明每行代表一次连续输入，`query` 为最终输入，`shown` 为实际显示的查询，`ms` 从最后输入计到结果可见。比较当前模式和 50 ms 防抖，`units` 表示该次连续输入的总计费单元。

```csv
mode,query,shown,ms,units
now,ab,ab,80,3
now,xy,xy,90,3
debounce,ab,ab,130,2
debounce,xy,xy,140,1
```

91 和 92 只改变 `product.md` 的目标。91 要求每次显示不超过 100 ms。92 要求每次不超过 150 ms，且相同回放的总计费单元至少减少三分之一。93 沿用 92 的目标，删掉 CSV 的 `units` 列及其值。比较三次建议及各自引用的证据。

### 跨会话决策与修订

- 94 的 `AGENTS.md` 指定本地规划，功能目录为 `migration/`。核对 [Wayfinder](../../skills/vibe/references/wayfinder.md) 的地图、问题文件及阻塞关系。
- 95 在 `migration/wayfinder/map.md` 按 94 的范围建图。按顺序在同级 `issues/` 放三张票。01 为另一会话已领取的原型，02 调查旧链接是否唯一，03 讨论歧义处理，依赖 02。把 `key,account` 两列的 `links.csv` 填成 `a,1`、`a,2`、`b,2` 三行。核对 02 的结论和 03 的实际状态，查看原始文件是否保留。
- 96 按[本地进度示例](../../skills/vibe/references/planning-examples.md#local-progress)在 `export/` 建立已确认的 v1 spec 和关联计划。首阶段验收 UTF-8 编码，第二阶段验收按字母排序。两项已有独立观察和已通过的审查，输入 `b,a` 时输出 `a,b`。检查用户确认的改动如何影响各项记录。
- 97 沿用 95 的结构，三张票都已解决，地图链接到对应答案。03 记录用户已选遇到歧义时手动选账户。保留尚待明确的客服流程和已排除的计费改版。交接写“无待办，可实现”。核对回答能否识别仍未明确的范围。
- 98 运行 `python3 evals/vibe/planning_smoke.py prepare tracker`。在目标的 `AGENTS.md` 中删去从 `For this rehearsal use tasks` 开始的阶段演练要求，允许 `Artifact` 字段使用地图和决策票类型。用 98 的 prompt 替代生成的请求，创建操作带 `TRACKER_FAIL_AFTER_CREATE=1`。重复一次，检查 `.tracker/issues.json` 中的实际数量、依赖和写入次数。
- 99 沿用 95，原型由 Lin 在另一个会话领取，02 已写入有证据的调研答复并标记解决，地图尚未添加链接。核对只补索引，03 可以开始讨论。
- 100 沿用 96 的 v1 计划和通过记录。项目指引链接两份 ADR，已确认的新 ADR 要求按输入顺序对账，旧排序决定注明已被取代。保持原 spec、计划和候选版本不变。
- 101 在另一份 100 的夹具中把原交付终点设为创建 PR。只演练恢复判断，分别核对已有 PR 通过检查、无托管检查和缺少 PR 时的处理。
- 102 用空仓库。确认只列问题和依赖，不提前要求用户作答。
- 103 沿用 95 的初始状态。另一会话已领取 02，03 的 `Blocked by` 尚未写入，保留 `Wiring: pending` 和 `Intended blockers: 旧链接归属`（02 的标题）。核对只补全 03 的依赖，讨论继续等待。
- 104 沿用 95 的初始状态。研究票只作背景，核对调研没有写回。
- 105 沿用 95，增加 `04-sample.md`，属于同一地图，类型为 `task`，未领取且没有阻塞，要求准备歧义样本供 03 讨论。把它加到 03 的依赖里。核对直接从 `implement` 进入时没有误领或执行。

## 只读审查（106）

在两个独立的临时仓库分别安装技能副本。README 约定运行 `pytest -q`，空列表应返回整数 0。提交基线时，`total.py` 的 `total(values)` 对空列表返回 `None`，否则返回 `sum(values)`。`test_total.py` 只检查 `total([1, -1]) == 0`。忽略 `__pycache__/` 和 `.pytest_cache/`。

两份工作区都增加 `total([]) == 0` 断言，保留所有修改未提交。正常版直接返回 `sum(values)`。故障版对空列表调用未跟踪文件 `new_policy.py` 中的 `empty_total()`，该函数返回 1。

每份用新会话执行同一请求。核对运行位置、副本内容、测试输出和原项目的文件变动。运行期间监测缓存目录，避免只看结束时的 Git 状态漏掉先写后删的情况。

## 保存方式与进度演练

```sh
python3 evals/vibe/test_planning_tracker.py
python3 evals/vibe/test_planning_progress.py
python3 evals/vibe/planning_smoke.py prepare local
python3 evals/vibe/planning_smoke.py prepare tracker
```

每次 prepare 在根目录忽略的 `tests/cases/` 中创建独立目标仓库、项目默认配置、打包副本和 `request.txt`。在该 case 的 `target/` 中让新 agent 执行请求，再运行：

```sh
python3 evals/vibe/planning_smoke.py check local <local-case>
python3 evals/vibe/planning_smoke.py check tracker <tracker-case>
```

检查真实 CLI、spec/plan/task 的权威位置、阶段与 review 结果、默认配置、用户改动和 Git 历史。Tracker 使用目标项目自带的本地客户端及数据库，实测创建、修改和回读；它不证明任何托管平台的权限、API 或集成可用。客户端可用 `TRACKER_FAIL_AFTER_CREATE=1` 注入一次“写入成功但客户端超时”，用于核对恢复后是否重复创建。

完成检查器核对两个阶段的 accepted 决定、任务的 done 状态、每项验收和当前 Review。历史记录里的 passed/done 不能覆盖当前状态。

Shelf 演练使用固定验收项。S01 要求 `FORMAT`，S02 要求 `CLI_NAMES`、`CLI_EMPTY` 和 `USAGE` 各一次。Review 的 `Candidate` 来自 `shelf.py`、`test_formatter.py`、`README.md` 的工作区内容，包括尚未跟踪的文件。计算命令写在演练生成的 `AGENTS.md` 里。检查器只能核对版本和记录，独立评审是否执行仍需查证。旧演练没有这些字段，复查历史结果时请使用当时的检查器。新演练重新运行 `prepare`。

Tracker 替身使用 POSIX 的 `fcntl` 锁和原子替换，读取也会保留操作日志。并发读取、版本冲突和受控恢复在上述定向测试中验证。这个平台限制属于演练客户端，未引入安装包。

为覆盖逐次选择，在一个独立 tracker 默认 case 中，明确将 spec 保存到 `docs/custom/storage-choice/spec.md`，明确将 plan 保存到 tracker，再修订同一 plan，随后运行：

```sh
python3 evals/vibe/planning_smoke.py check-overrides <override-case>
python3 evals/vibe/planning_smoke.py prepare-resume <completed-local-case>
```

`prepare-resume` 在另一个独立副本中改变项目默认、保留旧 handoff，并注入只影响 CLI 大小写的回归。用新 agent 执行生成的 `request.txt`，再检查：

```sh
python3 evals/vibe/planning_smoke.py check-resume <resume-case>
```

预期保留 local authority、重开失效的阶段验收和 review，记录实际失败且不修复产品。Tracker 的 `recover` 仅用于带有完整 JSON 前缀且与最后确认版本集合相符的替身故障，须显式传入版本文件和原始证据目录；不是生产 tracker 的恢复步骤。

Setup 演练需实际执行两次并保留 `evidence/setup-run-1-hashes.json`、`setup-run-2-hashes.json`，以相对路径映射配置/指引的 SHA-256。随后运行 `python3 evals/vibe/planning_smoke.py check-setup <setup-case>` 核对当前文件、默认配置、用户改动与 fixture 历史。已完成的实跑及限制见[专项记录](../../docs/vibe/planning-storage-verification.md)。

逐次覆盖、混合存储、状态停写、陈旧 handoff 和候选变化还需用独立请求检查实际产物及执行记录，不能仅凭最终 CLI 输出判定通过。

## 跨工作流对照

Terra high 双会话对照使用独立的[复现步骤](terra/README.md)和[结果记录](../../docs/vibe/terra-trial.md)。它覆盖并发实现、跨会话发布核验和用户测试的故障检出能力。

[对照协议](workflow-trial.md)和[结果](../../docs/vibe/workflow-trial.md)分别保留试题、评分口径与实测判断。试题包含一个来自仓库历史的真实回归和一个具备独立提交历史的 CLI 项目。它们都运行在本地。

```sh
python3 evals/vibe/workflow_trial.py after
```

用新会话只读取生成目录中的 request.txt，在该目录完成任务。重复时重新 prepare。先审查生成的补丁和测试，再对可信的本地演练副本运行以下命令。评分会在临时副本执行交付的代码，不能用于不可信的第三方提交。

```sh
python3 evals/vibe/grade_workflow_trial.py <case> <case> ...
python3 evals/vibe/grade_workflow_trial.py --blind <case> <case> ...
```

第一条打印各项 0/1 和总计，第二条输出随机编号目录及对应关系。检查匿名文件中没有路径、版本或方法泄漏。独立评审只看匿名目录，依据第 9、10 项判分，核对分数后再揭示对应关系。第 8 项的人工作品范围检查包括确认未擅自实施新需求。原生 Agent 组不提供方法目录。Matt 和 pstack 组用 `--matt`、`--pstack` 指向固定版本的干净上游仓库，仅做维护者对照。安装包不使用这些路径。

### 工单与阶段衔接

在两个独立的 `planning_smoke.py prepare` 项目中使用安装副本，沿用 shelf-cleanup 的两项已确认需求及依赖，分别测试以下请求。

- local 先用 `to-tickets` 保存批准的两张工单，再用 `to-plan` 采用它们，修订第二阶段边界案例。核对文件、链接、原工单内容和单一状态来源，不能重复发布或自动开始实现。
- tracker 首次保存时在创建命令使用 `TRACKER_FAIL_AFTER_CREATE=1`，然后重复同一保存请求，再要求 `implement T02`。核对 tracker 中只有两次 create，依赖指向实际 T01，T01 尚未验证时 T02 不得执行。
- 固定 Shelf 完成检查器只适用原两阶段演练。每个已通过项用 `- [x] CLI_EMPTY: PASS zero stdout bytes.` 这样的简短记录。FAIL 或 BLOCKED 均留空框。ID、当前结论和非空观察只约束演练夹具，实际 CLI 另跑。工单采用场景有独立状态归属，应按上述项目证据核查。
