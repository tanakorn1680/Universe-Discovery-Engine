import hashlib
import json
from datetime import timezone
from email.utils import parsedate_to_datetime
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from .models import SourceSpec

USER_AGENT = "UniverseIntelligenceBot/0.1 (public-feed reader)"
MAX_FEED_BYTES = 5 * 1024 * 1024


def fetch_feed(url: str, timeout: int = 20) -> bytes:
    request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml"})
    with urlopen(request, timeout=timeout) as response:
        payload = response.read(MAX_FEED_BYTES + 1)
    if len(payload) > MAX_FEED_BYTES:
        raise ValueError("feed exceeds configured size limit")
    return payload


def _text(element, name: str) -> str:
    child = element.find(name)
    return (child.text or "").strip() if child is not None else ""


def _published(value: str) -> str | None:
    if not value:
        return None
    try:
        parsed = parsedate_to_datetime(value)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc).isoformat()
    except (TypeError, ValueError, OverflowError):
        return None


def parse_rss(payload: bytes) -> list[dict]:
    root = ElementTree.fromstring(payload)
    items = []
    for item in root.findall(".//item"):
        record = {
            "title": _text(item, "title"),
            "link": _text(item, "link"),
            "guid": _text(item, "guid"),
            "description": _text(item, "description"),
            "published_at": _published(_text(item, "pubDate")),
        }
        if record["title"] or record["link"] or record["guid"]:
            items.append(record)
    return items


def ingest_rss(source: SourceSpec, store, fetcher=fetch_feed) -> dict:
    source.validate()
    if not source.enabled:
        return {"source_id": source.source_id, "items_seen": 0, "items_added": 0, "skipped": True}
    payload = fetcher(source.url)
    snapshot = store.save_snapshot(source, payload)
    items = parse_rss(payload)
    added = 0
    for item in items:
        external_id = item["guid"] or item["link"] or hashlib.sha256(
            json.dumps(item, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()
        normalized = {
            "record_type": "source_item",
            "source_id": source.source_id,
            "publisher": source.publisher,
            "domain": source.domain,
            "source_url": source.url,
            "license": source.license,
            "terms_url": source.terms_url,
            "external_id": external_id,
            "item": item,
            "raw_snapshot_sha256": snapshot["sha256"],
            "snapshot_retrieved_at": snapshot["retrieved_at"],
            "raw_snapshot_path": snapshot["raw_path"],
        }
        if store.save_record(normalized):
            added += 1
    return {"source_id": source.source_id, "items_seen": len(items), "items_added": added, "snapshot_sha256": snapshot["sha256"]}
