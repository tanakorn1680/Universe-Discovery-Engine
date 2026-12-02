#!/usr/bin/env python3
"""Deterministic near-duplicate grouping; groups are review aids, not corroboration."""
from __future__ import annotations

import re
from typing import Any
from urllib.parse import urlsplit, urlunsplit

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "can", "do",
    "does", "for", "from", "how", "i", "in", "is", "it", "me", "my", "of",
    "on", "or", "our", "the", "their", "this", "to", "we", "what", "when",
    "where", "why", "with", "you", "your", "ask", "hn", "please", "using",
}


def normalize_url(value: str) -> str:
    parts = urlsplit((value or "").strip())
    if not parts.scheme or not parts.netloc:
        return (value or "").strip().rstrip("/")
    host = parts.netloc.lower()
    path = parts.path.rstrip("/")
    # Query strings identify HN stories; GitHub issue URLs have no meaningful query.
    query = parts.query if "news.ycombinator.com" in host else ""
    return urlunsplit((parts.scheme.lower(), host, path, query, ""))


def tokens(value: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", (value or "").lower())
    return {word for word in words if len(word) > 1 and word not in STOPWORDS}


def similarity(left: dict[str, Any], right: dict[str, Any]) -> tuple[float, float]:
    lt = tokens(str(left.get("title") or ""))
    rt = tokens(str(right.get("title") or ""))
    lb = tokens(str(left.get("title") or "") + " " + str(left.get("body") or ""))
    rb = tokens(str(right.get("title") or "") + " " + str(right.get("body") or ""))
    title_score = len(lt & rt) / len(lt | rt) if lt and rt else 0.0
    text_score = len(lb & rb) / len(lb | rb) if lb and rb else 0.0
    return title_score, text_score


def cluster_candidates(candidates: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, str]]:
    """Return duplicate groups and URL->cluster ID mapping, preserving source records."""
    items = sorted(candidates, key=lambda x: (normalize_url(str(x.get("url") or "")), str(x.get("source") or ""), str(x.get("title") or "")))
    parent = list(range(len(items)))

    def find(index: int) -> int:
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    for i, left in enumerate(items):
        left_url = normalize_url(str(left.get("url") or ""))
        for j in range(i + 1, len(items)):
            right = items[j]
            right_url = normalize_url(str(right.get("url") or ""))
            if left_url and left_url == right_url:
                union(i, j)
                continue
            title_score, text_score = similarity(left, right)
            if title_score >= 0.80 or (text_score >= 0.72 and min(len(tokens(str(left.get("title") or "") + " " + str(left.get("body") or ""))), len(tokens(str(right.get("title") or "") + " " + str(right.get("body") or "")))) >= 5):
                union(i, j)

    groups: dict[int, list[dict[str, Any]]] = {}
    for index, item in enumerate(items):
        groups.setdefault(find(index), []).append(item)

    duplicate_groups: list[dict[str, Any]] = []
    url_to_cluster: dict[str, str] = {}
    for members in groups.values():
        if len(members) < 2:
            continue
        identity = "|".join(sorted(normalize_url(str(x.get("url") or "")) for x in members))
        import hashlib
        cluster_id = "pc-" + hashlib.sha256(identity.encode("utf-8")).hexdigest()[:12]
        records = []
        for item in members:
            url = str(item.get("url") or "")
            if url:
                url_to_cluster[url] = cluster_id
            records.append({
                "source": item.get("source", "unknown"),
                "title": item.get("title", ""),
                "url": url,
                "source_id": item.get("source_id"),
            })
        duplicate_groups.append({
            "cluster_id": cluster_id,
            "member_count": len(records),
            "sources": sorted({str(x["source"]) for x in records}),
            "unique_source_count": len({str(x["source"]) for x in records}),
            "independent_confirmation": "not_established; human review required",
            "members": records,
        })
    duplicate_groups.sort(key=lambda x: x["cluster_id"])
    return duplicate_groups, url_to_cluster
