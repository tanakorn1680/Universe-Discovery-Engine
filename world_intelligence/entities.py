"""Conservative, evidence-linked entity matching for normalized records.

Only curated names and aliases are matched. A match is a textual mention,
not proof that the entity caused, endorsed, or is materially related to an event.
"""
from dataclasses import dataclass
import json
import re
from pathlib import Path


_ID_PATTERN = re.compile(r"[A-Za-z0-9._-]+")
_SHA256_PATTERN = re.compile(r"[0-9a-f]{64}")


@dataclass(frozen=True)
class EntitySpec:
    entity_id: str
    entity_type: str
    name: str
    aliases: tuple = ()

    def validate(self):
        if not isinstance(self.entity_id, str) or not _ID_PATTERN.fullmatch(self.entity_id):
            raise ValueError("entity_id must use letters, numbers, dot, underscore, or hyphen")
        if not isinstance(self.entity_type, str) or not self.entity_type.strip():
            raise ValueError("entity_type is required")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("entity name is required")
        if isinstance(self.aliases, str) or not isinstance(self.aliases, (tuple, list)):
            raise ValueError("aliases must be a list of strings")
        for alias in self.aliases:
            if not isinstance(alias, str) or not alias.strip():
                raise ValueError("aliases must contain non-empty strings")

    def all_names(self):
        self.validate()
        # Preserve the first spelling while removing case-insensitive duplicates.
        result, seen = [], set()
        for value in (self.name, *self.aliases):
            key = value.casefold()
            if key not in seen:
                seen.add(key)
                result.append(value)
        return tuple(result)

    def to_dict(self):
        return {
            "entity_id": self.entity_id,
            "entity_type": self.entity_type,
            "name": self.name,
            "aliases": list(self.aliases),
        }


class EntityCatalog:
    """Validated catalog with globally unambiguous names and aliases."""

    def __init__(self, entities):
        self.entities = tuple(entities)
        ids = set()
        names = {}
        for entity in self.entities:
            entity.validate()
            if entity.entity_id in ids:
                raise ValueError(f"duplicate entity_id: {entity.entity_id}")
            ids.add(entity.entity_id)
            for alias in entity.all_names():
                key = alias.casefold()
                owner = names.get(key)
                if owner is not None and owner != entity.entity_id:
                    raise ValueError(f"ambiguous entity alias: {alias}")
                names[key] = entity.entity_id
        self._patterns = []
        for entity in self.entities:
            for alias in entity.all_names():
                # Longest-first ordering makes overlapping aliases deterministic.
                # ASCII abbreviations need ASCII token boundaries (BOT must not
                # match BOTanical or XBOT). Thai names are often concatenated
                # without spaces, so match curated Thai phrases as substrings.
                self._patterns.append((entity, alias, re.compile(
                    re.escape(alias), re.IGNORECASE
                )))
        self._patterns.sort(key=lambda item: (-len(item[1]), item[0].entity_id, item[1].casefold()))

    @classmethod
    def from_file(cls, path):
        try:
            payload = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            raise ValueError("entity catalog is unreadable") from None
        if not isinstance(payload, dict) or not isinstance(payload.get("entities"), list):
            raise ValueError("entity catalog must contain an entities list")
        entities = []
        for item in payload["entities"]:
            if not isinstance(item, dict):
                raise ValueError("each entity must be an object")
            entities.append(EntitySpec(
                entity_id=item.get("entity_id"),
                entity_type=item.get("entity_type"),
                name=item.get("name"),
                aliases=tuple(item.get("aliases", [])),
            ))
        return cls(entities)

    def link_records(self, records):
        """Return exact alias mentions with record and raw-snapshot provenance."""
        mentions = []
        for record in records:
            source_id = record.get("source_id")
            external_id = record.get("external_id")
            record_id = record.get("record_id")
            snapshot = record.get("raw_snapshot_sha256")
            item = record.get("item")
            if not all(isinstance(value, str) and value for value in
                       (source_id, external_id, snapshot)):
                raise ValueError("record is missing identity or evidence provenance")
            if not _SHA256_PATTERN.fullmatch(snapshot):
                raise ValueError("raw_snapshot_sha256 must be a lowercase SHA-256 hash")
            if record_id is not None and (not isinstance(record_id, str) or not record_id):
                raise ValueError("record_id must be a non-empty string when provided")
            if not isinstance(item, dict):
                raise ValueError("record item must be an object")

            for field in ("title", "description"):
                value = item.get(field)
                if value is None:
                    continue
                if not isinstance(value, str):
                    raise ValueError(f"record item {field} must be text")
                for entity, alias, pattern in self._patterns:
                    for match in pattern.finditer(value):
                        if alias.isascii():
                            left = value[match.start() - 1] if match.start() else ""
                            right = value[match.end()] if match.end() < len(value) else ""
                            if ((left and left.isascii() and (left.isalnum() or left == "_")) or
                                    (right and right.isascii() and (right.isalnum() or right == "_"))):
                                continue
                        mentions.append({
                            "entity_id": entity.entity_id,
                            "entity_type": entity.entity_type,
                            "entity_name": entity.name,
                            "matched_alias": alias,
                            "field": field,
                            "start": match.start(),
                            "end": match.end(),
                            "text": match.group(0),
                            "source_id": source_id,
                            "external_id": external_id,
                            "record_id": record_id,
                            "evidence_sha256": snapshot,
                        })
        return sorted(mentions, key=lambda row: (
            row["source_id"], row["external_id"],
            row["start"], row["entity_id"], row["matched_alias"].casefold()
        ))
