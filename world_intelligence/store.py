import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path


class EvidenceStore:
    """Append-only, content-addressed evidence storage for the first pilot."""

    def __init__(self, root):
        self.root = Path(root)
        self.raw_dir = self.root / "raw"
        self.records_dir = self.root / "records"
        self.claims_dir = self.root / "claims"
        self.mentions_dir = self.root / "entity_mentions"
        self.candidates_dir = self.root / "signal_candidates"
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.records_dir.mkdir(parents=True, exist_ok=True)
        self.claims_dir.mkdir(parents=True, exist_ok=True)
        self.mentions_dir.mkdir(parents=True, exist_ok=True)
        self.candidates_dir.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _write_once(path: Path, content: bytes) -> bool:
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            return False
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        return True

    def save_snapshot(self, source, payload: bytes) -> dict:
        source.validate()
        digest = hashlib.sha256(payload).hexdigest()
        source_dir = self.raw_dir / source.source_id
        raw_path = source_dir / (digest + ".bin")
        self._write_once(raw_path, payload)
        metadata = {
            "source_id": source.source_id,
            "source_url": source.url,
            "publisher": source.publisher,
            "license": source.license,
            "terms_url": source.terms_url,
            "documentation_url": source.documentation_url,
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
            "sha256": digest,
            "raw_path": str(raw_path.relative_to(self.root)),
        }
        metadata_path = source_dir / (digest + ".json")
        metadata_bytes = (json.dumps(metadata, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        if self._write_once(metadata_path, metadata_bytes):
            return metadata
        try:
            existing = json.loads(metadata_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            raise RuntimeError("existing snapshot metadata is unreadable") from None
        if existing.get("sha256") != digest or existing.get("raw_path") != metadata["raw_path"]:
            raise RuntimeError("existing snapshot metadata does not match content")
        return existing

    def save_claim(self, claim) -> dict:
        """Store a validated claim once, keyed by its content and evidence."""
        from .claims import Claim

        if not isinstance(claim, Claim):
            raise TypeError("claim must be a Claim instance")
        payload = claim.to_dict()
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        claim_id = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        envelope = {"claim_id": claim_id, **payload}
        encoded = (json.dumps(envelope, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        path = self.claims_dir / (claim_id + ".json")
        created = self._write_once(path, encoded)
        if not created:
            try:
                existing = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                raise RuntimeError("existing claim is unreadable") from None
            if existing != envelope:
                raise RuntimeError("existing claim does not match its content identifier")
        return {"claim_id": claim_id, "created": created, "path": str(path.relative_to(self.root))}

    def save_signal_candidate(self, candidate) -> dict:
        """Persist a human-reviewed opportunity/risk candidate idempotently."""
        from .triage import SignalCandidate, triage_candidate

        if not isinstance(candidate, SignalCandidate):
            raise TypeError("candidate must be a SignalCandidate instance")
        payload = candidate.to_dict()
        triage = triage_candidate(candidate)
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        candidate_id = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        envelope = {"candidate_id": candidate_id, **payload, "triage": triage}
        encoded = (json.dumps(envelope, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        path = self.candidates_dir / (candidate_id + ".json")
        created = self._write_once(path, encoded)
        if not created:
            try:
                existing = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                raise RuntimeError("existing signal candidate is unreadable") from None
            if existing != envelope:
                raise RuntimeError("existing signal candidate does not match its content identifier")
        return {"candidate_id": candidate_id, "created": created, "priority": triage["priority"], "path": str(path.relative_to(self.root))}

    def save_entity_mention(self, mention: dict) -> dict:
        """Persist one evidence-linked textual entity mention idempotently."""
        required = ("entity_id", "source_id", "external_id", "evidence_sha256")
        if not isinstance(mention, dict) or any(
                not isinstance(mention.get(key), str) or not mention[key] for key in required):
            raise ValueError("entity mention is missing required identity or evidence")
        digest = mention["evidence_sha256"]
        if len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest):
            raise ValueError("entity mention evidence must be a lowercase SHA-256 hash")
        canonical = json.dumps(mention, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        mention_id = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        envelope = {"mention_id": mention_id, **mention}
        encoded = (json.dumps(envelope, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        path = self.mentions_dir / (mention_id + ".json")
        created = self._write_once(path, encoded)
        if not created:
            try:
                existing = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                raise RuntimeError("existing entity mention is unreadable") from None
            if existing != envelope:
                raise RuntimeError("existing entity mention does not match its content identifier")
        return {"mention_id": mention_id, "created": created, "path": str(path.relative_to(self.root))}

    def save_record(self, record: dict) -> bool:
        identity = record["source_id"] + "\n" + record["external_id"]
        if record.get("version"):
            identity += "\n" + str(record["version"])
        record_id = hashlib.sha256(identity.encode("utf-8")).hexdigest()
        envelope = {
            "record_id": record_id,
            "created_at": datetime.now(timezone.utc).isoformat(),
            **record,
        }
        encoded = (json.dumps(envelope, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        return self._write_once(self.records_dir / (record_id + ".json"), encoded)
