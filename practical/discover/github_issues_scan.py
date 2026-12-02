#!/usr/bin/env python3
"""Practical Layer — Discover step (v0.1)

Scans public GitHub for open issues that look like real, solvable pain points.
Filters out obvious spam/demo repositories and low-signal noise.

Output is intentionally conservative: better to miss some opportunities than
to waste effort on low-quality candidates.
"""

from __future__ import annotations
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from typing import Any

# Repositories / patterns that frequently produce noise in public searches
BLOCKED_REPO_PATTERNS = [
    r"test", r"demo", r"example", r"sample", r"playground",
    r"bug-bounty", r"ctf", r"hackathon",
]

BLOCKED_TITLE_PATTERNS = [
    r"dependency dashboard", r"renovate", r"bump ", r"update dependencies",
]


def is_noisy(item: dict[str, Any]) -> bool:
    repo_url = item.get("repository_url") or ""
    repo = repo_url.rstrip("/").split("/")[-1].lower()
    title = (item.get("title") or "").lower()

    for pat in BLOCKED_REPO_PATTERNS:
        if re.search(pat, repo):
            return True
    for pat in BLOCKED_TITLE_PATTERNS:
        if re.search(pat, title):
            return True
    # Extremely high comment counts on obscure repos are often artificial
    if item.get("comments", 0) > 800 and "github.com/" not in (item.get("html_url") or ""):
        return True
    return False


def search_issues(query: str, limit: int = 30, token: str | None = None) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://api.github.com/search/issues?q={q}&sort=comments&order=desc&per_page={min(limit, 30)}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Universe-Discovery-Engine/practical",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
    return data.get("items", [])


def score_issue(item: dict) -> float:
    comments = item.get("comments", 0)
    reactions = (item.get("reactions") or {}).get("total_count", 0)
    labels = [l.get("name", "").lower() for l in item.get("labels", [])]
    score = comments * 1.2 + reactions * 2.5
    if "help wanted" in labels or "good first issue" in labels:
        score += 15
    if "bug" in labels:
        score += 8
    return score


def main() -> None:
    ap = argparse.ArgumentParser(description="Discover real GitHub pain points")
    ap.add_argument("--query", default='label:"help wanted" state:open',
                    help="GitHub search query")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN"))
    ap.add_argument("--out", default=None, help="Output JSON path")
    args = ap.parse_args()

    print(f"Query: {args.query}")
    try:
        raw = search_issues(args.query, args.limit * 2, args.token)  # oversample then filter
    except Exception as e:
        print(f"Error contacting GitHub API: {e}", file=sys.stderr)
        print("Tip: set GITHUB_TOKEN for higher rate limits", file=sys.stderr)
        sys.exit(1)

    filtered = [it for it in raw if not is_noisy(it)]
    ranked = sorted(filtered, key=score_issue, reverse=True)[: args.limit]

    print(f"Raw results: {len(raw)} | After noise filter: {len(filtered)} | Top kept: {len(ranked)}\n")
    print(f"{'Score':>7}  {'Comments':>8}  Repo / Title")
    print("-" * 72)
    for it in ranked:
        repo = (it.get("repository_url") or "").split("/")[-1]
        title = (it.get("title") or "")[:55]
        print(f"{score_issue(it):7.1f}  {it.get('comments', 0):8d}  {repo}: {title}")

    payload = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "query": args.query,
        "n_raw": len(raw),
        "n_filtered": len(filtered),
        "candidates": [
            {
                "title": it.get("title"),
                "url": it.get("html_url"),
                "comments": it.get("comments"),
                "score": score_issue(it),
                "labels": [l["name"] for l in it.get("labels", [])],
                "repo": (it.get("repository_url") or "").split("/")[-1],
            }
            for it in ranked
        ],
    }

    out_path = args.out or f"practical/experiments/github_scan_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"\nSaved → {out_path}")


if __name__ == "__main__":
    main()
