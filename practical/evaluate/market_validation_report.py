#!/usr/bin/env python3
"""Summarize human-entered market evidence records without inventing evidence."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

from market_validation import evaluate_market_validation

STATUS_LABELS = {
    "insufficient_evidence": "Insufficient evidence",
    "problem_evidence_supported_market_unproven": "Problem evidence supported; market unproven",
    "market_validation_ready_for_human_review": "Ready for human review",
    "invalid_record": "Invalid record",
}


def load_records(records_dir: Path) -> list[dict[str, Any]]:
    results = []
    for path in sorted(records_dir.glob("*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(record, dict):
                raise ValueError("JSON root must be an object")
            evaluation = evaluate_market_validation(record)
            candidate = record.get("candidate")
            if not isinstance(candidate, dict):
                candidate = {}
            review = record.get("review")
            if not isinstance(review, dict):
                review = {}
            results.append({
                "file": path.name,
                "problem_statement": str(candidate.get("problem_statement") or "").strip(),
                "source_url": str(candidate.get("source_url") or "").strip(),
                "status": evaluation["status"],
                "missing": evaluation["missing"],
                "human_approval_required": True,
                "revenue_claim_allowed": False,
                "review_decision": str(review.get("decision") or "pending"),
            })
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
            results.append({
                "file": path.name,
                "problem_statement": "",
                "source_url": "",
                "status": "invalid_record",
                "missing": ["valid_json_object"],
                "error": str(exc),
                "human_approval_required": True,
                "revenue_claim_allowed": False,
                "review_decision": "pending",
            })
    return results


def build_report(records: list[dict[str, Any]]) -> dict[str, Any]:
    counts = Counter(item["status"] for item in records)
    return {
        "schema": 1,
        "record_count": len(records),
        "status_counts": {status: counts.get(status, 0) for status in STATUS_LABELS},
        "records": records,
        "human_approval_required": True,
        "revenue_claim_allowed": False,
        "interpretation": (
            "Evidence completeness only. A ready status permits human review; "
            "it does not prove demand, sales, profitability, or product-market fit."
        ),
    }


def _cell(value: Any) -> str:
    return str(value or "").replace("|", "\\|").replace("\n", " ").strip()


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Market evidence review summary",
        "",
        f"- Records: **{report['record_count']}**",
        "- Human approval required: **yes**",
        "- Revenue claim allowed: **no**",
        "",
        "## Status counts",
        "",
    ]
    for status, label in STATUS_LABELS.items():
        lines.append(f"- {label}: {report['status_counts'].get(status, 0)}")
    lines += ["", "## Records", "", "| File | Problem | Status | Missing evidence |", "|---|---|---|---|"]
    if not report["records"]:
        lines.append("| — | No records found | — | — |")
    for item in report["records"]:
        missing = ", ".join(item["missing"]) or "None"
        label = STATUS_LABELS.get(item["status"], item["status"])
        lines.append(
            f"| {_cell(item['file'])} | {_cell(item['problem_statement']) or '—'} "
            f"| {_cell(label)} | {_cell(missing)} |"
        )
    lines += [
        "",
        report["interpretation"],
        "",
        "Malformed records are listed as invalid; no evidence is inferred or filled in.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parents[1] / "knowledge"
    parser.add_argument("--records-dir", type=Path, default=root / "market_records")
    parser.add_argument("--json-out", type=Path, default=root / "market_validation_latest.json")
    parser.add_argument("--markdown-out", type=Path, default=root / "market_validation_latest.md")
    args = parser.parse_args()

    report = build_report(load_records(args.records_dir))
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.markdown_out.write_text(render_markdown(report), encoding="utf-8")
    print(
        f"Market evidence summary: records={report['record_count']} "
        f"ready={report['status_counts']['market_validation_ready_for_human_review']} "
        f"problem_supported={report['status_counts']['problem_evidence_supported_market_unproven']} "
        f"insufficient={report['status_counts']['insufficient_evidence']} "
        f"invalid={report['status_counts']['invalid_record']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
