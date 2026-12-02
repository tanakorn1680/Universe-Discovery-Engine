#!/usr/bin/env python3
"""Collect public Hacker News stories that mention buying, paying, pricing, or replacing tools.

These are market-research leads only. They do not prove that the author bought anything,
that a distinct buyer exists, or that the described market is commercially viable.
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
    is_product_launch = title.lower().startswith("show hn:")
    lead_type = "competitor_or_product_launch" if is_product_launch else "possible_buyer_or_market_discussion"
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
    ordered = [x for x in all_records if x["lead_type"] == "possible_buyer_or_market_discussion"]
    competitor_records = [x for x in all_records if x["lead_type"] == "competitor_or_product_launch"]
    return {
        "schema": 1,
        "timestamp": timestamp or datetime.now(timezone.utc).isoformat(),
        "source": "Hacker News public stories via Algolia Search API",
        "queries": list(hits_by_query),
        "records_scanned": sum(len(x) for x in hits_by_query.values()),
        "signal_count": len(ordered),
        "signals": ordered[:50],
        "competitor_or_product_launch_count": len(competitor_records),
        "competitor_or_product_launches": competitor_records[:50],
        "interpretation": "Exploratory market leads only; search language is not proof of purchase, buyer identity, market size, or willingness to pay.",
        "willingness_to_pay_proven": False,
        "human_review_required": True,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = ["# Public Market Purchase Signals", "", f"- Collected: {report['timestamp']}", f"- Stories scanned: {report['records_scanned']}", f"- Possible buyer/discussion leads: {report['signal_count']}", f"- Product launches/competitor signals: {report['competitor_or_product_launch_count']}", "- Verified purchases: **0 (not assessed)**", "- Willingness to pay proven: **no**", "", report["interpretation"], "", "## Possible buyer/discussion leads", ""]
    if not report["signals"]:
        lines.append("No stories matched the conservative signal rules in this run.")
    for item in report["signals"]:
        lines += [f"### [{item['title'] or item['source_id']}]({item['url']})", f"- Signal types: {', '.join(item['signal_types'])}", f"- Date: {item.get('created_at') or 'unknown'}", f"- Excerpt: {(item.get('excerpt') or 'No story body available').replace(chr(10), ' ')[:500]}", "- Status: lead only; manually verify context, buyer, actual spend, and alternatives", ""]
    lines += ["## Product launches and competitor signals (not buyer demand)", ""]
    if not report["competitor_or_product_launches"]:
        lines.append("No product launches were separated in this run.")
    for item in report["competitor_or_product_launches"]:
        lines += [f"- [{item['title'] or item['source_id']}]({item['url']}) — competitor/product signal only", ""]
    lines += ["## Guardrails", "", "- Show HN product launches are separated from buyer/discussion leads.", "- A pricing discussion is not a completed purchase.", "- A request for recommendations is not a commitment to buy.", "- Repeated URLs or posts do not establish independent buyers.", "- Do not estimate revenue or approve a build from this report alone.", ""]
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
    print(f"Market signal scan: scanned={report['records_scanned']} leads={report['signal_count']} status={report['fetch_status']}")


if __name__ == "__main__":
    main()
