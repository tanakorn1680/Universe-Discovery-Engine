"""Offline entity-linking pass over stored normalized evidence."""
import argparse
import hashlib
import json
from pathlib import Path

from .entities import EntityCatalog
from .store import EvidenceStore

TRANSFORMATION = "curated-alias-entity-linking"
TRANSFORMATION_VERSION = "1"


def link_store_records(store, catalog):
    """Link stored records and persist deterministic, evidence-linked mentions."""
    records = []
    for path in sorted(store.records_dir.glob("*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            raise RuntimeError(f"stored record is unreadable: {path.name}") from None
        records.append(record)

    mentions = catalog.link_records(records)
    output_dir = store.root / "entity_mentions"
    output_dir.mkdir(parents=True, exist_ok=True)
    created = 0
    for mention in mentions:
        payload = {
            **mention,
            "transformation": TRANSFORMATION,
            "transformation_version": TRANSFORMATION_VERSION,
        }
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True,
                               separators=(",", ":"))
        mention_id = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        envelope = {"mention_id": mention_id, **payload}
        encoded = (json.dumps(envelope, ensure_ascii=False, sort_keys=True,
                              indent=2) + "\n").encode("utf-8")
        path = output_dir / f"{mention_id}.json"
        try:
            with path.open("xb") as handle:
                handle.write(encoded)
                handle.flush()
            created += 1
        except FileExistsError:
            try:
                existing = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                raise RuntimeError("existing entity mention is unreadable") from None
            if existing != envelope:
                raise RuntimeError("entity mention hash collision or corrupted content")
    return {
        "records_scanned": len(records),
        "mentions_found": len(mentions),
        "mentions_created": created,
        "mentions_total": len(list(output_dir.glob("*.json"))),
        "transformation": TRANSFORMATION,
        "transformation_version": TRANSFORMATION_VERSION,
    }


def main():
    parser = argparse.ArgumentParser(description="Link curated entities in stored evidence")
    parser.add_argument("--store", default="state-world-intelligence")
    parser.add_argument("--entities", default="config/entities.json")
    args = parser.parse_args()
    result = link_store_records(EvidenceStore(args.store), EntityCatalog.from_file(args.entities))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
