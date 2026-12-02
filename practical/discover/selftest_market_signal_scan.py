#!/usr/bin/env python3
"""Offline tests for conservative market-signal extraction."""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("market_signal_scan", ROOT / "practical" / "discover" / "market_signal_scan.py")
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_requires_multiple_signal_types() -> None:
    assert MODULE.classify({"objectID": "1", "title": "Broken export", "story_text": "This is broken"}) is None
    row = MODULE.classify({"objectID": "2", "title": "What do you pay for project management?", "story_text": "Looking for an alternative to our paid subscription."})
    assert row is not None
    assert "explicit_payment_language" in row["signal_types"]
    assert row["willingness_to_pay_proven"] is False
    assert row["human_review_required"] is True


def test_deleted_and_missing_ids_rejected() -> None:
    assert MODULE.classify({"title": "Paid tool alternative", "story_text": "Looking for a replacement and pay monthly"}) is None
    assert MODULE.classify({"objectID": "3", "title": "Paid tool alternative", "story_text": "Looking for a replacement and pay monthly", "deleted": True}) is None


def test_show_hn_is_competitor_signal_not_buyer_lead() -> None:
    report = MODULE.build_report({"q": [{"objectID": "5", "title": "Show HN: New paid time tracker", "story_text": "I built a replacement for Harvest and charge a monthly subscription."}]})
    assert report["signal_count"] == 0
    assert report["competitor_or_product_launch_count"] == 1
    assert report["competitor_or_product_launches"][0]["lead_type"] == "competitor_or_product_launch"


def test_founder_validation_is_not_buyer_demand() -> None:
    row = MODULE.classify({"objectID": "6", "title": "Ask HN: Do Bexio users need this integration?", "story_text": "I'm exploring building a tool. Solution idea: automate invoices instead of manual exports. Not selling anything yet. Is this actually a pain point? Fair pricing for Swiss market? Looking for users to validate."})
    assert row is not None
    assert row["lead_type"] == "founder_market_validation"
    report = MODULE.build_report({"q": [{"objectID": "6", "title": "Ask HN: Do Bexio users need this integration?", "story_text": "I'm exploring building a tool. Solution idea: automate invoices instead of manual exports. Not selling anything yet. Is this actually a pain point? Fair pricing for Swiss market? Looking for users to validate."}]})
    assert report["signal_count"] == 0
    assert report["founder_market_validation_count"] == 1


def test_promotional_post_is_not_buyer_demand() -> None:
    row = MODULE.classify({"objectID": "7", "title": "Notion Mail Alternative", "story_text": "I was using a paid Notion Mail subscription for my small business. Looking for an alternative. Check them out, this app is a game changer for workflows."})
    assert row is not None
    assert row["lead_type"] == "promotional_or_vendor_post"
    report = MODULE.build_report({"q": [{"objectID": "7", "title": "Notion Mail Alternative", "story_text": "I was using a paid Notion Mail subscription for my small business. Looking for an alternative. Check them out, this app is a game changer for workflows."}]})
    assert report["signal_count"] == 0
    assert report["promotional_or_vendor_post_count"] == 1


def test_report_never_claims_payment_proof() -> None:
    report = MODULE.build_report({"q": [{"objectID": "4", "title": "What do you pay for?", "story_text": "Looking for a paid alternative to this tool."}]}, "2026-12-02T00:00:00+00:00")
    assert report["signal_count"] == 1
    assert report["competitor_or_product_launch_count"] == 0
    assert report["willingness_to_pay_proven"] is False
    assert report["signals"][0]["human_review_required"] is True


if __name__ == "__main__":
    test_requires_multiple_signal_types()
    test_deleted_and_missing_ids_rejected()
    test_show_hn_is_competitor_signal_not_buyer_lead()
    test_founder_validation_is_not_buyer_demand()
    test_promotional_post_is_not_buyer_demand()
    test_report_never_claims_payment_proof()
    print("ok: market signal scan separates buyer leads, founder validation, promotions, and launches")
