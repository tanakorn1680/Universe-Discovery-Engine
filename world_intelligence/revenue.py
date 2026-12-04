"""Privacy-minimal, append-only revenue measurement primitives.

Amounts are integer satang. Only confirmed commission/refund/cost events affect
net revenue; clicks and conversions are activity metrics, not income.
"""

from dataclasses import asdict, dataclass
from datetime import datetime
import hashlib
import json
from pathlib import Path

EVENT_TYPES = {"click", "conversion", "commission_confirmed", "refund_confirmed", "cost_incurred"}


def _validate_timestamp(value):
    if not isinstance(value, str) or not value:
        raise ValueError("occurred_at must be an ISO-8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise ValueError("occurred_at must be an ISO-8601 timestamp") from None
    if parsed.tzinfo is None:
        raise ValueError("occurred_at must include a timezone")


@dataclass(frozen=True)
class RevenueEvent:
    campaign_id: str
    event_type: str
    occurred_at: str
    amount_satang: int = 0
    reference: str = ""

    def validate(self):
        if not isinstance(self.campaign_id, str) or not self.campaign_id.strip():
            raise ValueError("campaign_id is required")
        if self.event_type not in EVENT_TYPES:
            raise ValueError("unsupported revenue event type")
        _validate_timestamp(self.occurred_at)
        if isinstance(self.amount_satang, bool) or not isinstance(self.amount_satang, int) or self.amount_satang < 0:
            raise ValueError("amount_satang must be a non-negative integer")
        if self.event_type in {"click", "conversion"} and self.amount_satang != 0:
            raise ValueError("click and conversion events cannot record money")
        if self.event_type in {"commission_confirmed", "refund_confirmed", "cost_incurred"} and self.amount_satang <= 0:
            raise ValueError("financial events require a positive amount_satang")
        if not isinstance(self.reference, str):
            raise ValueError("reference must be text")

    def to_dict(self):
        self.validate()
        return asdict(self)


class RevenueLedger:
    """Content-addressed local ledger; safe to replay without duplicate events."""

    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def record(self, event):
        if not isinstance(event, RevenueEvent):
            raise TypeError("event must be a RevenueEvent")
        payload = event.to_dict()
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        event_id = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        envelope = {"event_id": event_id, **payload}
        path = self.root / (event_id + ".json")
        encoded = (json.dumps(envelope, ensure_ascii=False, sort_keys=True, indent=2) + "\\n").encode("utf-8")
        try:
            descriptor = path.open("xb")
        except FileExistsError:
            existing = json.loads(path.read_text(encoding="utf-8"))
            if existing != envelope:
                raise RuntimeError("existing revenue event does not match its content identifier")
            return {"event_id": event_id, "created": False}
        with descriptor:
            descriptor.write(encoded)
            descriptor.flush()
        return {"event_id": event_id, "created": True}

    def summary(self, campaign_id=None):
        totals = {"clicks": 0, "conversions": 0, "confirmed_commission_satang": 0,
                  "refunds_satang": 0, "costs_satang": 0, "event_count": 0}
        for path in sorted(self.root.glob("*.json")):
            try:
                item = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                raise RuntimeError("revenue ledger contains an unreadable event") from None
            if campaign_id is not None and item.get("campaign_id") != campaign_id:
                continue
            totals["event_count"] += 1
            kind = item["event_type"]
            if kind == "click":
                totals["clicks"] += 1
            elif kind == "conversion":
                totals["conversions"] += 1
            elif kind == "commission_confirmed":
                totals["confirmed_commission_satang"] += item["amount_satang"]
            elif kind == "refund_confirmed":
                totals["refunds_satang"] += item["amount_satang"]
            elif kind == "cost_incurred":
                totals["costs_satang"] += item["amount_satang"]
        totals["net_satang"] = (totals["confirmed_commission_satang"]
                                - totals["refunds_satang"] - totals["costs_satang"])
        totals["conversion_rate"] = (totals["conversions"] / totals["clicks"]
                                     if totals["clicks"] else None)
        totals["income_is_confirmed_only"] = True
        return totals
