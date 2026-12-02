#!/usr/bin/env python3
"""Evaluate step of the Practical Layer.

Takes candidate problems (from Discover) and scores them according to the principles in VISION.md:

- Evidence of real demand
- Gap in existing solutions
- Feasibility with limited resources
- Measurable impact potential
- Preference for improving existing things over pure novelty when impact is higher

This is deliberately simple and transparent. Every score has an explicit reason.
"""

from __future__ import annotations
import json
from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class Evaluation:
    title: str
    url: str
    demand_score: float          # 0-10
    gap_score: float             # 0-10
    feasibility_score: float     # 0-10
    impact_score: float          # 0-10
    total: float
    reasons: list[str]
    recommendation: str          # "pursue" | "watch" | "skip"


def evaluate_candidate(c: dict[str, Any]) -> Evaluation:
    """Heuristic evaluator. Designed to be replaced by better evidence later."""
    title = c.get("title") or ""
    labels = [x.lower() for x in c.get("labels", [])]
    comments = c.get("comments") or 0
    score_from_discover = c.get("score") or 0

    reasons = []

    # Demand
    demand = min(10.0, comments / 30.0 + (3.0 if score_from_discover > 100 else 0))
    if comments >= 50:
        reasons.append(f"High engagement ({comments} comments)")
    elif comments >= 10:
        reasons.append(f"Moderate engagement ({comments} comments)")
    else:
        reasons.append("Low engagement so far")

    # Gap (very rough)
    gap = 5.0
    if any(x in labels for x in ["help wanted", "good first issue"]):
        gap += 2.0
        reasons.append("Explicitly seeking help")
    if any(x in title.lower() for x in ["missing", "no support", "not supported", "workaround"]):
        gap += 1.5
        reasons.append("Title suggests missing capability")

    # Feasibility (prefer things that look like tooling / automation / data)
    feasibility = 6.0
    if any(x in title.lower() for x in ["script", "tool", "cli", "api", "bot", "automate", "pipeline"]):
        feasibility += 2.0
        reasons.append("Looks like a tooling / automation opportunity")
    if any(x in title.lower() for x in ["rewrite", "from scratch", "new language"]):
        feasibility -= 2.0
        reasons.append("Possibly large rewrite — lower near-term feasibility")

    # Impact potential
    impact = 5.0
    if comments > 100:
        impact += 2.0
    if any(x in labels for x in ["bug", "performance", "security"]):
        impact += 1.5
        reasons.append("Touches reliability / security / performance")

    total = round(0.30 * demand + 0.25 * gap + 0.25 * feasibility + 0.20 * impact, 2)

    if total >= 7.0:
        rec = "pursue"
    elif total >= 5.0:
        rec = "watch"
    else:
        rec = "skip"

    return Evaluation(
        title=title[:120],
        url=c.get("url") or "",
        demand_score=round(demand, 1),
        gap_score=round(gap, 1),
        feasibility_score=round(feasibility, 1),
        impact_score=round(impact, 1),
        total=total,
        reasons=reasons,
        recommendation=rec,
    )


def evaluate_batch(candidates: list[dict]) -> list[dict]:
    results = [asdict(evaluate_candidate(c)) for c in candidates]
    results.sort(key=lambda x: x["total"], reverse=True)
    return results


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python score.py <candidates.json>")
        sys.exit(1)
    with open(sys.argv[1]) as f:
        data = json.load(f)
    cands = data.get("candidates", data if isinstance(data, list) else [])
    ranked = evaluate_batch(cands)
    print(json.dumps(ranked, ensure_ascii=False, indent=2))
