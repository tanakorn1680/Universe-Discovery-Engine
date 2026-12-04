"""Evidence-store integrity and source freshness diagnostics."""
import argparse
import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .registry import load_sources


def inspect_store(registry_path, store_path, now=None, stale_after_intervals=3):
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    sources = load_sources(registry_path)
    root = Path(store_path)
    results = []
    for source in sources:
        source_dir = root / "raw" / source.source_id
        snapshots = []
        errors = []
        if source_dir.exists():
            for metadata_path in sorted(source_dir.glob("*.json")):
                try:
                    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
                    expected_relative = Path("raw") / source.source_id / (metadata_path.stem + ".bin")
                    if metadata.get("source_id") != source.source_id or metadata.get("raw_path") != expected_relative.as_posix():
                        raise ValueError("snapshot metadata path or source identity mismatch")
                    raw_path = root / expected_relative
                    payload = raw_path.read_bytes()
                    digest = hashlib.sha256(payload).hexdigest()
                    if digest != metadata.get("sha256") or digest != metadata_path.stem:
                        raise ValueError("snapshot hash mismatch")
                    retrieved = datetime.fromisoformat(metadata["retrieved_at"])
                    if retrieved.tzinfo is None:
                        raise ValueError("snapshot retrieval time lacks timezone")
                    snapshots.append((retrieved.astimezone(timezone.utc), digest))
                except (OSError, KeyError, ValueError, json.JSONDecodeError):
                    errors.append(metadata_path.name)
        latest = max(snapshots, default=None, key=lambda item: item[0])
        if not source.enabled:
            status = "disabled"
        elif errors:
            status = "integrity_error"
        elif latest is None:
            status = "never_ingested"
        else:
            threshold_minutes = source.stale_after_minutes or source.update_interval_minutes * stale_after_intervals
            threshold = timedelta(minutes=threshold_minutes)
            age = now.astimezone(timezone.utc) - latest[0]
            status = "stale" if age > threshold else "healthy"
        results.append({
            "source_id": source.source_id,
            "enabled": source.enabled,
            "status": status,
            "snapshot_count": len(snapshots),
            "latest_retrieved_at": latest[0].isoformat() if latest else None,
            "latest_snapshot_sha256": latest[1] if latest else None,
            "age_minutes": round((now.astimezone(timezone.utc) - latest[0]).total_seconds() / 60, 2) if latest else None,
            "integrity_errors": errors,
            "stale_threshold_minutes": source.stale_after_minutes or source.update_interval_minutes * stale_after_intervals,
        })
    counts = {}
    for result in results:
        counts[result["status"]] = counts.get(result["status"], 0) + 1
    return {
        "checked_at": now.astimezone(timezone.utc).isoformat(),
        "source_count": len(results),
        "status_counts": counts,
        "operational": not any(item["status"] in ("integrity_error", "never_ingested", "stale") for item in results if item["enabled"]),
        "sources": results,
    }


def main():
    parser = argparse.ArgumentParser(description="Check evidence-store integrity and source freshness")
    parser.add_argument("--sources", default="config/sources.json")
    parser.add_argument("--store", default="state-world-intelligence")
    parser.add_argument("--stale-after-intervals", type=int, default=3)
    args = parser.parse_args()
    if args.stale_after_intervals < 1:
        parser.error("--stale-after-intervals must be at least 1")
    report = inspect_store(args.sources, args.store, stale_after_intervals=args.stale_after_intervals)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not report["operational"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
