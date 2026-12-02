#!/usr/bin/env python3
"""Offline tests for the conservative market-validation gate."""
from market_validation import evaluate_market_validation


def test_empty_record_fails_closed():
    result = evaluate_market_validation({})
    assert result["status"] == "insufficient_evidence"
    assert len(result["missing"]) == 10
    assert result["revenue_claim_allowed"] is False


def test_problem_evidence_needs_two_distinct_report_sources():
    base = {
        "problem_reproduction": "Reproduced on current release",
        "independent_user_reports": 3,
        "frequency_measurement": "Observed 4 times in 2 days",
        "impact_measurement": "Each incident costs about 30 minutes",
        "alternatives_reviewed": ["Built-in workaround"],
        "source_urls": ["https://example.com/report"],
    }
    result = evaluate_market_validation({"evidence": base})
    assert result["status"] == "insufficient_evidence"
    assert result["checks"]["independent_reports"] is False
    base["independent_report_sources"] = [
        "https://example.com/user-a", "https://example.com/user-a"
    ]
    result = evaluate_market_validation({"evidence": base})
    assert result["checks"]["independent_reports"] is False
    base["independent_report_sources"].append("https://example.org/user-b")
    result = evaluate_market_validation({"evidence": base})
    assert result["status"] == "problem_evidence_supported_market_unproven"
    assert result["checks"]["buyer_identified"] is False
    assert result["revenue_claim_allowed"] is False


def test_complete_record_only_opens_human_review():
    record = {"evidence": {
        "problem_reproduction": "Reproduced with documented steps",
        "independent_user_reports": 2,
        "independent_report_sources": [
            "https://example.com/interview-1", "https://example.org/interview-2"
        ],
        "frequency_measurement": "Daily over one week",
        "impact_measurement": "Measured 5 staff-hours/week",
        "alternatives_reviewed": ["Competitor A", "Manual workaround"],
        "buyer_role": "Operations manager",
        "proposed_price": 19,
        "willingness_to_pay_evidence": "Buyer explicitly agreed to paid pilot discussion",
        "source_urls": ["https://example.com/interview-notes"],
        "experiment_success_threshold": "Reduce task time by 50% in a 2-week pilot",
    }}
    result = evaluate_market_validation(record)
    assert result["status"] == "market_validation_ready_for_human_review"
    assert result["human_approval_required"] is True
    assert result["human_independence_review_required"] is True
    assert result["revenue_claim_allowed"] is False


def test_malformed_values_fail_closed_without_crashing():
    result = evaluate_market_validation({"evidence": {
        "independent_user_reports": "many",
        "independent_report_sources": "not a list",
        "proposed_price": "free-ish",
        "alternatives_reviewed": "competitor list",
        "source_urls": "https://example.com",
    }})
    assert result["status"] == "insufficient_evidence"
    assert result["checks"]["independent_reports"] is False
    assert result["checks"]["price_recorded"] is False
    assert result["checks"]["alternatives_reviewed"] is False
    assert result["checks"]["source_urls"] is False


def test_invalid_source_url_blocks_validation():
    result = evaluate_market_validation({"evidence": {
        "problem_reproduction": "yes",
        "independent_user_reports": 2,
        "independent_report_sources": [
            "javascript:alert(1)", "https://example.com/valid"
        ],
        "frequency_measurement": "daily",
        "impact_measurement": "2 hours",
        "alternatives_reviewed": ["manual"],
        "buyer_role": "owner",
        "proposed_price": 10,
        "willingness_to_pay_evidence": "explicit paid pilot request",
        "source_urls": ["javascript:alert(1)"],
        "experiment_success_threshold": "under 1 minute",
    }})
    assert result["status"] != "market_validation_ready_for_human_review"
    assert "source_urls" in result["missing"]
    assert result["checks"]["independent_reports"] is False


if __name__ == "__main__":
    test_empty_record_fails_closed()
    test_problem_evidence_needs_two_distinct_report_sources()
    test_complete_record_only_opens_human_review()
    test_invalid_source_url_blocks_validation()
    test_malformed_values_fail_closed_without_crashing()
    print("ok: market validation requires distinct report sources and human independence review")
