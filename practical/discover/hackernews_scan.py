#!/usr/bin/env python3
"""Discover public Ask HN discussions through the official Algolia HN Search API."""
from __future__ import annotations

import json
import urllib.parse
import urllib.request
from typing import Any

BASE = "https://hn.algolia.com/api/v1/search_by_date"


def search_ask_hn(query: str, limit: int = 10) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({
        "tags": "ask_hn",
        "query": query,
        "hitsPerPage": min(max(int(limit), 1), 50),
    })
    request = urllib.request.Request(
        f"{BASE}?{params}",
        headers={"User-Agent": "Universe-Discovery-Engine/1.0"},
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
    return {
        "title": title[:300],
        "body": story[:12000],
        "url": f"https://news.ycombinator.com/item?id={object_id}",
        "source": "hacker_news",
        "source_id": object_id,
        "comments": int(hit.get("num_comments") or 0),
        "labels": ["ask_hn"],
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
    for query in ("workflow", "automation", "manual process"):
        for hit in search_ask_hn(query, limit_per_query):
            candidate = to_candidate(hit)
            if candidate:
                candidates[candidate["source_id"]] = candidate
    return list(candidates.values())


if __name__ == "__main__":
    print(json.dumps(discover(), ensure_ascii=False, indent=2))
