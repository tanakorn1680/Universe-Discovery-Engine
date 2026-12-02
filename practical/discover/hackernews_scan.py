#!/usr/bin/env python3
"""Discover public Ask HN discussions through the official Algolia HN Search API."""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from typing import Any

BASE = "https://hn.algolia.com/api/v1/search_by_date"
# Topic terms alone are not enough: require a concrete friction statement too.
PROBLEM_TERMS = (
    "broken", "pain", "manual", "repetitive", "tedious", "workaround", "expensive",
    "slow", "missing", "frustrating", "bottleneck", "unreliable",
    "time-consuming", "error-prone", "painful",
)
PAIN_PATTERNS = (
    re.compile(r"\b(?:i|we)\s+(?:have to|need to|spend|waste|lose|struggle|keep|still|cannot|can't)\b"),
    re.compile(r"\b(?:takes|taking)\s+(?:me|us|about|around)?\s*\d+\s+(?:minutes?|hours?|days?|weeks?)\b"),
    re.compile(r"\b(?:every day|every week|daily|weekly)\b.{0,100}\b(?:manual|hours?|repetitive|tedious|workaround|broken)\b"),
)


def has_problem_signal(title: str, body: str) -> bool:
    text = f"{title} {body}".lower()
    topic_signal = any(term in text for term in PROBLEM_TERMS)
    concrete_pain = any(pattern.search(text) for pattern in PAIN_PATTERNS)
    return topic_signal and concrete_pain


def search_ask_hn(query: str, limit: int = 10) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({
        "tags": "ask_hn",
        "query": query,
        "hitsPerPage": min(max(int(limit), 1), 50),
    })
    request = urllib.request.Request(
        f"{BASE}?{params}",
        headers={"User-Agent": "Practical-Discovery-Innovation-Engine/1.0"},
    )
    with urllib.request.urlopen(request, timeout=25) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return payload.get("hits", [])


def to_candidate(hit: dict[str, Any]) -> dict[str, Any] | None:
    title = (hit.get("title") or "").strip()
    story = (hit.get("story_text") or "").strip()
    object_id = str(hit.get("objectID") or "").strip()
    if not title.lower().startswith("ask hn:") or not object_id or hit.get("story_deleted") or hit.get("deleted"):
        return None
    if not has_problem_signal(title, story):
        return None
    return {
        "title": title[:300],
        "body": story[:12000],
        "url": f"https://news.ycombinator.com/item?id={object_id}",
        "source": "hacker_news",
        "source_id": object_id,
        "comments": int(hit.get("num_comments") or 0),
        "labels": ["ask_hn"],
        "intake_quality": "topic_and_concrete_friction_signal",
        "intake_note": "Keyword and explicit friction-pattern match; not verified demand.",
        "created_at": hit.get("created_at"),
        "updated_at": hit.get("updated_at") or hit.get("created_at"),
        "verification": {
            "checked": False,
            "status": "public_discussion_not_independently_verified",
            "is_open": None,
        },
    }


def discover(limit_per_query: int = 10) -> list[dict[str, Any]]:
    candidates: dict[str, dict[str, Any]] = {}
    # Search problem-oriented language rather than broad Ask HN discussions.
    for query in ("manual process", "workaround", "frustrating", "repetitive task", "spreadsheet", "time consuming", "expensive workflow"):
        for hit in search_ask_hn(query, limit_per_query):
            candidate = to_candidate(hit)
            if candidate:
                candidates[candidate["source_id"]] = candidate
    return list(candidates.values())


if __name__ == "__main__":
    print(json.dumps(discover(), ensure_ascii=False, indent=2))
