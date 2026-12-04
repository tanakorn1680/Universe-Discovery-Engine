"""Evidence-linked, human-gated affiliate opportunity registry (R1)."""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
from urllib.parse import urlparse

STATES = ("discovered", "qualified", "approved", "published", "paused", "retired")
TRANSITIONS = {
    "discovered": {"qualified", "paused", "retired"},
    "qualified": {"approved", "paused", "retired"},
    "approved": {"published", "paused", "retired"},
    "published": {"paused", "retired"},
    "paused": {"qualified", "approved", "published", "retired"},
    "retired": set(),
}
ELIGIBILITY = {"unknown", "eligible", "ineligible"}


def _https_url(value, field):
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
        raise ValueError(f"{field} must be an absolute HTTPS URL")


@dataclass(frozen=True)
class AffiliateOpportunity:
    title: str
    audience_problem: str
    intended_audience: str
    asset_type: str
    evidence_refs: tuple
    program_name: str
    program_url: str
    terms_url: str
    eligibility: str = "unknown"
    commission_terms: str = ""
    payout_conditions: str = ""
    expires_at: str = ""
    state: str = "discovered"
    reviewed_by: str = ""
    review_note: str = ""

    def validate(self):
        for field in ("title", "audience_problem", "intended_audience", "asset_type",
                      "program_name", "commission_terms", "payout_conditions"):
            if not isinstance(getattr(self, field), str) or not getattr(self, field).strip():
                raise ValueError(f"{field} is required")
        if not isinstance(self.evidence_refs, tuple) or not self.evidence_refs:
            raise ValueError("at least one evidence reference is required")
        if any(not isinstance(ref, str) or not ref.strip() for ref in self.evidence_refs):
            raise ValueError("evidence references must be non-empty strings")
        _https_url(self.program_url, "program_url")
        _https_url(self.terms_url, "terms_url")
        if self.eligibility not in ELIGIBILITY:
            raise ValueError("unsupported eligibility status")
        if self.state not in STATES:
            raise ValueError("unsupported opportunity state")
        if self.expires_at:
            try:
                parsed = datetime.fromisoformat(self.expires_at.replace("Z", "+00:00"))
            except ValueError:
                raise ValueError("expires_at must be ISO-8601") from None
            if parsed.tzinfo is None:
                raise ValueError("expires_at must include a timezone")
        if self.state in {"qualified", "approved", "published"} and (
                self.eligibility != "eligible" or not self.reviewed_by.strip()):
            raise ValueError("qualification/approval/publication requires verified eligibility and human reviewer")
        return self

    def to_dict(self):
        self.validate()
        data = asdict(self)
        data["evidence_refs"] = list(self.evidence_refs)
        return data


class OpportunityRegistry:
    """Append-only content-addressed snapshots; transitions never overwrite history."""

    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def save(self, opportunity):
        if not isinstance(opportunity, AffiliateOpportunity):
            raise TypeError("opportunity must be AffiliateOpportunity")
        payload = opportunity.to_dict()
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        record_id = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        envelope = {"record_id": record_id, **payload}
        path = self.root / (record_id + ".json")
        encoded = (json.dumps(envelope, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        try:
            descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            existing = json.loads(path.read_text(encoding="utf-8"))
            if existing != envelope:
                raise RuntimeError("existing opportunity does not match content identifier")
            return {"record_id": record_id, "created": False}
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(encoded)
            handle.flush()
            os.fsync(handle.fileno())
        return {"record_id": record_id, "created": True}

    def transition(self, record_id, new_state, *, eligibility=None, reviewed_by="", review_note=""):
        if not isinstance(record_id, str) or len(record_id) != 64 or any(
                c not in "0123456789abcdef" for c in record_id):
            raise ValueError("record_id must be a lowercase SHA-256 identifier")
        path = self.root / (record_id + ".json")
        try:
            old = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            raise ValueError("opportunity record not found or unreadable") from None
        current = old["state"]
        if new_state not in TRANSITIONS[current]:
            raise ValueError(f"invalid state transition: {current} -> {new_state}")
        payload = {k: v for k, v in old.items() if k != "record_id"}
        payload["evidence_refs"] = tuple(payload["evidence_refs"])
        payload["state"] = new_state
        if eligibility is not None:
            payload["eligibility"] = eligibility
        payload["reviewed_by"] = reviewed_by or payload["reviewed_by"]
        payload["review_note"] = review_note or payload["review_note"]
        return self.save(AffiliateOpportunity(**payload))
