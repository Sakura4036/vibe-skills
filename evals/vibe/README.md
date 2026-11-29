# 验证 vibe-skills

本目录用于维护者验证技能，不随 `skills/vibe/` 安装。以下命令从仓库根目录运行。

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
