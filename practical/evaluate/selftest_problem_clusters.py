#!/usr/bin/env python3
"""Offline tests for deterministic cross-source duplicate grouping."""
from problem_clusters import cluster_candidates


def main() -> None:
    candidates = [
        {"source": "github", "title": "Automate monthly CSV report export", "body": "Manual monthly CSV report export takes hours.", "url": "https://github.com/acme/app/issues/1"},
        {"source": "hacker_news", "title": "Monthly CSV report export automation", "body": "Manual monthly CSV report export takes hours.", "url": "https://news.ycombinator.com/item?id=123", "source_id": "123"},
        {"source": "github", "title": "GPU driver crashes after sleep on Linux", "body": "The graphics driver crashes after resuming from suspend.", "url": "https://github.com/acme/kernel/issues/2"},
        {"source": "github", "title": "Same report automation issue", "body": "Duplicate reference", "url": "https://github.com/acme/app/issues/1"},
        {"source": "github", "title": "plugin: Jenkins (jenkins)", "body": "Add monitoring plugin integration for Jenkins with configuration options.", "url": "https://github.com/acme/monitor/issues/10"},
        {"source": "github", "title": "plugin: Grafana (grafana)", "body": "Add monitoring plugin integration for Grafana with configuration options.", "url": "https://github.com/acme/monitor/issues/11"},
        {"source": "github", "title": "[Feature Request]: mw group list", "body": "Add a command to list groups.", "url": "https://github.com/acme/cli/issues/22"},
        {"source": "github", "title": "[Feature Request]: mw skin list", "body": "Add a command to list skins.", "url": "https://github.com/acme/cli/issues/24"},
    ]
    groups, mapping = cluster_candidates(candidates)
    assert len(groups) == 1, groups
    group = groups[0]
    assert group["member_count"] == 3
    assert group["unique_source_count"] == 2
    assert group["independent_confirmation"].startswith("not_established")
    assert mapping["https://github.com/acme/app/issues/1"] == group["cluster_id"]
    assert len(group["members"]) == 3
    print("ok: duplicate grouping, unrelated separation, and source provenance")


if __name__ == "__main__":
    main()
