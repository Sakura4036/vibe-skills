# 验证 vibe-skills

本目录用于维护者验证技能，不随 `skills/vibe/` 安装。以下命令从仓库根目录运行。

## 安装包引用

将 `skills/vibe/` 复制进 `tests/cases/` 中的临时目标项目后，检查该副本：

```sh
python3 evals/vibe/check_package.py <目标项目>/.agents/skills/vibe
```

检查 Markdown 本地文件和锚点是否在安装目录内解析。它不证明命令的行为；还需在该目标项目使用副本执行实际任务。

## ask helper

```sh
python3 -m unittest evals/vibe/test_ask_agent.py -v
```

每个用例复制 `skills/vibe/` 到 `tests/cases/` 下的独立安装目录并初始化目标 Git 仓库，用 `fixtures/` 中的假 Codex / Claude Code CLI 逐一驱动两个后端，不调用真实模型。覆盖六种模式的回合顺序与上限、同会话恢复、prompt 字面传递、每轮的沙箱或工具切换、vibe 指引注入、完整范围快照、写范围外改动与非编辑回合改动、结构化审查与验证结论、错误与不完整输出、超时、并发锁、范围扩展和显式授权续接。

真实演练需要已登录的对应 CLI，最多五次模型调用，可能计入额度或账单：

```sh
python3 evals/vibe/ask_live_smoke.py --agent codex --run-models
python3 evals/vibe/ask_live_smoke.py --agent claude --run-models
```

证据在 `tests/cases/vibe-ask-<agent>-live-*/`：advice 同会话 canary，implement 新增函数后宿主独立跑测试，verify 与 review 各一轮。没有远端，不创建 PR。

## PR 快照脚本回归

```sh
python3 evals/vibe/test_github_pr_snapshot.py
```

离线检查 PR 匹配、关闭状态和读取期间 head 变化的处理，不访问托管平台。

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

完成检查器解析当前权威字段：两个阶段的 accepted 决定、每个任务的 done 状态、当前阶段的全部验收复选框及当前 Review 状态。旧 history 中的 passed/done 文本不能覆盖当前记录。进度检查器的 10 项回归包含 blocked 任务、未验收阶段、未勾选条件、旧 review 通过及歧义状态列等反例。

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
