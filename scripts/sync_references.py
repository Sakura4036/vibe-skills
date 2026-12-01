#!/usr/bin/env python3
"""Save or verify the skill files installed by a pinned skills CLI."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"
SOURCES = REFERENCES / "README.md"
CLI_VERSION = "1.9.1"
SUBPATHS = {
    "cursor/plugins": "pstack",
    "humanlayer/skills": "plugins/show-me",
    "inbarajaldrin/devdroid": "plugins/session-tools/skills/ask",
    "Yeachan-Heo/oh-my-codex": "skills/ask",
    "hunvreus/skill-issue": "skills/second-opinion",
    "trailofbits/skills": "plugins/second-opinion/skills/second-opinion",
}


def git(repository, *args):
    return subprocess.check_output(["git", "-C", str(repository), *args])


def sources():
    result = []
    for line in SOURCES.read_text().splitlines():
        match = re.match(r"\| \[([^/]+)/\]\([^)]+\) \| \[[^]]+\]\(https://github\.com/([^/]+/[^/)]+)\) \| \[`([0-9a-f]{40})`\]", line)
        if match:
            directory, repo, sha = match.groups()
            result.append((repo, sha, directory))
    if not result or len({item[2] for item in result}) != len(result):
        raise ValueError("Source list is empty or contains duplicate destination names")
    return result


def manifest(directory):
    """Compare file contents and executable bits; installed copies have no links."""
    result = {}
    for path in directory.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Expected an installed copy, found symlink: {path}")
        if path.is_file():
            result[path.relative_to(directory).as_posix()] = (
                hashlib.sha256(path.read_bytes()).hexdigest(),
                bool(path.stat().st_mode & 0o111),
            )
    return result


def install(source, project, cli=None):
    """Run the real CLI in a disposable project, never a user/global install."""
    project.mkdir(parents=True)
    subprocess.run(["git", "init", "--quiet", str(project)], check=True)
    command = cli or ["npx", "--yes", f"skills@{CLI_VERSION}"]
    with (project / "install.log").open("w") as log:
        subprocess.run(
            [*command, "add", str(source.resolve()), "--skill", "*", "--agent", "codex", "--copy", "--yes"],
            cwd=project,
            env={**os.environ, "DISABLE_TELEMETRY": "1", "npm_config_cache": str(project / ".npm-cache")},
            stdout=log,
            stderr=subprocess.STDOUT,
            check=True,
        )
    installed = project / ".agents/skills"
    skills = sorted(path.name for path in installed.iterdir() if path.is_dir())
    if not skills or any(not (installed / name / "SKILL.md").is_file() for name in skills):
        raise ValueError(f"No complete installed skills; inspect {project / 'install.log'}")
    return installed, skills


def save(source, installed, skills, verify_only):
    repo, sha, directory = source
    target = REFERENCES / directory
    expected = manifest(installed)
    if target.exists():
        if manifest(target) != expected:
            raise ValueError(f"Installed content differs: {target}; move it aside before updating")
    elif verify_only:
        raise FileNotFoundError(target)
    else:
        shutil.copytree(installed, target)
        if manifest(target) != expected:
            raise ValueError(f"Copied content differs: {target}")
    print(f"Verified {directory}: {len(skills)} skills, {len(expected)} files", flush=True)
    return repo, sha, directory, skills, len(expected)


def snapshot(source, verify_only):
    repo, sha, directory = source
    cases = ROOT / "tests/cases"
    cases.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f"reference-{directory}-", dir=cases))
    try:
        repository = temporary / "source"
        subprocess.run(["git", "init", "--quiet", str(repository)], check=True)
        git(repository, "fetch", "--quiet", "--depth=1", f"https://github.com/{repo}.git", sha)
        if git(repository, "rev-parse", "FETCH_HEAD").decode().strip() != sha:
            raise ValueError(f"Commit differs: {repo}")
        git(repository, "checkout", "--quiet", "--detach", sha)
        installed, skills = install(repository / SUBPATHS.get(repo, ""), temporary / "target")
        record = save(source, installed, skills, verify_only)
    except Exception as error:
        raise RuntimeError(f"Reference installation failed; evidence retained at {temporary}") from error
    shutil.rmtree(temporary)
    return record


def write_readme(records):
    downloaded = datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()
    lines = [
        "# 第三方 skills 参考资料",
        "",
        f"本目录保存 {len(records)} 个第三方项目经 `npx skills add` 安装后的技能内容，供学习和对照阅读。版本固定到下表所列的完整 commit；整理日期为 {downloaded}。",
        "",
        f"使用 [skills CLI](https://github.com/vercel-labs/skills) `{CLI_VERSION}`，在独立的临时项目中以 `--skill '*' --agent codex --copy --yes` 安装，将生成的 `.agents/skills/` 内容按来源保存到下面各目录。技能自带的 references、示例、脚本和资源随安装结果保留。项目安装记录 `skills-lock.json` 和 Git 历史留在临时项目中。",
        "",
        "## 仓库与版本",
        "",
        "| 本地目录 | 上游仓库 | 完整 commit | 技能数 | 文件数 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for repo, sha, directory, skills, count in records:
        lines.append(f"| [{directory}/]({directory}/) | [{repo}](https://github.com/{repo}) | [`{sha}`](https://github.com/{repo}/tree/{sha}) | {len(skills)} | {count} |")
    lines += [
        "",
        "pstack 限定为 `pstack/`；Humanlayer 限定为 `plugins/show-me/`。devdroid 和 oh-my-codex 仅安装各自的 `ask`，skill-issue 和 Trail of Bits 仅安装各自的 `second-opinion`。准确的仓库内路径见 `scripts/sync_references.py` 的 `SUBPATHS`。其余项目安装该版本公开的全部技能。每项技能以自身名称单独存放，例如 `mattpocock-skills/ask-matt/SKILL.md`。",
        "",
        "## 技能索引",
        "",
    ]
    for _, _, directory, skills, _ in records:
        lines += [f"### {directory}", ""]
        lines += [f"- [{name}]({directory}/{name}/SKILL.md)" for name in skills]
        lines.append("")
    lines += [
        "## 重新下载与校验",
        "",
        "在本项目根目录运行，需要 Python 3、Git、Node.js、npm 和访问上游仓库及 npm 的网络：",
        "",
        "```sh",
        "python3 scripts/sync_references.py",
        "python3 scripts/sync_references.py --verify",
        "```",
        "",
        "脚本在 `tests/cases/` 的临时项目中获取固定 commit 并运行安装器，保存缺失的技能目录，对已有内容比较文件列表、SHA-256 和可执行权限。内容不符时会报错并保留原文件；更新前应将对应旧目录移走。`--verify` 重新安装后仅核对参考目录，不修改其中内容。",
        "",
        "引入新的第三方仓库时，按根目录 `AGENTS.md` 的要求下载安装内容，并更新本页及来源登记。`$vibe` 的安装与执行由 `skills/vibe/` 独立提供。各技能的使用和再分发遵循对应上游许可证。",
        "",
    ]
    (REFERENCES / "README.md").write_text("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Reinstall in temporary projects and compare without changing references")
    parser.add_argument("--source", action="append", help="Only sync this local source directory name; repeatable, preserves README")
    args = parser.parse_args()
    if not args.verify:
        REFERENCES.mkdir(exist_ok=True)
    selected = sources()
    if args.source:
        unknown = set(args.source) - {item[2] for item in selected}
        if unknown:
            parser.error(f"Unknown sources: {sorted(unknown)}")
        selected = [item for item in selected if item[2] in args.source]
    with ThreadPoolExecutor(max_workers=3) as pool:
        records = list(pool.map(lambda source: snapshot(source, args.verify), selected))
    if not args.verify and not args.source:
        write_readme(records)


if __name__ == "__main__":
    main()
