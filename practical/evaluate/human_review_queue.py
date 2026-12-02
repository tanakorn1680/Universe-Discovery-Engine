#!/usr/bin/env python3
"""Build a conservative human-review queue from a discovery cycle.

This is a triage aid, not a market or prototype approval system.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def build_queue(payload: dict[str, Any]) -> dict[str, Any]:
    evaluations = payload.get("evaluations", [])
    if not isinstance(evaluations, list):
        evaluations = []
    queue = []
    excluded = {"skipped": 0, "not_verified_open": 0, "weak_problem_evidence": 0, "malformed": 0}
    for item in evaluations:
        if not isinstance(item, dict):
            excluded["malformed"] += 1
            continue
        if item.get("recommendation") == "skip":
            excluded["skipped"] += 1
            continue
        verification = item.get("verification")
        evidence = item.get("problem_evidence")
        if not isinstance(verification, dict) or verification.get("is_open") is not True:
            excluded["not_verified_open"] += 1
            continue
        if not isinstance(evidence, dict):
            excluded["malformed"] += 1
            continue
        try:
            evidence_count = max(0, int(evidence.get("evidence_categories", 0)))
            feasibility = float(item.get("feasibility_score", 0))
            impact = float(item.get("impact_score", 0))
            gap = float(item.get("gap_score", 0))
            total = float(item.get("total", 0))
        except (TypeError, ValueError, OverflowError):
            excluded["malformed"] += 1
            continue
        if evidence_count < 2:
            excluded["weak_problem_evidence"] += 1
            continue
        # Rank only items that are freshly verified open and have multiple
        # textual evidence categories. This is not a probability or demand score.
        review_score = round(0.45 * evidence_count + 0.25 * feasibility + 0.20 * impact + 0.10 * gap, 2)
        queue.append({
            "title": str(item.get("title") or "")[:160],
            "url": str(item.get("url") or ""),
            "source": str(item.get("source") or "unknown"),
            "recommendation": str(item.get("recommendation") or "watch"),
            "evidence_categories": evidence_count,
            "evidence_interpretation": "textual clues extracted from one source record; not independent confirmations",
            "independent_confirmation_status": "not_assessed",
            "market_validation_status": "unverified",
            "feasibility_score": feasibility,
            "impact_score": impact,
            "gap_score": gap,
            "original_triage_score": total,
            "review_priority_score": review_score,
            "review_status": "human_review_required",
            "required_next_steps": [
                "Read the full source discussion and reproduce the problem independently.",
                "Identify affected user types and obtain independent confirmations outside this issue.",
                "Measure frequency and user impact; record the method and raw observations.",
                "Review existing products, built-in features, and workarounds.",
                "Define a small prototype experiment and measurable pass/fail threshold.",
                "Validate buyer, budget, price, and willingness to pay before any commercial claim.",
            ],
            "build_approval": False,
            "market_validated": False,
        })
    queue.sort(key=lambda x: (x["review_priority_score"], x["original_triage_score"]), reverse=True)
    return {
        "schema": 1,
        "source_run_timestamp": payload.get("timestamp"),
        "candidate_count": len(evaluations),
        "review_queue_count": len(queue),
        "excluded_counts": excluded,
        "review_queue": queue,
        "human_approval_required": True,
        "build_approval_granted": False,
        "market_validation_claim_allowed": False,
        "score_note": (
            "Review priority is a deterministic sorting aid based on textual evidence "
            "coverage and heuristic dimensions. Evidence categories come from one source "
            "record and are not independent confirmations. The score is not demand, "
            "confidence, revenue, or product-readiness evidence."
        ),
        "independent_confirmation_status": "not_assessed",
        "market_validation_status": "unverified",
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Human review queue",
        "",
        f"- Source cycle: {report.get('source_run_timestamp') or 'unknown'}",
        f"- Candidates evaluated: {report['candidate_count']}",
        f"- Items eligible for human review: {report['review_queue_count']}",
        "- Build approval granted: **no**",
        "- Market validation claim allowed: **no**",
        "",
        "Priority is for review order only; it does not authorize building or prove demand.",
        "Evidence categories are textual clues from one source record, not independent user confirmations.",
        "Independent confirmations, buyer identity, budget, and willingness to pay remain unassessed.",
        "",
        "## Queue",
        "",
        "| Priority | Evidence | Candidate | Source |",
        "|---:|---:|---|---|",
    ]
    if not report["review_queue"]:
        lines.append("| — | — | No candidates currently meet the review gate | — |")
    for item in report["review_queue"]:
        title = item["title"].replace("|", "\\|").replace("\n", " ")
        url = item["url"]
        label = f"[{title}]({url})" if url.startswith("https://") else title
        lines.append(f"| {item['review_priority_score']:.2f} | {item['evidence_categories']}/5 | {label} | {item['source']} |")
    lines += ["", "## Required human checks", ""]
    for step in [
        "Reproduce the problem independently.",
        "Confirm affected users with independent sources.",
        "Measure frequency and impact.",
        "Compare existing alternatives.",
        "Define a small experiment with a pass/fail threshold.",
        "Validate buyer and willingness to pay before commercial claims.",
    ]:
        lines.append(f"- {step}")
    lines += ["", "No automatic prototype creation, external contact, purchase, merge, or deployment is authorized.", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parents[1] / "knowledge"
    parser.add_argument("--input", type=Path, default=root / "latest.json")
    parser.add_argument("--json-out", type=Path, default=root / "human_review_queue.json")
    parser.add_argument("--markdown-out", type=Path, default=root / "human_review_queue.md")
    args = parser.parse_args()
    payload = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        parser.error("input JSON root must be an object")
    report = build_queue(payload)
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.markdown_out.write_text(render_markdown(report), encoding="utf-8")
    print(f"Human review queue: candidates={report['candidate_count']} eligible={report['review_queue_count']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
