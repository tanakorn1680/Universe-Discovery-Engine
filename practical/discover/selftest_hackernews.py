#!/usr/bin/env python3
"""Offline tests for Ask HN candidate normalization."""
from hackernews_scan import to_candidate


def main() -> None:
    candidate = to_candidate({
        "objectID": "12345",
        "title": "Ask HN: How do you automate monthly reports?",
        "story_text": "We spend several hours doing this manually.",
        "num_comments": 12,
        "created_at": "2026-12-01T12:00:00Z",
    })
    assert candidate is not None
    assert candidate["source"] == "hacker_news"
    assert candidate["comments"] == 12
    assert candidate["verification"]["checked"] is False
    assert candidate["url"].endswith("id=12345")
    assert to_candidate({"objectID": "9", "title": "[deleted]", "deleted": True}) is None
    assert to_candidate({"objectID": "11", "title": "Tell HN: This is not a user question"}) is None
    assert to_candidate({"objectID": "10", "title": ""}) is None
    assert to_candidate({"objectID": "12", "title": "Ask HN: What are your favorite books?"}) is None
    # Generic discussion wording must not pass on a stray mention of manual work.
    assert to_candidate({"objectID": "14", "title": "Ask HN: How do you maintain APIs?", "story_text": "Some teams do this manually."}) is None
    assert to_candidate({"objectID": "13", "title": "Ask HN: What is your workaround for repetitive spreadsheet exports?", "story_text": "I spend 4 hours every week doing this manually."}) is not None
    assert to_candidate({"objectID": "15", "title": "Ask HN: What tools do you use?", "story_text": "We waste several hours each week on repetitive exports."}) is not None
    print("ok: Hacker News normalization and unverified-source handling")


if __name__ == "__main__":
    main()
