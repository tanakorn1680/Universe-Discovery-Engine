import argparse
import json
from pathlib import Path

from .registry import load_sources
from .rss import ingest_rss
from .store import EvidenceStore


def inspect_sources(registry_path):
    """Report registry readiness without making network requests."""
    sources = load_sources(registry_path)
    entries = []
    for source in sources:
        entries.append({
            "source_id": source.source_id,
            "publisher": source.publisher,
            "domain": source.domain,
            "enabled": source.enabled,
            "status": "ready" if source.enabled else "disabled",
            "url": source.url,
            "update_interval_minutes": source.update_interval_minutes,
            "stale_after_minutes": source.stale_after_minutes,
        })
    ready_count = sum(item["status"] == "ready" for item in entries)
    return {
        "operational": ready_count > 0,
        "source_count": len(entries),
        "ready_count": ready_count,
        "disabled_count": len(entries) - ready_count,
        "network_checked": False,
        "sources": entries,
    }


def run_once(registry_path, store_path, fetcher=None):
    sources = load_sources(registry_path)
    store = EvidenceStore(store_path)
    results = []
    for source in sources:
        if not source.enabled:
            results.append({"source_id": source.source_id, "status": "disabled"})
            continue
        try:
            kwargs = {"fetcher": fetcher} if fetcher is not None else {}
            if source.source_id == "world-bank-thailand-macro-indicators":
                from .world_bank import ingest_world_bank
                result = ingest_world_bank(source, store, **kwargs)
            elif source.source_id == "tpso-thailand-monthly-cpi":
                from .tpso_cpi import ingest_tpso_cpi
                result = ingest_tpso_cpi(source, store, **kwargs)
            else:
                result = ingest_rss(source, store, **kwargs)
            results.append({"status": "ok", **result})
        except Exception as exc:
            # A failed source must not prevent other registered sources from running.
            results.append({
                "source_id": source.source_id,
                "status": "error",
                "error_type": type(exc).__name__,
                "error": str(exc)[:500],
            })
    return results


def main():
    parser = argparse.ArgumentParser(description="Run or inspect public-feed ingestion")
    parser.add_argument("--sources", default="config/sources.json")
    parser.add_argument("--store", default="state-world-intelligence")
    parser.add_argument(
        "--check",
        action="store_true",
        help="inspect source registry readiness without making network requests",
    )
    args = parser.parse_args()

    if args.check:
        report = inspect_sources(args.sources)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if not report["operational"]:
            raise SystemExit(2)
        return

    results = run_once(args.sources, args.store)
    print(json.dumps(results, ensure_ascii=False, indent=2))
    if any(item["status"] == "error" for item in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
