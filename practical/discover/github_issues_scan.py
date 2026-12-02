#!/usr/bin/env python3
"""Simple first practical discovery experiment.

Scans public GitHub repositories for open issues that look like real pain points
(help wanted, good first issue, high-comment bugs, etc.).

This is a minimal prototype of the Discover step in the Practical Layer.
It does NOT auto-build anything — it only surfaces candidates for human/Evaluate review.

Usage (requires GITHUB_TOKEN or public rate limit):
    python practical/discover/github_issues_scan.py --query "label:help-wanted state:open" --limit 20
"""

import argparse
import json
import os
import sys
import urllib.request
import urllib.parse
from datetime import datetime, timezone


def search_issues(query: str, limit: int = 20, token: str | None = None):
    """Use GitHub Search API (public, rate-limited)."""
    q = urllib.parse.quote(query)
    url = f"https://api.github.com/search/issues?q={q}&sort=comments&order=desc&per_page={min(limit, 30)}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Universe-Discovery-Engine-practical",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
    return data.get("items", [])


def score_issue(item: dict) -> float:
    """Very simple scoring: comments + reactions + recency bias."""
    comments = item.get("comments", 0)
    reactions = item.get("reactions", {}).get("total_count", 0)
    # crude recency: newer is slightly better
    updated = item.get("updated_at", "")
    score = comments * 1.5 + reactions * 2.0
    if updated.startswith("2026") or updated.startswith("2025"):
        score += 5
    return score


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", default='label:"help wanted" state:open',
                    help="GitHub search query")
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN"))
    args = ap.parse_args()

    print(f"Searching: {args.query}")
    try:
        items = search_issues(args.query, args.limit, args.token)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        print("Tip: set GITHUB_TOKEN for higher rate limit", file=sys.stderr)
        sys.exit(1)

    ranked = sorted(items, key=score_issue, reverse=True)

    print(f"\nFound {len(ranked)} candidates (sorted by simple score)\n")
    print("| Score | Repo | Title | Comments | URL |")
    print("|-------|------|-------|----------|-----|")
    for it in ranked[:args.limit]:
        repo = it.get("repository_url", "").split("/")[-1] if it.get("repository_url") else "?"
        title = (it.get("title") or "")[:60].replace("|", "/")
        score = score_issue(it)
        print(f"| {score:5.1f} | {repo} | {title} | {it.get('comments', 0)} | {it.get('html_url', '')} |")

    # Write a simple event-style log for later knowledge base
    out = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "query": args.query,
        "n": len(ranked),
        "candidates": [
            {
                "title": it.get("title"),
                "url": it.get("html_url"),
                "comments": it.get("comments"),
                "score": score_issue(it),
                "labels": [l["name"] for l in it.get("labels", [])],
            }
            for it in ranked[:args.limit]
        ],
    }
    os.makedirs("practical/experiments", exist_ok=True)
    path = f"practical/experiments/github_scan_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\nSaved: {path}")


if __name__ == "__main__":
    main()
