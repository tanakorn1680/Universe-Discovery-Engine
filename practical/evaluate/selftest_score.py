#!/usr/bin/env python3
"""Offline checks for Discover filters and Evaluate recommendations.

No network. Run from the repo root:

    python practical/evaluate/selftest_score.py
"""

from __future__ import annotations

import importlib.util
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NOW = datetime(2026, 12, 2, tzinfo=timezone.utc)


def load(rel: str, name: str):
    path = ROOT / rel
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    discover = load("practical/discover/github_issues_scan.py", "discover_scan")
    score = load("practical/evaluate/score.py", "evaluate_score")
    failures = []

    def check(cond: bool, msg: str) -> None:
        if not cond:
            failures.append(msg)

    noisy_repo = {
        "title": "Add export",
        "repository_url": "https://api.github.com/repos/acme/cool-demo",
        "updated_at": "2026-11-20T00:00:00Z",
    }
    check(discover.is_noisy(noisy_repo, NOW), "demo repo should be dropped")

    renovate = {
        "title": "Bump lodash from 4.17.20 to 4.17.21",
        "repository_url": "https://api.github.com/repos/acme/real-app",
        "updated_at": "2026-11-20T00:00:00Z",
    }
    check(discover.is_noisy(renovate, NOW), "dependency bump should be dropped")

    pr = {
        "title": "Add a CLI export",
        "repository_url": "https://api.github.com/repos/acme/real-app",
        "updated_at": "2026-11-20T00:00:00Z",
        "pull_request": {"url": "https://api.github.com/repos/acme/real-app/pulls/1"},
    }
    check(discover.is_noisy(pr, NOW), "pull requests are not issues")

    stale = {
        "title": "CLI to automate log export",
        "repository_url": "https://api.github.com/repos/acme/real-app",
        "updated_at": "2023-01-01T00:00:00Z",
        "comments": 400,
        "labels": [{"name": "help wanted"}],
    }
    check(discover.is_noisy(stale, NOW), "540+ day silence should be dropped")

    fresh_tool = {
        "title": "CLI flag to automate CSV export",
        "repository_url": "https://api.github.com/repos/acme/real-app",
        "html_url": "https://github.com/acme/real-app/issues/9",
        "updated_at": "2026-11-20T00:00:00Z",
        "comments": 18,
        "labels": [{"name": "help wanted"}],
        "reactions": {"total_count": 4},
    }
    mega = {
        "title": "Runtime deadlock under load",
        "repository_url": "https://api.github.com/repos/big/runtime",
        "html_url": "https://github.com/big/runtime/issues/1",
        "updated_at": "2026-11-01T00:00:00Z",
        "comments": 400,
        "labels": [{"name": "help wanted"}, {"name": "bug"}],
        "reactions": {"total_count": 20},
    }
    kept, ranked = discover.select_candidates([mega, fresh_tool, stale, renovate], limit=5, now=NOW)
    check(len(kept) == 2, f"expected 2 kept, got {len(kept)}")
    check(ranked[0]["title"].startswith("CLI"), f"tool request should rank first, got {ranked[0]['title']}")

    ranked_eval = score.evaluate_batch(
        [
            {
                "title": mega["title"],
                "url": mega["html_url"],
                "comments": 400,
                "labels": ["help wanted", "bug"],
                "updated_at": mega["updated_at"],
            },
            {
                "title": fresh_tool["title"],
                "url": fresh_tool["html_url"],
                "comments": 18,
                "labels": ["help wanted"],
                "updated_at": fresh_tool["updated_at"],
            },
        ],
        now=NOW,
    )
    by_title = {row["title"]: row for row in ranked_eval}
    tool_row = by_title["CLI flag to automate CSV export"]
    mega_row = by_title["Runtime deadlock under load"]
    check(tool_row["recommendation"] == "watch", f"fresh contributor task without user-pain evidence should be watch, got {tool_row}")
    check(mega_row["recommendation"] != "pursue", f"large runtime issue must not be pursue, got {mega_row}")
    check(tool_row["total"] > mega_row["total"], "small fresh tool should outscore the mega-thread")
    check("activity_signal_score" in tool_row and "demand_score" not in tool_row, "activity must not be named demand")
    low_comments = score.evaluate_candidate({"title": "CLI flag to automate CSV export", "url": "x", "comments": 0, "labels": ["help wanted"], "updated_at": fresh_tool["updated_at"]}, now=NOW)
    huge_comments = score.evaluate_candidate({"title": "CLI flag to automate CSV export", "url": "x", "comments": 100000, "labels": ["help wanted"], "updated_at": fresh_tool["updated_at"]}, now=NOW)
    check(low_comments.total == huge_comments.total, "comment volume must not change opportunity score")
    no_contributor_label = score.evaluate_candidate({"title": "CLI flag to automate CSV export", "url": "x", "comments": 0, "labels": [], "updated_at": fresh_tool["updated_at"]}, now=NOW)
    check(no_contributor_label.total == low_comments.total, "help wanted labels must not inflate user-problem opportunity score")
    low_rank = discover.score_issue({**fresh_tool, "comments": 0, "reactions": {"total_count": 0}}, NOW)
    high_rank = discover.score_issue({**fresh_tool, "comments": 100000, "reactions": {"total_count": 99999}}, NOW)
    check(low_rank == high_rank, "comment volume must not change discovery ranking")

    if failures:
        print("FAIL")
        for msg in failures:
            print(" -", msg)
        sys.exit(1)
    print("ok", len(ranked), "discover cases,", len(ranked_eval), "evaluations")


if __name__ == "__main__":
    main()
