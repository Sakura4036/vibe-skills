# ask-codex 验证

运行本技能的隔离测试：

```sh
python3 -m unittest discover -s evals/ask-codex -p 'test_*.py' -v
```

每个用例将完整 skill 复制到独立安装目录，在 `tests/cases/` 创建独立 Git 目标与假 CODEX_HOME。fake CLI 只实现 JSONL、最终 reply 和本任务的 session 元数据协议，不调用真实模型。测试覆盖四种模式、同 thread 恢复、prompt 字面传递、复审/追问上限、显式授权续接、完整 Git 快照、范围扩展、沙箱切换、错误与不完整输出、并发锁、超时终止子进程及保留已经发出的 thread ID。

真实演练需已登录的本机 Codex，最多五次模型调用，可能计入额度或账单：

```sh
python3 evals/ask-codex/live_smoke.py --run-models
```

目标在 `tests/cases/ask-codex-live-*/`，保留独立 Git 历史、安装包副本、prompt、JSONL、stderr、session 元数据、宿主验证与最终 diff。没有远端，不创建 PR。先做 advice 的同会话 canary，再做 review-fix 的初审 → Codex 修复 → 第一次复审，并由宿主另跑相关验证。

## 2026-11-30 结果

- 本机 Codex CLI 0.172.0。26 项隔离测试、skill frontmatter 校验和文档内链检查通过。
- 用 `skills@1.9.1 add --agent codex --copy` 安装到独立目标，10 个运行时文件的 SHA-256 与可执行位和源包完全一致。证据 `tests/cases/ask-codex-install-48zghsja/summary.json`。
- 真实演练通过，证据 `tests/cases/ask-codex-live-20261130-184604-430869/summary.json`。advice 两次调用同 thread，第二次准确返回首次的随机 canary；review-fix 三次调用使用另一个同一 thread，发现并修复刻意引入的加法回归，第一次复审通过。
- 五个回合的本地 turn_context 均记录 `gpt-6.2-sol` 与 approval_policy never。advice 沙箱为 read-only / read-only，review-fix 为 read-only / workspace-write / read-only。宿主独立运行一个 unittest 的两个输入断言，通过；无关文件、HEAD 和空远端列表保持原状。
- 初次外层沙箱阻止 CLI app-server 初始化；证据 `tests/cases/ask-codex-live-20261130-184208-bebf21/`。允许 CLI 保存本机内部状态后正常运行。另一次演练暴露实验性开关通过 item.error 发出启动警告，helper 按不完整结果停止；移除该开关后通过，旧证据 `tests/cases/ask-codex-live-20261130-184352-c36c31/`。

真实模型验证覆盖 advice 与 review-fix；review 的宿主修复分工、第二次复审仍未通过的停止，以及各种协议失败由隔离测试验证。session 元数据证明 CLI 记录的配置，不是独立的服务端路由证明。未声称覆盖所有 provider、IDE 或组织策略。
