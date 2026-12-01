# ask-claude 验证

仅运行这个 skill 的测试，不调用其他模块的完整测试套件：

```sh
python3 -m unittest discover -s evals/ask-claude -p 'test_*.py' -v
```

每个用例把 `skills/ask-claude/` 复制到独立安装目录，在 `tests/cases/` 下初始化自己的目标 Git 仓库。假 CLI 只实现测试协议，不访问网络或真实模型。覆盖同 session 续接、prompt 字面传递、模式分工、只读与编辑工具切换、两次复审上限、显式授权续接、完整范围快照、错误与不完整结果、超时、并发锁和新增修复范围。

真实演练需要已登录的 Claude Code 和可保存 Claude 会话的环境，最多五次实际模型调用，可能计入额度或账单：

```sh
python3 evals/ask-claude/live_smoke.py --run-models
```

它在 `tests/cases/ask-claude-live-*/` 保留独立 Git 历史、安装包副本、prompt、原始 CLI 结果、会话标识、最终 diff 和宿主验证输出；没有远端，不创建 PR。先验证 advice 的原会话记忆，再验证 review-fix 的初审 → 修复 → 第一次复审以及宿主独立验证。

## 2026-11-30 实测

- 16 项隔离协议测试通过，skill frontmatter 校验通过。用 `skills@1.9.1 add --agent codex --copy` 在独立目标中安装，10 个运行时文件与源包的 SHA-256 和可执行位完全一致；安装证据在 `tests/cases/ask-claude-install-9nqt7w73/summary.json`。
- 本机 Claude Code 2.1.333，返回的模型使用元数据为 `claude-opus-5-5`。
- 沙箱内首次演练发现 transcript 未落盘，第二轮无法恢复；helper 停止并保留证据，没有替换会话。证据目录 `tests/cases/ask-claude-live-20261130-182505-c86b6c/`。
- 允许 Claude Code 正常保存会话后，真实演练通过。证据目录 `tests/cases/ask-claude-live-20261130-182616-a737f7/`，`summary.json` 状态为 `passed`。
- advice 两次请求使用同一 session，第二次准确返回首轮的随机 canary。review-fix 三次请求使用另一个同一 session，确认并修复刻意引入的加法回归，第一次复审通过。宿主另行运行目标 unittest，两个输入断言均通过。无关文件、HEAD 与空远端列表保持原状。
- 真实调用验证了 advice 与 review-fix；review 的宿主修复分工、第二次复审仍失败后的停止，以及异常输出由隔离协议测试验证。未声称覆盖所有 provider、IDE 或组织管理策略。
