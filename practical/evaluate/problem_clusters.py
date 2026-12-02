#!/usr/bin/env python3
"""Deterministic near-duplicate grouping; groups are review aids, not corroboration."""
from __future__ import annotations

import hashlib
import re
from typing import Any
from urllib.parse import urlsplit, urlunsplit

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "can", "do",
    "does", "for", "from", "how", "i", "in", "is", "it", "me", "my", "of",
    "on", "or", "our", "the", "their", "this", "to", "we", "what", "when",
    "where", "why", "with", "you", "your", "ask", "hn", "please", "using",
    "feature", "request", "plugin", "integration",
}


def normalize_url(value: str) -> str:
    parts = urlsplit((value or "").strip())
    if not parts.scheme or not parts.netloc:
        return (value or "").strip().rstrip("/")
    host = parts.netloc.lower()
    path = parts.path.rstrip("/")
    query = parts.query if "news.ycombinator.com" in host else ""
    return urlunsplit((parts.scheme.lower(), host, path, query, ""))


def tokens(value: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", (value or "").lower())
    return {word for word in words if len(word) > 1 and word not in STOPWORDS}


def overlap(left: set[str], right: set[str]) -> tuple[int, float]:
    shared = len(left & right)
    return shared, shared / min(len(left), len(right)) if left and right else 0.0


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
        left_title = tokens(str(left.get("title") or ""))
        left_text = tokens(str(left.get("title") or "") + " " + str(left.get("body") or ""))
        for j in range(i + 1, len(items)):
            right = items[j]
            right_url = normalize_url(str(right.get("url") or ""))
            if left_url and left_url == right_url:
                union(i, j)
                continue
            right_title = tokens(str(right.get("title") or ""))
            right_text = tokens(str(right.get("title") or "") + " " + str(right.get("body") or ""))
            title_shared, title_overlap = overlap(left_title, right_title)
            text_shared, text_overlap = overlap(left_text, right_text)
            # Within one repository, generic/template descriptions often repeat
            # across distinct integrations. Require title similarity there.
            left_repo = urlsplit(left_url).path.strip("/").split("/")[:2]
            right_repo = urlsplit(right_url).path.strip("/").split("/")[:2]
            same_repo = "github.com" in urlsplit(left_url).netloc and left_repo == right_repo
            title_match = title_shared >= 3 and title_overlap >= 0.65
            text_match = text_shared >= 5 and text_overlap >= 0.65
            if title_match or (text_match and not same_repo):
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
