#!/usr/bin/env python3
"""Collect public Hacker News market leads without confusing founders with buyers.

These are research leads only. They never prove purchase, buyer identity, or
commercial viability. Human review remains mandatory.
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BASE = "https://hn.algolia.com/api/v1/search_by_date"
SEARCHES = (
    "what do you pay for",
    "looking for alternative",
    "paid tool subscription",
    "software pricing per month",
    "recommend a SaaS tool",
)
SIGNAL_PATTERNS = {
    "explicit_payment_language": re.compile(r"\b(?:pay|paid|paying|spend|spent|subscription|monthly fee|per month|per seat|pricing)\b", re.I),
    "alternative_seeking": re.compile(r"\b(?:alternative to|replace|replacement for|switch from|instead of)\b", re.I),
    "purchase_or_vendor_search": re.compile(r"\b(?:looking for|recommend|need a tool|need software|buy|purchase|vendor)\b", re.I),
}
FOUNDER_VALIDATION = re.compile(
    r"\b(?:exploring building|thinking of building|considering building|solution idea|"
    r"not selling anything yet|validating (?:if|whether)|would you use|would this be useful|"
    r"fair pricing for .* market|feedback welcome)\b", re.I
)
PROMOTIONAL = re.compile(
    r"\b(?:check them out|check it out|try our|our product|we built|"
    r"built this|game changer|sign up for|available now)\b", re.I
)


def search_stories(query: str, limit: int = 30) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({"tags": "story", "query": query, "hitsPerPage": min(max(int(limit), 1), 50)})
    request = urllib.request.Request(f"{BASE}?{params}", headers={"User-Agent": "Practical-Discovery-Innovation-Engine/1.0"})
    with urllib.request.urlopen(request, timeout=25) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return payload.get("hits", [])


def classify(hit: dict[str, Any]) -> dict[str, Any] | None:
    object_id = str(hit.get("objectID") or "").strip()
    title = str(hit.get("title") or "").strip()
    body = str(hit.get("story_text") or "").strip()
    if not object_id or hit.get("deleted") or hit.get("story_deleted"):
        return None
    text = f"{title}\n{body}"
    matched = [name for name, pattern in SIGNAL_PATTERNS.items() if pattern.search(text)]
    if len(matched) < 2:
        return None

    lower_title = title.lower()
    if lower_title.startswith(("show hn:", "launch hn:")):
        lead_type = "competitor_or_product_launch"
    elif FOUNDER_VALIDATION.search(text):
        lead_type = "founder_market_validation"
    elif PROMOTIONAL.search(body):
        lead_type = "promotional_or_vendor_post"
    else:
        lead_type = "possible_buyer_or_market_discussion"

    return {
        "title": title[:300],
        "excerpt": body[:1200],
        "url": f"https://news.ycombinator.com/item?id={object_id}",
        "source": "hacker_news_story",
        "source_id": object_id,
        "created_at": hit.get("created_at"),
        "signal_types": matched,
        "signal_strength": "lead_only",
        "lead_type": lead_type,
        "willingness_to_pay_proven": False,
        "independent_buyer_confirmation": "not_assessed",
        "human_review_required": True,
    }


def build_report(hits_by_query: dict[str, list[dict[str, Any]]], timestamp: str | None = None) -> dict[str, Any]:
    records: dict[str, dict[str, Any]] = {}
    for hits in hits_by_query.values():
        for hit in hits:
            record = classify(hit)
            if record:
                records[record["source_id"]] = record
    all_records = sorted(records.values(), key=lambda x: (len(x["signal_types"]), x.get("created_at") or ""), reverse=True)
    buckets = {
        "possible_buyer_or_market_discussion": [x for x in all_records if x["lead_type"] == "possible_buyer_or_market_discussion"],
        "competitor_or_product_launch": [x for x in all_records if x["lead_type"] == "competitor_or_product_launch"],
        "founder_market_validation": [x for x in all_records if x["lead_type"] == "founder_market_validation"],
        "promotional_or_vendor_post": [x for x in all_records if x["lead_type"] == "promotional_or_vendor_post"],
    }
    return {
        "schema": 2,
        "timestamp": timestamp or datetime.now(timezone.utc).isoformat(),
        "source": "Hacker News public stories via Algolia Search API",
        "queries": list(hits_by_query),
        "records_scanned": sum(len(x) for x in hits_by_query.values()),
        "signal_count": len(buckets["possible_buyer_or_market_discussion"]),
        "signals": buckets["possible_buyer_or_market_discussion"][:50],
        "competitor_or_product_launch_count": len(buckets["competitor_or_product_launch"]),
        "competitor_or_product_launches": buckets["competitor_or_product_launch"][:50],
        "founder_market_validation_count": len(buckets["founder_market_validation"]),
        "founder_market_validation_posts": buckets["founder_market_validation"][:50],
        "promotional_or_vendor_post_count": len(buckets["promotional_or_vendor_post"]),
        "promotional_or_vendor_posts": buckets["promotional_or_vendor_post"][:50],
        "interpretation": "Exploratory leads only. Search language is not proof of purchase, independent buyers, market size, or willingness to pay.",
        "willingness_to_pay_proven": False,
        "human_review_required": True,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Public Market Purchase Signals", "",
        f"- Collected: {report['timestamp']}",
        f"- Stories scanned: {report['records_scanned']}",
        f"- Possible buyer/discussion leads: {report['signal_count']}",
        f"- Product launches/competitor signals: {report['competitor_or_product_launch_count']}",
        f"- Founder market-validation posts: {report['founder_market_validation_count']}",
        f"- Promotional/vendor posts: {report['promotional_or_vendor_post_count']}",
        "- Verified purchases: **0 (not assessed)**",
        "- Willingness to pay proven: **no**", "",
        report["interpretation"], "",
        "## Possible buyer/discussion leads", "",
    ]
    if not report["signals"]:
        lines.append("No stories matched the buyer/discussion bucket in this run.")
    for item in report["signals"]:
        lines += [
            f"### [{item['title'] or item['source_id']}]({item['url']})",
            f"- Signal types: {', '.join(item['signal_types'])}",
            f"- Date: {item.get('created_at') or 'unknown'}",
            f"- Excerpt: {(item.get('excerpt') or 'No story body available').replace(chr(10), ' ')[:500]}",
            "- Status: lead only; manually verify buyer, actual spend, and alternatives", "",
        ]
    sections = (
        ("Founder posts validating an idea (not buyer demand)", "founder_market_validation_posts"),
        ("Promotional/vendor posts (not independent buyer evidence)", "promotional_or_vendor_posts"),
        ("Product launches and competitor signals (not buyer demand)", "competitor_or_product_launches"),
    )
    for heading, key in sections:
        lines += [f"## {heading}", ""]
        items = report[key]
        if not items:
            lines.append("None separated in this run.")
        for item in items:
            lines += [f"- [{item['title'] or item['source_id']}]({item['url']})", ""]
    lines += [
        "## Guardrails", "",
        "- Show HN and Launch HN posts are competitor/product signals, not buyer demand.",
        "- Founder validation questions are not customer requests.",
        "- Promotional/vendor posts are not independent buyer evidence.",
        "- A pricing discussion or recommendation request is not a completed purchase.",
        "- Repeated URLs or posts do not establish independent buyers.",
        "- Do not estimate revenue or approve a build from this report alone.", "",
    ]
    return "\n".join(lines)


def main() -> None:
    root = Path(__file__).resolve().parents[1] / "knowledge"
    hits_by_query: dict[str, list[dict[str, Any]]] = {}
    errors: list[str] = []
    for query in SEARCHES:
        try:
            hits_by_query[query] = search_stories(query)
        except Exception as exc:
            hits_by_query[query] = []
            errors.append(f"{query}: {str(exc)[:200]}")
    report = build_report(hits_by_query)
    report["fetch_status"] = "partial" if errors and report["records_scanned"] else ("unavailable" if errors else "ok")
    report["fetch_errors"] = errors
    root.mkdir(parents=True, exist_ok=True)
    (root / "market_signals_latest.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (root / "market_signals_latest.md").write_text(render_markdown(report), encoding="utf-8")
    print(f"Market signal scan: scanned={report['records_scanned']} buyer_leads={report['signal_count']} founder_posts={report['founder_market_validation_count']} promo_posts={report['promotional_or_vendor_post_count']} status={report['fetch_status']}")


if __name__ == "__main__":
    main()
