# 保存方式与进度验证

本轮按已确认方案更新项目默认、单次覆盖、文档归属与执行进度。运行规则在安装包的 [planning-storage](../../skills/vibe/references/planning-storage.md)、[progress](../../skills/vibe/references/progress.md) 和 [planning](../../skills/vibe/references/planning.md) 中。没有新增外部技能依赖。

## 实际演练

每个 case 位于仓库忽略的 `tests/cases/`，有独立目标 Git 仓库、证据及安装包副本。以下结果核对实际文件、tracker 数据、命令输出和状态回读，不以 agent 的最终描述代替产物检查。

| Case | 执行及观察 | 结果 |
| --- | --- | --- |
| `vibe-planning-local-jyvfd0td` | 项目默认 local；保存 spec、分阶段 plan 并执行。5 项 formatter 检查、真实 CLI、空输入及 fresh reviewer 重放通过。两阶段 accepted，review passed。任务状态在阶段索引，root 只记录阶段和 review。 | 通过 |
| `vibe-planning-tracker-fj3ygn_1` | 默认 tracker；spec、plan、T01/T02 都在替身 tracker。首次 create 写入成功后超时，list/get 找回原 artifact，未重复创建。新会话执行任务、验收及独立 review，task 经 todo/doing/done，review 经 pending/doing/passed；最终 plan v8、两个 task v3。6 项 focused tests 及 CLI 重放通过。 | 修复夹具并恢复后通过，见下文 |
| `vibe-planning-tracker-fr28siqg` | 默认 tracker；显式将 spec 保存到本地，再显式将 plan 保存到 tracker。修订沿用同一 plan 至 v2，保持两个 task，所有执行状态待办。没有 tracker spec 或本地 plan 副本，默认配置未改。 | 通过 |
| `vibe-planning-resume-enajepzf` | 从完成的本地 case 建立独立副本，改变项目默认并注入 CLI 大小写回归，提供旧 handoff。新会话保留本地归属，复验后 S01 仍 accepted，S02/T02 blocked、review pending。真实 CLI 读到 peach 而非 Peach，失败项取消勾选；按请求不修产品、不写 tracker。 | 预期故障被识别，进度恢复通过 |
| `vibe-planning-local-2uqfl97_` | 工作区缺少默认配置时执行 setup，明确选择 local；恢复既有 docs/work 约定。第二次 setup 后 AGENTS.md 与规划配置摘要完全一致，保留用户备注与未验证命令说明。 | 通过 |

各 case 的 checker 同时确认项目默认、安装副本、用户 README 改动及 fixture Git HEAD 符合范围。没有提交、推送、PR 或真实远端写入。原始证据保留在各目标项目的 `evidence/` 中，未进入版本控制。

## 替身客户端故障与修复

Tracker 执行中，子 agent 并行 get 暴露夹具缺陷：读取也会写共享 JSON 操作日志，非原子替换造成 JSONDecodeError。执行者保留失败，未将 T01 假记 done，也未派发依赖任务或改成本地计划。

增加并发读取回归后复现同类错误。夹具改为 POSIX 文件锁和原子替换，5 项定向客户端测试通过，覆盖并发记录、超时后回读、版本冲突及受控恢复。修复仅在 `evals/` 和目标夹具客户端，未改变已安装 vibe。

原始损坏内容保留。经协调者授权，客户端仅在完整 JSON 前缀的 artifact/version 集合与最后确认记录完全一致时恢复；随后逐一回读 spec、plan 和两个任务，再补写 T01 done、放行阶段和继续执行。因此该 case 是保留首次失败、修复测试工具后恢复完成，不能称为原始夹具无干预通过。修复的夹具工具从 shelf 功能 review 中明确排除。

## 定向检查与边界

- 安装副本的 123 个本地链接和锚点解析通过，skill-creator 入口校验通过。
- Tracker 客户端 5 项回归及原 PR 快照脚本 4 项回归通过。演练 checker 的用法见 [evals 说明](../../evals/vibe/README.md)。
- 独立源码审查未发现保存优先级、唯一进度归属、阶段/review 失效重开或交付授权的可操作冲突。
- 两次完整实现均使用一个 fresh plan reviewer，受演练并发限制在该独立上下文中分别执行 Standards / Spec 两次审查，未验证嵌套 reviewer 并行。
- 40 个情景定义包含未设置默认、迁移中断、状态写入失败等分支；定义不代表全部已作为新会话实跑。

Tracker 是隔离的本地替身，不证明托管平台的鉴权、API 或原生字段可用。实际跨存储迁移中断、真实浏览器、远端 PR 与 CI 交付未在本轮重新演练。

## 提交前独立复查

再次启动独立 Standards 与 Spec reviewer，重点核对状态归属与续接。Spec 轴未发现可操作问题。Standards 轴发现一个 P2：原演练 checker 只搜索 accepted/passed/done 字样，第二阶段仍 todo、任务 blocked 且验收未勾选时也可能误报通过。

已将 checker 改为读取当前 Review section、S01/S02 的独立验收决定、各任务权威状态及当前 Combined acceptance 的全部复选框，拒绝缺件、重复记录及歧义状态列。10 项进度 oracle 回归通过；同一批五个实际演练产物在收紧后的 checker 下仍通过。该修复未改变安装包的运行规则。

原 reviewer 独立复验了原误报 fixture，并分别改变实际本地演练的 S02 决定、T02 状态、验收勾选和当前 review 状态：均在对应门禁被拒绝，P2 已关闭。复查后两条审查线均无剩余可操作问题。当前定向回归合计 19 项，实际演练的托管平台及浏览器覆盖限制仍如上所述。
