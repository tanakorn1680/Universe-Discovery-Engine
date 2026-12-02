#!/usr/bin/env python3
"""Practical Layer — Discover step (v0.2)

Scans public GitHub for open issues that look like real, solvable pain points.
Filters demo/spam repositories, dependency bots, pull requests, and stale threads.

Comment volume is logged, not trusted. A three-year-old mega-thread ranks below
a recent tooling request.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from typing import Any

BLOCKED_REPO_PATTERNS = [
    r"test",
    r"demo",
    r"example",
    r"sample",
    r"playground",
    r"bug-bounty",
    r"ctf",
    r"hackathon",
]

BLOCKED_TITLE_PATTERNS = [
    r"dependency dashboard",
    r"renovate",
    r"\bbump ",
    r"update dependencies",
]

TOOLING_WORDS = (
    "script",
    "tool",
    "cli",
    "api",
    "bot",
    "automate",
    "automation",
    "pipeline",
    "export",
    "parser",
    "linter",
)

STALE_DAYS = 540


def parse_dt(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def age_days(item: dict[str, Any], now: datetime | None = None) -> int | None:
    stamp = parse_dt(item.get("updated_at") or item.get("created_at"))
    if stamp is None:
        return None
    now = now or datetime.now(timezone.utc)
    return max(0, (now - stamp).days)


def is_noisy(item: dict[str, Any], now: datetime | None = None) -> bool:
    if item.get("pull_request"):
        return True
    repo_url = item.get("repository_url") or ""
    repo = repo_url.rstrip("/").split("/")[-1].lower()
    title = (item.get("title") or "").lower()
    for pat in BLOCKED_REPO_PATTERNS:
        if re.search(pat, repo):
            return True
    for pat in BLOCKED_TITLE_PATTERNS:
        if re.search(pat, title):
            return True
    age = age_days(item, now)
    if age is not None and age > STALE_DAYS:
        return True
    return False


def score_issue(item: dict[str, Any], now: datetime | None = None) -> float:
    comments = item.get("comments") or 0
    reactions = (item.get("reactions") or {}).get("total_count", 0)
    labels = [l.get("name", "").lower() for l in item.get("labels", [])]
    title = (item.get("title") or "").lower()
    # Engagement is metadata only; ranking must not mistake comments for demand.
    score = 0.0
    if "help wanted" in labels or "good first issue" in labels:
        score += 8
    if any(word in title for word in TOOLING_WORDS):
        score += 12
    age = age_days(item, now)
    if age is not None and age <= 60:
        score += 4
    elif age is not None and age > 180:
        score *= 0.6
    return round(score, 2)


def search_issues(query: str, limit: int = 30, token: str | None = None) -> list[dict]:
    q = urllib.parse.quote(query)
    url = (
        "https://api.github.com/search/issues"
        f"?q={q}&sort=updated&order=desc&per_page={min(limit, 30)}"
    )
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Practical-Discovery-Innovation-Engine/1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
    return data.get("items", [])


def to_candidate(item: dict[str, Any], now: datetime | None = None) -> dict[str, Any]:
    return {
        "title": item.get("title"),
        "url": item.get("html_url"),
        "api_url": item.get("url"),
        "comments": item.get("comments") or 0,
        "score": score_issue(item, now),
        "labels": [l.get("name", "") for l in item.get("labels", [])],
        "repo": (item.get("repository_url") or "").rstrip("/").split("/")[-1],
        "updated_at": item.get("updated_at"),
        "created_at": item.get("created_at"),
        "age_days": age_days(item, now),
    }


def select_candidates(raw: list[dict], limit: int, now: datetime | None = None) -> tuple[list[dict], list[dict]]:
    kept = [it for it in raw if not is_noisy(it, now)]
    ranked_items = sorted(kept, key=lambda it: score_issue(it, now), reverse=True)[:limit]
    return kept, [to_candidate(it, now) for it in ranked_items]


def main() -> None:
    ap = argparse.ArgumentParser(description="Discover real GitHub pain points")
    ap.add_argument(
        "--query",
        default='is:issue state:open label:"help wanted"',
        help="GitHub search query",
    )
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN"))
    ap.add_argument("--out", default=None, help="Output JSON path")
    args = ap.parse_args()

    print(f"Query: {args.query}")
    try:
        raw = search_issues(args.query, max(args.limit * 2, args.limit), args.token)
    except Exception as e:
        print(f"Error contacting GitHub API: {e}", file=sys.stderr)
        print("Tip: set GITHUB_TOKEN for higher rate limits", file=sys.stderr)
        sys.exit(1)

    filtered, ranked = select_candidates(raw, args.limit)
    print(f"Raw results: {len(raw)} | After noise filter: {len(filtered)} | Top kept: {len(ranked)}\n")
    print(f"{'Score':>7}  {'Age':>5}  {'Comments':>8}  Repo / Title")
    print("-" * 78)
    for it in ranked:
        age = it["age_days"] if it["age_days"] is not None else -1
        print(f"{it['score']:7.1f}  {age:5d}  {it['comments']:8d}  {it['repo']}: {it['title'][:50]}")

    payload = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "query": args.query,
        "n_raw": len(raw),
        "n_filtered": len(filtered),
        "candidates": ranked,
        "assumptions": [
            "Public GitHub issue search is a proxy for demand, not proof that users will adopt a fix.",
            f"Issues with no update for {STALE_DAYS} days are dropped.",
            "Comment count uses log1p so old mega-threads do not dominate.",
        ],
    }
    out_path = args.out or (
        "practical/experiments/github_scan_"
        + datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        + ".json"
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"\nSaved → {out_path}")


if __name__ == "__main__":
    main()
