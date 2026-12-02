#!/usr/bin/env python3
"""Offline tests for GitHub issue ranking neutrality."""
from github_issues_scan import score_issue


def main() -> None:
    base = {
        "title": "A bug causes export to fail",
        "updated_at": "2026-12-02T00:00:00Z",
        "comments": 0,
        "reactions": {"total_count": 0},
        "labels": [],
    }
    contributor_label = {**base, "labels": [{"name": "help wanted"}, {"name": "good first issue"}]}
    engagement = {**base, "comments": 900, "reactions": {"total_count": 500}}
    assert score_issue(base) == score_issue(contributor_label)
    assert score_issue(base) == score_issue(engagement)
    print("ok: contributor labels and engagement do not inflate issue ranking")


if __name__ == "__main__":
    main()
