"""Deterministic summaries for USGS earthquake feed records.

Magnitude bands are descriptive filters, not estimates of damage or personal risk.
"""
import argparse
import json
import re
from pathlib import Path

SOURCE_ID = "usgs-earthquakes-past-day"
MAGNITUDE_RE = re.compile(r"^M\\s*(-?\\d+(?:\\.\\d+)?)\\s*[-–—:]\\s*(.+)$")


def summarize_earthquakes(store_path, limit=10):
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 100:
        raise ValueError("limit must be an integer from 1 to 100")
    records_dir = Path(store_path) / "records"
    events = []
    for path in records_dir.glob("*.json"):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if record.get("source_id") != SOURCE_ID:
            continue
        item = record.get("item") or {}
        match = MAGNITUDE_RE.match(item.get("title", "").strip())
        if not match:
            continue
        magnitude = float(match.group(1))
        if magnitude < 0 or magnitude > 10:
            continue
        events.append({
            "magnitude": magnitude,
            "place": match.group(2).strip(),
            "published_at": item.get("published_at"),
            "url": item.get("link"),
            "evidence_sha256": record.get("raw_snapshot_sha256"),
            "record_id": record.get("record_id"),
        })

    events.sort(key=lambda event: (event["published_at"] or "", event["magnitude"]), reverse=True)
    counts = {
        "below_4": sum(event["magnitude"] < 4 for event in events),
        "4_to_4_9": sum(4 <= event["magnitude"] < 5 for event in events),
        "5_to_5_9": sum(5 <= event["magnitude"] < 6 for event in events),
        "6_and_above": sum(event["magnitude"] >= 6 for event in events),
    }
    return {
        "source_id": SOURCE_ID,
        "records_analyzed": len(events),
        "magnitude_bands": counts,
        "largest_magnitude": max((event["magnitude"] for event in events), default=None),
        "latest_events": events[:limit],
        "interpretation_limit": (
            "Magnitude bands describe recorded event size only. They do not estimate "
            "damage, shaking at a location, tsunami risk, or personal safety."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description="Summarize stored USGS earthquake feed records")
    parser.add_argument("--store", default="state-world-intelligence")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    print(json.dumps(summarize_earthquakes(args.store, args.limit), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
