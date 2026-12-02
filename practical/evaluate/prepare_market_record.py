#!/usr/bin/env python3
"""Prepare a blank market-evidence record for one human-review candidate.

Only the candidate title and source URL are copied. No evidence is inferred.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return (slug[:64].strip("-") or "candidate")


def prepare_record(queue_payload: dict[str, Any], candidate_url: str) -> dict[str, Any]:
    queue = queue_payload.get("review_queue", [])
    if not isinstance(queue, list):
        raise ValueError("review_queue must be a list")
    matches = [
        item for item in queue
        if isinstance(item, dict) and item.get("url") == candidate_url
    ]
    if len(matches) != 1:
        raise ValueError(f"expected exactly one queue candidate for URL; found {len(matches)}")
    item = matches[0]
    if item.get("review_status") != "human_review_required":
        raise ValueError("candidate is not marked for human review")
    if item.get("build_approval") is not False or item.get("market_validated") is not False:
        raise ValueError("candidate carries an unexpected approval/validation state")
    return {
        "schema": 2,
        "candidate": {
            "problem_statement": str(item.get("title") or ""),
            "source_url": candidate_url,
            "retrieved_at": "",
        },
        "evidence": {
            "problem_reproduction": "",
            "independent_user_reports": 0,
            "independent_report_sources": [],
            "frequency_measurement": "",
            "impact_measurement": "",
            "alternatives_reviewed": [],
            "buyer_role": "",
            "proposed_price": 0,
            "willingness_to_pay_evidence": "",
            "source_urls": [],
            "experiment_success_threshold": "",
        },
        "review": {
            "reviewer": "",
            "decision": "pending",
            "notes": "",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parents[1] / "knowledge"
    parser.add_argument("--queue", type=Path, default=root / "human_review_queue.json")
    parser.add_argument("--candidate-url", required=True)
    parser.add_argument("--out-dir", type=Path, default=root / "market_records")
    args = parser.parse_args()
    payload = json.loads(args.queue.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        parser.error("queue JSON root must be an object")
    record = prepare_record(payload, args.candidate_url)
    filename = slugify(record["candidate"]["problem_statement"]) + ".json"
    output = args.out_dir / filename
    if output.exists():
        parser.error(f"refusing to overwrite existing evidence record: {output}")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Prepared blank market-evidence record: {output}")
    print("Evidence fields remain empty; human research and review are required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
