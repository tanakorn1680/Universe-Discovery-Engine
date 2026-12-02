#!/usr/bin/env python3
"""Offline tests for the conservative human-review queue."""
from human_review_queue import build_queue, render_markdown


def test_only_verified_open_and_evidence_supported_candidates_enter_queue():
    payload = {"timestamp": "2026-12-02T00:00:00Z", "evaluations": [
        {"title": "Valid candidate", "url": "https://example.com/1", "source": "github",
         "recommendation": "watch", "total": 5.7, "gap_score": 5, "feasibility_score": 7,
         "impact_score": 6, "verification": {"is_open": True},
         "problem_evidence": {"evidence_categories": 3}},
        {"title": "Closed", "url": "https://example.com/2", "recommendation": "watch",
         "verification": {"is_open": False}, "problem_evidence": {"evidence_categories": 5}},
        {"title": "Weak", "url": "https://example.com/3", "recommendation": "watch",
         "verification": {"is_open": True}, "problem_evidence": {"evidence_categories": 1}},
        {"title": "Skipped", "url": "https://example.com/4", "recommendation": "skip",
         "verification": {"is_open": True}, "problem_evidence": {"evidence_categories": 5}},
    ]}
    report = build_queue(payload)
    assert report["review_queue_count"] == 1
    assert report["review_queue"][0]["title"] == "Valid candidate"
    assert report["review_queue"][0]["build_approval"] is False
    assert report["review_queue"][0]["independent_confirmation_status"] == "not_assessed"
    assert report["review_queue"][0]["market_validation_status"] == "unverified"
    assert "not independent confirmations" in report["review_queue"][0]["evidence_interpretation"]
    assert report["market_validation_claim_allowed"] is False
    assert report["independent_confirmation_status"] == "not_assessed"
    assert report["excluded_counts"]["not_verified_open"] == 1
    assert report["excluded_counts"]["weak_problem_evidence"] == 1
    assert report["excluded_counts"]["skipped"] == 1
    assert "No automatic prototype creation" in render_markdown(report)


def test_empty_and_malformed_payloads_fail_closed():
    report = build_queue({"evaluations": [None, {"recommendation": "watch"}]})
    assert report["review_queue_count"] == 0
    assert report["build_approval_granted"] is False
    assert report["excluded_counts"]["malformed"] == 1
    assert report["excluded_counts"]["not_verified_open"] == 1


if __name__ == "__main__":
    test_only_verified_open_and_evidence_supported_candidates_enter_queue()
    test_empty_and_malformed_payloads_fail_closed()
    print("ok: human review queue admits only verified-open evidence-supported candidates")
