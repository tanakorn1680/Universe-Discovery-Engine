import argparse
import json
from pathlib import Path

from .registry import load_sources
from .rss import ingest_rss
from .store import EvidenceStore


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
    parser = argparse.ArgumentParser(description="Run one bounded public-feed ingestion cycle")
    parser.add_argument("--sources", default="config/sources.json")
    parser.add_argument("--store", default="state-world-intelligence")
    args = parser.parse_args()
    results = run_once(args.sources, args.store)
    print(json.dumps(results, ensure_ascii=False, indent=2))
    if any(item["status"] == "error" for item in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
