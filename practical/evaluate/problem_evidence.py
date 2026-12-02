#!/usr/bin/env python3
"""Extract explainable problem evidence from issue text; never claim market validation."""
from __future__ import annotations
import re
from typing import Any

SIGNALS = {
    "symptom": (r"\b(error|fail(?:s|ed|ure)?|broken|crash(?:es|ed)?|cannot|can't|unable|incorrect|unexpected)\b",),
    "workaround": (r"\b(workaround|manually|manual step|temporary fix|work around)\b",),
    "frequency": (r"\b(always|often|every time|daily|weekly|frequently|repeatedly)\b",),
    "impact": (r"\b(block(?:s|ed)?|prevent(?:s|ed)?|lost time|waste(?:s|d)?|slow(?:s|er)?|unusable|production)\b",),
    "request": (r"\b(please add|feature request|would be useful|need(?:s)? support|request(?:ing)?)\b",),
}
NEGATIVE = (
    r"\b(fixed|resolved|already implemented|closing this|this is a duplicate)\b",
    r"\bduplicate of #\d+\b",
)


def extract_problem_evidence(candidate: dict[str, Any]) -> dict[str, Any]:
    title = str(candidate.get("title") or "")
    body = str(candidate.get("body") or "")
    text = (title + "\n" + body).lower()
    found: dict[str, list[str]] = {}
    for category, patterns in SIGNALS.items():
        matches = []
        for pattern in patterns:
            matches.extend(re.findall(pattern, text, flags=re.IGNORECASE))
        if matches:
            found[category] = sorted(set(str(x).lower() for x in matches))[:8]
    negative = any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in NEGATIVE)
    # This is an evidence coverage count, not a probability or demand score.
    coverage = sum(1 for key in ("symptom", "workaround", "frequency", "impact", "request") if key in found)
    return {
        "signals": found,
        "evidence_categories": coverage,
        "has_negative_context": negative,
        "needs_human_validation": True,
        "interpretation": "textual clues only; verify affected users, frequency, cost, and existing alternatives manually",
    }
