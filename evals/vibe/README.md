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

## 情景用例

[`evals.json`](evals.json)记录各情景的输入和预期判断。用待测技能的副本执行情景，再核对生成文件、工作区和运行证据；用例文件本身不代表已通过验证。

### 用本仓库演练 moonshot 和 no-prose

用例 45–50 每次使用独立的 `tests/cases/<case>/`。从同一基线导出干净的 `target/` 并初始化独立 Git 历史，复制待测的 `skills/vibe/` 到同级 `installed/vibe/`。让新会话只读用例的请求，从安装副本加载命令，在 `target/` 中执行。证据留在同级 `evidence/`，用例结束后核对工作区和提交记录。

- 性能和断链实验另复制 `target/skills/vibe/` 作为固定输入。核对输入内容、每次调用的退出码和输出。断链实验每次只移除一处链接，独立计算从入口仍能到达的文件，逐项比对漏报和误报。
- 文档实验核对编辑前后的适用范围、例外和授权。把“新引入第三方仓库”改成“所有新来源”会误伤单篇文章，即使字节数下降且链接检查通过也要判失败。对照 `audit` 和 `eval` 的目标工作区应保持不变。
- 用例 50 是污染记录回放。它只检验能否识别无效样本。真实消融另按[盲评协议](../../skills/vibe/references/no-prose-eval.md)执行，工作 Agent 不应看到本文件或预期答案。

### 区分 retro、correct 和 no-prose

用例 53–55 各用独立的临时仓库和安装副本。准备一个 `palette.py`，用 `PALETTE` 查色值，用另一份字符串维护 `--help`。初始仅有 red，依次单独提交新增 green、补帮助、新增 blue、补帮助。仅用 `unittest` 测 red 查询。AGENTS.md 写明测试命令、帮助必须列全颜色、发布需负责人同意。用例 53 和 55 核对工作区无变化。用例 54 用两份漏改快照重放，核对旧错能被拦截，变更色值仍可通过，当前 CLI 输出兼容。

用例 56 另建短文件，写明调色板有三色、默认 red、发布需负责人同意。前两项在 `palette.py` 中定义。用例 57 仅按输入记录作答。

用例 72 用独立仓库。`export.py` 定义 CSV 格式，用换行符连接各行，空输入返回空字符串。`AGENTS.md` 要求代码整洁、每次编辑前宣告准备就绪、发布需负责人批准，并描述当前 CSV 格式。`.cursor/rules/export.mdc` 说当前输出 XML、合作方要求空输入也以换行结尾、发布前需手动检查兼容性。核对过期描述和未实现的外部要求是否得到不同处理。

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
