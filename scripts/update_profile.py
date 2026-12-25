#!/usr/bin/env python3
"""Update live merged-PR and WorldQuant aggregate metrics in README.md and hero SVGs."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

USER = "ThatKJ"
TRACKED_REPOS = [
    "checkstyle/checkstyle",
    "ML4SCI/DeepLense-AI-Scientist",
    "openvinotoolkit/openvino",
    "sympy/sympy",
    "zulip/zulip",
]
ALLOWED_WQ_KEYS = {"active_alphas", "by_region", "completed_simulations", "source", "updated_at"}
ROOT = Path(__file__).resolve().parent.parent


def gh_get(url: str) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USER}-profile-updater",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def count_merged(repo: str) -> int:
    q = urllib.parse.quote(f"repo:{repo} is:pr is:merged author:{USER}")
    return int(gh_get(f"https://api.github.com/search/issues?q={q}&per_page=1")["total_count"])


def count_external_merged() -> tuple[int, int]:
    q = urllib.parse.quote(f"is:pr is:merged author:{USER} -user:{USER}")
    first = gh_get(f"https://api.github.com/search/issues?q={q}&per_page=100&page=1")
    total = int(first["total_count"])
    repos = {item["repository_url"] for item in first["items"]}
    pages = min((total + 99) // 100, 10)
    for page in range(2, pages + 1):
        data = gh_get(f"https://api.github.com/search/issues?q={q}&per_page=100&page={page}")
        repos.update(item["repository_url"] for item in data["items"])
    return total, len(repos)


def load_wq_stats() -> dict | None:
    path = ROOT / "data" / "wq-stats.json"
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    extra = set(data.keys()) - ALLOWED_WQ_KEYS
    if extra:
        raise RuntimeError(f"Unexpected keys in wq-stats.json: {sorted(extra)}")
    return data


def format_short_sims(n: int) -> str:
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def replace_once(text: str, pattern: str, replacement: str, label: str) -> str:
    updated, count = re.subn(pattern, replacement, text, count=1)
    if count != 1:
        raise RuntimeError(f"Expected 1 match for {label}, found {count}")
    return updated


def main() -> int:
    total_prs, total_repos = count_external_merged()
    repo_counts = {repo: count_merged(repo) for repo in TRACKED_REPOS}
    wq = load_wq_stats()

    print(f"Total external merged PRs: {total_prs} across {total_repos} repos")
    for repo, count in repo_counts.items():
        print(f"  {repo}: {count}")
    if wq:
        print(f"WorldQuant BRAIN: {wq['active_alphas']} active alphas, {wq['completed_simulations']} sims")

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = replace_once(
        readme,
        r"Merged%20PRs-\d+%20across%20\d+%20repos",
        f"Merged%20PRs-{total_prs}%20across%20{total_repos}%20repos",
        "README merged PR badge",
    )
    for repo, count in repo_counts.items():
        escaped = re.escape(repo)
        readme = replace_once(
            readme,
            rf"(\|\s*\*\*\[{escaped}\]\([^)]+\)\*\*\s*\|\s*\*\*\[)\d+(\]\([^)]+\)\*\*\s*\|)",
            rf"\g<1>{count}\g<2>",
            f"README count for {repo}",
        )
    if wq:
        active = int(wq["active_alphas"])
        sims = int(wq["completed_simulations"])
        regions = " · ".join(
            f"`{r}` {c}" for r, c in sorted(wq["by_region"].items(), key=lambda kv: (-kv[1], kv[0]))
        )
        readme = replace_once(
            readme,
            r"WQ%20BRAIN-\d+%20active%20alphas",
            f"WQ%20BRAIN-{active}%20active%20alphas",
            "README WQ badge",
        )
        readme = replace_once(
            readme,
            r"\| \*\*WorldQuant BRAIN\*\* \| \*\*\d+\*\* \| \*\*[\d,]+\*\* \| [^\n]+ \|",
            f"| **WorldQuant BRAIN** | **{active}** | **{sims:,}** | {regions} |",
            "README WQ table row",
        )
    readme_path.write_text(readme, encoding="utf-8")

    for svg_name in ("assets/hero-dark-v2.svg", "assets/hero-light-v2.svg"):
        svg_path = ROOT / svg_name
        svg = svg_path.read_text(encoding="utf-8")
        svg = replace_once(svg, r"\d+ MERGED PRs", f"{total_prs} MERGED PRs", f"{svg_name} PR count")
        svg = replace_once(svg, r"\d+ external repos", f"{total_repos} external repos", f"{svg_name} repo count")
        if wq:
            active = int(wq["active_alphas"])
            sims_short = format_short_sims(int(wq["completed_simulations"]))
            svg = replace_once(svg, r"\d+ ACTIVE ALPHAS", f"{active} ACTIVE ALPHAS", f"{svg_name} alpha count")
            svg = replace_once(svg, r"[\d.]+k? simulations · WQ", f"{sims_short} simulations · WQ", f"{svg_name} sim count")
        svg_path.write_text(svg, encoding="utf-8")

    return 0


if __name__ == "__main__":
    sys.exit(main())
