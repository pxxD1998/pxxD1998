#!/usr/bin/env python3
"""Regenerate the auto-maintained sections of the GitHub profile README.

Every block between an ``<!-- AUTO:NAME START -->`` and
``<!-- AUTO:NAME END -->`` marker pair is rebuilt from the live GitHub
REST API. Everything outside the markers is hand-written and preserved.

Blocks:
  PROJECTS  public non-fork repositories, newest push first
  MERGED    upstream pull requests merged (author = this account,
            excluding this account's own repositories)
  OPEN      upstream pull requests still open, newest first
  FOOTER    "last refreshed" line

Auth: set GH_TOKEN (or GITHUB_TOKEN). Without a token the script still
works against the public API, but rate limits are much lower.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import urllib.parse
import urllib.request

OWNER = "pxxD1998"
PROFILE_REPO = "pxxD1998"
API = "https://api.github.com"
HERE = os.path.dirname(os.path.abspath(__file__))
README_PATH = os.path.join(os.path.dirname(HERE), "README.md")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
ASIA_TAIPEI = dt.timezone(dt.timedelta(hours=8))

MERGED_LIMIT = 20
OPEN_LIMIT = 20

# Curated one-line summaries (Chinese, matching the profile voice).
# Repos not listed here fall back to the English description stored in
# the repository settings.
DESCRIPTIONS_ZH = {
    "hma-tw-monthly-revenue-db": "適合作品集公開的 Python 資料工程流程，包含 Schema 文件、Windows 執行器、可重現處理程序，並刻意分開公開程式與私人完整資料快照。",
    "ecoco-ai-quote-tool-20260702": "可部署的繁中報價工具，使用 HTML、CSS 與 JavaScript，支援計算、本機歷史紀錄、列印為 PDF，以及公開的 GitHub Pages Demo。",
    "pc-build-planner": "台灣 PC 零件選購與估價的瀏覽器端規劃工具，以 GitHub Actions 定時更新資料並部署到 GitHub Pages。",
    "hma-llm-benchmark": "固定測試框架的 Hermes Agent 基準測試，比較不同 LLM provider、模型與推理設定的表現，附可執行的 Docker 驗證器。",
    "hermes-update-status-dashboard": "唯讀的 Hermes Agent Dashboard 外掛，顯示更新狀態、commit 分類與有界範圍的進度解析。",
}


def _request(url, params=None):
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{OWNER}-profile-readme-refresh",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def api_list(url, params, max_pages=5):
    """Collect list results, following pagination up to max_pages."""
    items = []
    for page in range(1, max_pages + 1):
        data = _request(url, dict(params, per_page=100, page=page))
        chunk = data.get("items", []) if isinstance(data, dict) else data
        items.extend(chunk)
        if len(chunk) < 100:
            break
    return items


def clean(text):
    return re.sub(r"\s+", " ", (text or "")).strip()


def md_escape(text):
    return clean(text).replace("|", "\\|")


def repo_owner(item):
    url = (item.get("repository_url") or "").rstrip("/")
    return url.split("/")[-2] if url else ""


def repo_name(item):
    url = (item.get("repository_url") or "").rstrip("/")
    return url.split("/")[-1] if url else ""


def short_date(value):
    return (value or "")[:10]


def build_projects():
    repos = api_list(
        f"{API}/users/{OWNER}/repos",
        {"type": "owner", "sort": "pushed", "direction": "desc"},
    )
    repos = [r for r in repos if not r.get("fork") and r.get("name") != PROFILE_REPO]
    repos.sort(key=lambda r: r.get("pushed_at") or "", reverse=True)
    lines = [
        "| 專案 Project | 說明 What it does | Demo | 語言 Stack | 最後推送 Last push |",
        "|---|---|---|---|---|",
    ]
    for repo in repos:
        name = repo["name"]
        desc = DESCRIPTIONS_ZH.get(name) or md_escape(repo.get("description")) or "—"
        stack = md_escape(repo.get("language")) or "—"
        homepage = (repo.get("homepage") or "").strip()
        demo = f"[Demo]({homepage})" if homepage.startswith("http") else "—"
        lines.append(
            f"| [{name}]({repo['html_url']}) | {desc} | {demo} | {stack} | {short_date(repo.get('pushed_at'))} |"
        )
    return "\n".join(lines)


def upstream_prs(state):
    query = f"author:{OWNER} type:pr is:{state}"
    items = api_list(
        f"{API}/search/issues",
        {"q": query, "sort": "updated", "order": "desc"},
    )
    return [
        i
        for i in items
        if i.get("pull_request") and repo_owner(i) and repo_owner(i) != OWNER
    ]


def build_merged():
    prs = upstream_prs("merged")
    prs = [p for p in prs if p.get("pull_request", {}).get("merged_at")]
    prs.sort(key=lambda p: p.get("closed_at") or "", reverse=True)
    shown = prs[:MERGED_LIMIT]
    lines = [f"*已合併 {len(prs)} 筆 · Merged upstream {len(prs)} PRs · newest first*", ""]
    for pr in shown:
        lines.append(
            "- [{repo}#{num}]({url}) — {title} (merged {date})".format(
                repo=f"{repo_owner(pr)}/{repo_name(pr)}",
                num=pr["number"],
                url=pr["html_url"],
                title=md_escape(pr.get("title")),
                date=short_date(pr.get("closed_at")),
            )
        )
    if len(prs) > len(shown):
        lines.append(
            f"- ……其餘 {len(prs) - len(shown)} 筆見 "
            f"[GitHub 查詢](https://github.com/search?q=author%3A{OWNER}+is%3Amerged&type=pullrequests)。"
        )
    return "\n".join(lines)


def build_open():
    prs = upstream_prs("open")
    prs.sort(key=lambda p: p.get("created_at") or "", reverse=True)
    shown = prs[:OPEN_LIMIT]
    lines = [
        "<details>",
        f"<summary>目前開啟 {len(prs)} 筆上游 PR（點開）</summary>",
        "",
        f"*目前開啟 {len(prs)} 筆 · Open upstream PRs {len(prs)}*",
        "",
    ]
    for pr in shown:
        lines.append(
            "- [{repo}#{num}]({url}) — {title} (opened {date})".format(
                repo=f"{repo_owner(pr)}/{repo_name(pr)}",
                num=pr["number"],
                url=pr["html_url"],
                title=md_escape(pr.get("title")),
                date=short_date(pr.get("created_at")),
            )
        )
    if len(prs) > len(shown):
        lines.append(
            f"- ……其餘 {len(prs) - len(shown)} 筆見 "
            f"[GitHub 查詢](https://github.com/search?q=author%3A{OWNER}+is%3Aopen&type=pullrequests)。"
        )
    lines.extend(["", "</details>"])
    return "\n".join(lines)


def build_footer():
    now = dt.datetime.now(dt.timezone.utc).astimezone(ASIA_TAIPEI)
    return (
        f"*Last refreshed: {now:%Y-%m-%d %H:%M}（UTC+8）· 本頁清單由 "
        f"[GitHub Actions](https://github.com/{OWNER}/{OWNER}/actions/workflows/refresh-profile.yml) "
        f"每日自動更新*"
    )


def replace_block(text, name, body):
    start = f"<!-- AUTO:{name} START -->"
    end = f"<!-- AUTO:{name} END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if len(pattern.findall(text)) != 1:
        raise SystemExit(f"expected exactly one {name} marker block in {README_PATH}")
    return pattern.sub(lambda m: f"{start}\n{body}\n{end}", text, count=1)


def _block_body(text, name):
    pattern = re.compile(
        re.escape(f"<!-- AUTO:{name} START -->")
        + r"\n(.*?)\n"
        + re.escape(f"<!-- AUTO:{name} END -->"),
        re.S,
    )
    found = pattern.findall(text)
    return found[0] if len(found) == 1 else None


def main():
    try:
        with open(README_PATH, encoding="utf-8") as fh:
            text = fh.read()

        bodies = {
            "PROJECTS": build_projects(),
            "MERGED": build_merged(),
            "OPEN": build_open(),
        }
        changed = [
            name for name, body in bodies.items() if _block_body(text, name) != body
        ]
        if not changed:
            print("README unchanged; footer timestamp left as is.")
            return

        for name, body in bodies.items():
            text = replace_block(text, name, body)
        text = replace_block(text, "FOOTER", build_footer())
        with open(README_PATH, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    except Exception as exc:  # surface the failure in the Actions log
        sys.exit(f"refresh failed: {exc!r}")
    print(f"README regenerated at {README_PATH} (changed: {', '.join(changed)})")


if __name__ == "__main__":
    main()
