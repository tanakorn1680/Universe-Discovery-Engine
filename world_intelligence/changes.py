"""Deterministic change detection across immutable versions of feed records."""

import json
from pathlib import Path


COMPARE_FIELDS = ("title", "link", "description", "published_at", "guid")


def detect_changes(records) -> list[dict]:
    """Compare successive versions of the same source item.

    A first-seen item is not a change. Repeated identical versions are ignored.
    Results cite both raw snapshots and never infer why a value changed.
    """
    grouped = {}
    for record in records:
        source_id = record.get("source_id")
        external_id = record.get("external_id")
        item = record.get("item")
        snapshot = record.get("raw_snapshot_sha256")
        observed_at = record.get("snapshot_retrieved_at")
        version = record.get("version")
        if not all(isinstance(value, str) and value for value in
                   (source_id, external_id, snapshot, observed_at, version)):
            raise ValueError("record is missing source, identity, version, or snapshot provenance")
        if not isinstance(item, dict):
            raise ValueError("record item must be an object")
        grouped.setdefault((source_id, external_id), []).append(record)

    changes = []
    for (source_id, external_id), versions in sorted(grouped.items()):
        versions.sort(key=lambda row: (row["snapshot_retrieved_at"], row["version"]))
        unique = []
        seen_versions = set()
        for row in versions:
            if row["version"] in seen_versions:
                continue
            seen_versions.add(row["version"])
            unique.append(row)

        for previous, current in zip(unique, unique[1:]):
            changed_fields = {
                field: {"before": previous["item"].get(field), "after": current["item"].get(field)}
                for field in COMPARE_FIELDS
                if previous["item"].get(field) != current["item"].get(field)
            }
            if not changed_fields:
                continue
            changes.append({
                "change_type": "source_item_revision",
                "source_id": source_id,
                "external_id": external_id,
                "observed_at": current["snapshot_retrieved_at"],
                "changed_fields": changed_fields,
                "before_evidence": previous["raw_snapshot_sha256"],
                "after_evidence": current["raw_snapshot_sha256"],
                "interpretation": "Source content changed; reason and significance are not inferred.",
            })
    return changes


def detect_store_changes(store) -> list[dict]:
    """Load normalized record envelopes from an EvidenceStore and compare them."""
    records = []
    for path in sorted(store.records_dir.glob("*.json")):
        try:
            records.append(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            raise RuntimeError(f"stored record is unreadable: {path.name}") from None
    return detect_changes(records)
