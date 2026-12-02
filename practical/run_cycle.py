#!/usr/bin/env python3
"""Run one auditable Discover -> Evaluate cycle and persist its outputs."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "practical"))

from discover.github_issues_scan import search_issues, select_candidates  # noqa: E402
from discover.github_issue_verify import verify_candidates  # noqa: E402
from discover.hackernews_scan import discover as discover_hackernews  # noqa: E402
from evaluate.score import evaluate_batch  # noqa: E402
from evaluate.problem_evidence import extract_problem_evidence  # noqa: E402
from evaluate.problem_clusters import cluster_candidates  # noqa: E402

EVENTS = ROOT / "practical" / "experiments" / "events.jsonl"
KNOWLEDGE = ROOT / "practical" / "knowledge"
RUNS = ROOT / "practical" / "experiments" / "runs"


def canonical(value: dict[str, Any]) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def append_event(payload: dict[str, Any]) -> str:
    EVENTS.parent.mkdir(parents=True, exist_ok=True)
    previous = "0" * 64
    if EVENTS.exists():
        with EVENTS.open("r", encoding="utf-8") as stream:
            for line_no, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                row = json.loads(line)
                claimed = row.pop("event_hash", None)
                if row.get("previous_hash") != previous:
                    raise RuntimeError(f"event chain broken at line {line_no}: previous_hash mismatch")
                actual = hashlib.sha256(canonical(row)).hexdigest()
                if claimed != actual:
                    raise RuntimeError(f"event chain broken at line {line_no}: hash mismatch")
                previous = claimed
    event = {"schema": 1, "previous_hash": previous, **payload}
    digest = hashlib.sha256(canonical(event)).hexdigest()
    record = {**event, "event_hash": digest}
    with EVENTS.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    return digest


def apply_evidence_policy(item: dict[str, Any], evidence: dict[str, Any]) -> dict[str, Any]:
    """Fail closed when textual evidence is too weak or suggests resolution."""
    result = dict(item)
    result["reasons"] = list(item.get("reasons") or [])
    count = int(evidence.get("evidence_categories", 0))
    if evidence.get("has_negative_context"):
        result["recommendation"] = "skip"
        result["reasons"].append("Text contains possible resolution or duplicate context; exclude pending manual review")
    elif count < 2:
        result["recommendation"] = "skip"
        result["reasons"].append("Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage")
    elif result.get("recommendation") == "pursue" and count < 3:
        result["recommendation"] = "watch"
        result["reasons"].append("Problem evidence is incomplete; human validation required")
    return result


def markdown_report(payload: dict[str, Any]) -> str:
    rows = [
        "# Practical Discovery — Latest Cycle", "",
        f"- Run: {payload['timestamp']}",
        f"- Query: `{payload['query']}`",
        f"- Raw issues: {payload['raw_count']}",
        f"- Passed initial filters: {payload['filtered_count']}",
        f"- Passed content-quality filters: {payload['quality_filtered_count']}",
        f"- Verified open: {payload['verified_open_count']}",
        f"- GitHub verification unavailable: {payload['github_verification_unavailable_count']}",
        f"- Hacker News public discussions (not verified issues): {payload['hacker_news_count']}",
        f"- GitHub candidates after quality filters: {payload['github_quality_filtered_count']}",
        f"- Hacker News Ask HN candidates: {payload['hacker_news_count']}",
        f"- Evaluated across sources: {len(payload['evaluations'])}",
        f"- Duplicate/near-duplicate groups for human review: {len(payload['problem_clusters'])}",
        f"- Hacker News fetch status: {payload['hacker_news_status']}", "",
        "> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.", "",
        "## Highest-scoring candidates", "",
        "| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |",
        "|---|---|---:|---:|---:|---|---|---|",
    ]
    for item in payload["evaluations"][:15]:
        title = (item["title"] or "").replace("|", "\\|").replace("\n", " ")
        url = item["url"]
        candidate = f"[{title}]({url})" if url.startswith("https://") else title
        reasons = "; ".join(item["reasons"]).replace("|", "\\|")
        verification = item.get("verification") or {}
        verified = "open" if verification.get("is_open") else ("closed" if verification.get("checked") else "unknown")
        evidence = item.get("problem_evidence") or {}
        evidence_count = evidence.get("evidence_categories", 0)
        source = item.get("source", "github")
        cluster = item.get("cluster_id") or "—"
        rows.append(f"| {item['recommendation']} | {source} | {verified} | {evidence_count}/5 | {item['total']:.2f} | {candidate} | {cluster} | {reasons} |")
    rows += ["", "## Similar-problem groups — human review required", ""]
    if not payload["problem_clusters"]:
        rows.append("No duplicate/near-duplicate groups detected in this cycle.")
    for group in payload["problem_clusters"]:
        rows += [
            f"### {group['cluster_id']} ({group['member_count']} records; {group['unique_source_count']} source types)",
            f"- Independent confirmation: {group['independent_confirmation']}",
        ]
        for member in group["members"]:
            title = str(member.get("title") or "").replace("|", "\\|")
            url = str(member.get("url") or "")
            label = f"[{title}]({url})" if url.startswith("https://") else title
            rows.append(f"- {member.get('source')}: {label}")
        rows.append("")
    rows += [
        "## Decision policy", "",
        "- `pursue` means eligible for human review, not automatic approval to build.",
        "- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.",
        "- Evidence count is textual clue coverage only, not a probability or market-demand score.",
        "- Similarity does not establish that two records describe the same root cause; inspect every member.",
        "- Multiple records in one cluster must not be counted as independent confirmations without manual verification.",
        "- A pursue label only opens human review; willingness to pay and business viability remain unverified.",
        "- Human review must validate affected users, frequency, cost, and existing alternatives.",
        "- Do not infer market demand from comments alone.", "",
        "## Assumptions and limitations", "",
        "- Public GitHub issue activity is only a weak proxy for user pain.",
        "- Discovery covers GitHub Issues and Ask HN only; neither is representative of all users or markets.",
        "- Ask HN entries are public discussions, not independently verified problems or open tickets.",
        "- Opportunity score uses gap, feasibility, and impact; comment activity is reported separately and excluded from ranking and total.",
        "- Similarity uses deterministic token overlap and may miss paraphrases or group unrelated items; human review is mandatory.",
        "- Scoring is deterministic heuristics, not an ML model.",
        "- Issue text and metadata are untrusted external input.", "",
    ]
    return "\n".join(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", default='is:issue is:open (bug OR broken OR error OR "feature request")')
    parser.add_argument("--limit", type=int, default=25)
    args = parser.parse_args()
    if not 1 <= args.limit <= 100:
        parser.error("--limit must be between 1 and 100")

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    raw = search_issues(args.query, min(max(args.limit * 3, args.limit), 100), token)
    filtered, candidates = select_candidates(raw, args.limit)
    candidates = verify_candidates(candidates, token)
    candidates = [
        candidate for candidate in candidates
        if not (
            (candidate.get("verification") or {}).get("checked")
            and (
                (candidate.get("title") or "").strip().isdigit()
                or (candidate.get("title") or "").lower().startswith("daily issue ")
                or ((candidate.get("verification") or {}).get("author") or "").lower().endswith("[bot]")
                or ((candidate.get("verification") or {}).get("author") or "").lower() == "automationsyncuser"
                or (candidate.get("verification") or {}).get("body_chars") == 0
            )
        )
    ]
    github_candidates = candidates
    hacker_news_error = None
    try:
        hacker_news_candidates = discover_hackernews(limit_per_query=10)
    except Exception as exc:
        hacker_news_candidates = []
        hacker_news_error = str(exc)[:300]
    candidates = github_candidates + hacker_news_candidates
    # Preserve source provenance before clustering so review groups are attributable.
    for candidate in github_candidates:
        candidate.setdefault("source", "github")
    problem_clusters, cluster_by_url = cluster_candidates(candidates)
    evaluations = evaluate_batch(candidates)
    source_by_url = {item.get("url"): item.get("source", "github") for item in candidates}
    verification_by_url = {item.get("url"): item.get("verification", {}) for item in candidates}
    evidence_by_url = {item.get("url"): extract_problem_evidence(item) for item in candidates}
    for index, item in enumerate(evaluations):
        verification = verification_by_url.get(item.get("url"), {})
        evidence = evidence_by_url.get(item.get("url"), {})
        item["problem_evidence"] = evidence
        item["source"] = source_by_url.get(item.get("url"), "unknown")
        item["verification"] = verification
        item["cluster_id"] = cluster_by_url.get(item.get("url"))
        item = apply_evidence_policy(item, evidence)
        if verification.get("checked") and not verification.get("is_open"):
            item["recommendation"] = "skip"
            item["reasons"].append("Fresh verification: issue is closed or is a pull request")
        elif not verification.get("checked") and item["recommendation"] == "pursue":
            item["recommendation"] = "watch"
            item["reasons"].append("Fresh verification unavailable; cannot pursue")
        evaluations[index] = item

    now = datetime.now(timezone.utc)
    payload: dict[str, Any] = {
        "schema": 1, "timestamp": now.isoformat(), "query": args.query,
        "raw_count": len(raw), "filtered_count": len(filtered),
        "quality_filtered_count": len(github_candidates),
        "github_quality_filtered_count": len(github_candidates),
        "hacker_news_count": len(hacker_news_candidates),
        "hacker_news_status": "ok" if hacker_news_error is None else "unavailable",
        "hacker_news_error": hacker_news_error,
        "source_counts": {"github": len(github_candidates), "hacker_news": len(hacker_news_candidates)},
        "verified_open_count": sum(1 for item in github_candidates if (item.get("verification") or {}).get("is_open")),
        "github_verification_unavailable_count": sum(1 for item in github_candidates if not (item.get("verification") or {}).get("checked")),
        "verification_unavailable_count": sum(1 for item in github_candidates if not (item.get("verification") or {}).get("checked")),
        "problem_clusters": problem_clusters,
        "problem_cluster_count": len(problem_clusters),
        "evaluations": evaluations,
        "assumptions": [
            "GitHub issue activity is a proxy signal, not proof of demand.",
            "Similarity clusters are not proof of independent corroboration.",
            "Scoring uses transparent heuristics and requires human review.",
            "No code is generated, deployed, or merged by this discovery cycle.",
        ],
    }
    event_hash = append_event({
        "event_type": "discover_evaluate_cycle", "timestamp": payload["timestamp"],
        "query": args.query, "raw_count": len(raw), "filtered_count": len(filtered),
        "candidate_count": len(candidates), "github_candidate_count": len(github_candidates),
        "hacker_news_count": len(hacker_news_candidates),
        "problem_cluster_count": len(problem_clusters),
        "top_candidate_urls": [x["url"] for x in evaluations[:10]],
    })
    payload["event_hash"] = event_hash

    KNOWLEDGE.mkdir(parents=True, exist_ok=True)
    RUNS.mkdir(parents=True, exist_ok=True)
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    (RUNS / f"cycle_{stamp}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (KNOWLEDGE / "latest.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (KNOWLEDGE / "latest.md").write_text(markdown_report(payload), encoding="utf-8")
    print(f"Discover -> Evaluate complete: raw={len(raw)}, filtered={len(filtered)}, evaluated={len(evaluations)}, duplicate_groups={len(problem_clusters)}")
    print(f"Event hash: {event_hash}")
    print(f"Report: {KNOWLEDGE / 'latest.md'}")


if __name__ == "__main__":
    main()
