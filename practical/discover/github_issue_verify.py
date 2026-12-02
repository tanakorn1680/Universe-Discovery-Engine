#!/usr/bin/env python3
"""Freshly verify discovered GitHub issues before human review."""
from __future__ import annotations
import json
import os
import urllib.request
from typing import Any


def fetch_issue(api_url: str, token: str | None = None) -> dict[str, Any]:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "Universe-Discovery-Engine/practical"}
    token = token or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(api_url, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def verify_candidates(candidates: list[dict[str, Any]], token: str | None = None) -> list[dict[str, Any]]:
    results = []
    for candidate in candidates:
        item = dict(candidate)
        api_url = item.get("api_url")
        if not api_url:
            item["verification"] = {"checked": False, "status": "missing_api_url"}
            results.append(item)
            continue
        try:
            issue = fetch_issue(str(api_url), token)
            is_pull = bool(issue.get("pull_request"))
            state = issue.get("state")
            item["body"] = (issue.get("body") or "")[:12000]
            item["state"] = state
            item["is_pull_request"] = is_pull
            item["labels"] = [label.get("name", "") for label in issue.get("labels", [])]
            item["comments"] = int(issue.get("comments") or 0)
            item["updated_at"] = issue.get("updated_at")
            item["verification"] = {
                "checked": True,
                "status": "verified",
                "is_open": state == "open" and not is_pull,
                "body_chars": len(issue.get("body") or ""),
                "author": (issue.get("user") or {}).get("login"),
            }
        except Exception as exc:
            item["verification"] = {"checked": False, "status": "verification_error", "error": str(exc)[:300]}
        results.append(item)
    return results
