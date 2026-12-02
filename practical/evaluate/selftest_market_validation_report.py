#!/usr/bin/env python3
"""Offline tests for multi-record market evidence reporting."""
import json
import tempfile
from pathlib import Path

from market_validation_report import build_report, load_records, render_markdown


def test_empty_directory():
    with tempfile.TemporaryDirectory() as tmp:
        report = build_report(load_records(Path(tmp)))
    assert report["record_count"] == 0
    assert report["human_approval_required"] is True
    assert report["revenue_claim_allowed"] is False


def test_mixed_records_and_invalid_json():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "a-incomplete.json").write_text(json.dumps({
            "candidate": {"problem_statement": "Intermittent sync failure"},
            "evidence": {},
        }), encoding="utf-8")
        (root / "b-invalid.json").write_text("{broken", encoding="utf-8")
        (root / "c-problem.json").write_text(json.dumps({
            "candidate": {"problem_statement": "Repeated export failure"},
            "evidence": {
                "problem_reproduction": "Reproduced",
                "independent_user_reports": 2,
                "independent_report_sources": [
                    "https://example.com/report-a",
                    "https://example.org/report-b",
                ],
                "frequency_measurement": "Daily",
                "impact_measurement": "30 minutes",
                "alternatives_reviewed": ["Manual workaround"],
                "source_urls": ["https://example.com/evidence"],
            },
        }), encoding="utf-8")
        report = build_report(load_records(root))

    assert report["record_count"] == 3
    assert report["status_counts"]["invalid_record"] == 1
    assert report["status_counts"]["insufficient_evidence"] == 1
    assert report["status_counts"]["problem_evidence_supported_market_unproven"] == 1
    assert all(item["revenue_claim_allowed"] is False for item in report["records"])
    markdown = render_markdown(report)
    assert "Intermittent sync failure" in markdown
    assert "Malformed records are listed as invalid" in markdown


if __name__ == "__main__":
    test_empty_directory()
    test_mixed_records_and_invalid_json()
    print("ok: market evidence report handles empty, incomplete, supported, and invalid records")
