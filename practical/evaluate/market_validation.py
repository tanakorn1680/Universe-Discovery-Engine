#!/usr/bin/env python3
"""Conservative, human-entered market validation gate.

Public issue counts and engagement never satisfy buyer or willingness-to-pay
requirements. This module evaluates recorded evidence; it does not collect or
invent it.
"""
from __future__ import annotations

from typing import Any
from urllib.parse import urlparse


def _valid_url(value: Any) -> bool:
    try:
        parsed = urlparse(str(value or ""))
        return parsed.scheme == "https" and bool(parsed.netloc)
    except ValueError:
        return False


def _as_count(value: Any) -> int:
    try:
        return max(0, int(value))
    except (TypeError, ValueError, OverflowError):
        return 0


def _as_positive_price(value: Any) -> bool:
    try:
        return float(value) > 0
    except (TypeError, ValueError, OverflowError):
        return False


def evaluate_market_validation(record: dict[str, Any]) -> dict[str, Any]:
    """Return a transparent status and missing evidence; never infer evidence."""
    if not isinstance(record, dict):
        record = {}
    evidence = record.get("evidence") or {}
    if not isinstance(evidence, dict):
        evidence = {}
    alternatives = evidence.get("alternatives_reviewed")
    if not isinstance(alternatives, list):
        alternatives = []
    source_urls = evidence.get("source_urls")
    if not isinstance(source_urls, list):
        source_urls = []
    checks = {
        "problem_reproduced": bool(evidence.get("problem_reproduction")),
        "independent_reports": _as_count(evidence.get("independent_user_reports")) >= 2,
        "measured_frequency": bool(evidence.get("frequency_measurement")),
        "measured_impact": bool(evidence.get("impact_measurement")),
        "alternatives_reviewed": len(alternatives) >= 1,
        "buyer_identified": bool(evidence.get("buyer_role")),
        "price_recorded": _as_positive_price(evidence.get("proposed_price")),
        "willingness_to_pay": bool(evidence.get("willingness_to_pay_evidence")),
        "source_urls": bool(source_urls) and all(_valid_url(url) for url in source_urls),
        "experiment_threshold": bool(evidence.get("experiment_success_threshold")),
    }
    missing = [name for name, passed in checks.items() if not passed]

    # Market validation requires an explicit buyer, price, and concrete WTP
    # evidence in addition to evidence that the problem exists and matters.
    if all(checks.values()):
        status = "market_validation_ready_for_human_review"
    elif all(checks[k] for k in (
        "problem_reproduced", "independent_reports", "measured_frequency",
        "measured_impact", "alternatives_reviewed", "source_urls",
    )):
        status = "problem_evidence_supported_market_unproven"
    else:
        status = "insufficient_evidence"

    return {
        "status": status,
        "checks": checks,
        "missing": missing,
        "human_approval_required": True,
        "revenue_claim_allowed": False,
        "interpretation": (
            "Evidence completeness only. Even a ready status is not proof of "
            "sales, profitability, or product-market fit."
        ),
    }
