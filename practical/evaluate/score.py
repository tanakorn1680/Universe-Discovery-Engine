#!/usr/bin/env python3
"""Evaluate step of the Practical Layer (v0.2).

Scores Discover candidates using VISION.md:

- public activity signal (reported separately; never treated as demand)
- a visible gap
- feasibility for a small system in the near term
- a measurable effect if a small tool actually shipped

A high comment count on a stale or huge issue cannot become "pursue".
Every score carries an explicit reason.
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any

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
LARGE_SCOPE_WORDS = (
    "rewrite",
    "from scratch",
    "new language",
    "compiler",
    "runtime",
    "kernel",
    "kubernetes",
)


def _age_days(c: dict[str, Any], now: datetime | None = None) -> int | None:
    if c.get("age_days") is not None:
        return int(c["age_days"])
    raw = c.get("updated_at") or c.get("created_at")
    if not raw:
        return None
    try:
        stamp = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    except ValueError:
        return None
    now = now or datetime.now(timezone.utc)
    return max(0, (now - stamp).days)


@dataclass
class Evaluation:
    title: str
    url: str
    activity_signal_score: float
    gap_score: float
    feasibility_score: float
    impact_score: float
    total: float
    reasons: list[str]
    recommendation: str  # "pursue" | "watch" | "skip"


def evaluate_candidate(c: dict[str, Any], now: datetime | None = None) -> Evaluation:
    title = c.get("title") or ""
    low = title.lower()
    labels = [str(x).lower() for x in c.get("labels", [])]
    comments = int(c.get("comments") or 0)
    reasons: list[str] = []
    age = _age_days(c, now)

    activity = min(10.0, math.log1p(comments) * 1.6)
    if comments >= 20:
        reasons.append(f"Public activity context only: {comments} comments (excluded from opportunity score)")
    elif comments >= 5:
        reasons.append(f"Public activity context only: {comments} comments (excluded from opportunity score)")
    else:
        reasons.append("Low public activity (context only; not evidence of demand)")

    gap = 4.0
    if any(x in labels for x in ("help wanted", "good first issue")):
        # Contributor labels describe repository staffing, not end-user pain.
        reasons.append("Repository seeks a contributor (context only; not user-demand evidence)")
    if any(x in low for x in ("missing", "no support", "not supported", "workaround")):
        gap += 1.5
        reasons.append("Title describes a missing capability")

    feasibility = 5.0
    if any(word in low for word in TOOLING_WORDS):
        feasibility += 2.5
        reasons.append("Scope looks like a small tool or automation")
    if any(word in low for word in LARGE_SCOPE_WORDS):
        feasibility -= 3.0
        reasons.append("Scope looks like a large system change")
    stale = age is not None and age > 365
    if stale:
        feasibility -= 2.0
        activity = max(0.0, activity - 2.0)
        reasons.append(f"No update for {age} days \u2014 treat activity as stale")
    elif age is not None and age <= 60:
        feasibility += 0.5
        reasons.append(f"Updated within {age} days")

    impact = 4.5
    if any(x in labels for x in ("bug", "performance", "security")):
        impact += 1.5
        reasons.append("Labels touch reliability, speed, or security")
    if any(word in low for word in TOOLING_WORDS):
        impact += 1.0
    activity = round(max(0.0, min(10.0, activity)), 1)
    gap = round(max(0.0, min(10.0, gap)), 1)
    feasibility = round(max(0.0, min(10.0, feasibility)), 1)
    impact = round(max(0.0, min(10.0, impact)), 1)
    # Public engagement is deliberately excluded from the opportunity total.
    total = round(0.40 * gap + 0.35 * feasibility + 0.25 * impact, 2)

    if total >= 6.2 and feasibility >= 7.5 and not stale:
        rec = "pursue"
    elif total >= 5.0:
        rec = "watch"
    else:
        rec = "skip"

    return Evaluation(
        title=title[:120],
        url=c.get("url") or "",
        activity_signal_score=activity,
        gap_score=gap,
        feasibility_score=feasibility,
        impact_score=impact,
        total=total,
        reasons=reasons,
        recommendation=rec,
    )


def evaluate_batch(candidates: list[dict], now: datetime | None = None) -> list[dict]:
    results = [asdict(evaluate_candidate(c, now)) for c in candidates]
    results.sort(key=lambda x: x["total"], reverse=True)
    return results


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python score.py <candidates.json>")
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    cands = data.get("candidates", data if isinstance(data, list) else [])
    print(json.dumps(evaluate_batch(cands), ensure_ascii=False, indent=2))
