"""Read one GitHub PR and its current head's checks. Requires gh and Python 3."""

import argparse
import json
import subprocess
from urllib.parse import urlencode


def api(path, pages=False):
    args = ["gh", "api", "--hostname", "github.com"]
    if pages:
        args.extend(["--paginate", "--slurp"])
    return json.loads(subprocess.check_output([*args, path], text=True))


def matches(pr, args):
    def side_matches(side, repo, branch):
        remote = (pr[side].get("repo") or {}).get("full_name", "")
        return remote.casefold() == repo.casefold() and pr[side]["ref"] == branch

    return side_matches("base", args.repo, args.base) and side_matches("head", args.source, args.branch)


def locate(args, root):
    if args.pr is not None:
        return args.pr
    query = urlencode({
        "state": "open", "base": args.base,
        "head": f"{args.source.split('/')[0]}:{args.branch}", "per_page": 100,
    })
    found = [pr["number"] for page in api(f"{root}/pulls?{query}", pages=True)
             for pr in page if matches(pr, args)]
    if len(found) != 1:
        raise SystemExit(f"Found {len(found)} matching open PRs. Inspect remote branches and closed PR history before any write.")
    return found[0]


def snapshot(args):
    root = f"repos/{args.repo}"
    number = locate(args, root)
    path = f"{root}/pulls/{number}"
    pr = api(path)
    if pr["state"] != "open" or not matches(pr, args):
        raise SystemExit(f"PR #{number} is {pr['state']} or its source/base differs from the checkpoint.")
    sha = pr["head"]["sha"]
    commit = f"{root}/commits/{sha}"
    checks = []
    for page in api(f"{commit}/check-runs?filter=latest&per_page=100", pages=True):
        for run in page["check_runs"]:
            if run.get("head_sha") != sha:
                raise SystemExit(f"Check run does not match PR head {sha}. Discard this snapshot and fetch again.")
            checks.append({
                "name": run["name"], "app": (run.get("app") or {}).get("slug"),
                "id": run["id"], "sha": run["head_sha"], "status": run["status"],
                "conclusion": run["conclusion"], "url": run["details_url"],
            })
    statuses = []
    for page in api(f"{commit}/status?per_page=100", pages=True):
        if page.get("sha") != sha:
            raise SystemExit(f"Commit status page does not match PR head {sha}. Discard this snapshot and fetch again.")
        statuses.extend({k: s[k] for k in ("context", "state", "target_url", "updated_at")}
                        for s in page["statuses"])
    latest = api(path)
    if (latest["state"] != "open" or not matches(latest, args)
            or latest["head"]["sha"] != sha or latest["base"]["sha"] != pr["base"]["sha"]):
        raise SystemExit("PR changed during the reads. Discard this snapshot and fetch again.")
    return {
        "url": latest["html_url"], "number": number, "repo": args.repo, "base": args.base,
        "base_sha": latest["base"]["sha"], "source": args.source, "branch": args.branch,
        "head": sha, "draft": latest["draft"], "head_checks": checks, "head_statuses": statuses,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("repo", "base", "source", "branch"):
        parser.add_argument("--" + flag, required=True)
    parser.add_argument("--pr", type=int, help="recorded PR number, if known")
    try:
        print(json.dumps(snapshot(parser.parse_args()), indent=2))
    except subprocess.CalledProcessError as exc:
        raise SystemExit(f"GitHub read failed (exit {exc.returncode}). Delivery state is unknown.")
