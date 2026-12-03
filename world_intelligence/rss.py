import hashlib
import json
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from .models import SourceSpec

USER_AGENT = "UniverseIntelligenceBot/0.2 (public-feed reader)"
MAX_FEED_BYTES = 5 * 1024 * 1024
RSS1 = "http://purl.org/rss/1.0/"
DC = "http://purl.org/dc/elements/1.1/"
ATOM = "http://www.w3.org/2005/Atom"


def fetch_feed(url: str, timeout: int = 20) -> bytes:
    request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml"})
    with urlopen(request, timeout=timeout) as response:
        payload = response.read(MAX_FEED_BYTES + 1)
    if len(payload) > MAX_FEED_BYTES:
        raise ValueError("feed exceeds configured size limit")
    return payload


def _child_text(element, name: str, namespace: str = "") -> str:
    child = element.find(f"{{{namespace}}}{name}" if namespace else name)
    return (child.text or "").strip() if child is not None and child.text else ""


def _published(value: str) -> str | None:
    if not value:
        return None
    try:
        parsed = parsedate_to_datetime(value)
    except (TypeError, ValueError, OverflowError):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except (TypeError, ValueError, OverflowError):
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc).isoformat()


def _record(title: str, link: str, guid: str, description: str, published: str) -> dict | None:
    item = {
        "title": title.strip(),
        "link": link.strip(),
        "guid": guid.strip(),
        "description": description.strip(),
        "published_at": _published(published.strip()),
    }
    return item if item["title"] or item["link"] or item["guid"] else None


def parse_rss(payload: bytes) -> list[dict]:
    root = ElementTree.fromstring(payload)
    items = []

    # RSS 2.0
    rss2_items = root.findall("./channel/item")
    for node in rss2_items:
        item = _record(
            _child_text(node, "title"), _child_text(node, "link"),
            _child_text(node, "guid"), _child_text(node, "description"),
            _child_text(node, "pubDate"),
        )
        if item:
            items.append(item)
    if items:
        return items

    # RSS 1.0 / RDF, used by some official data feeds.
    for node in root.findall(f".//{{{RSS1}}}item"):
        item = _record(
            _child_text(node, "title", RSS1),
            _child_text(node, "link", RSS1),
            node.attrib.get("{http://www.w3.org/1999/02/22-rdf-syntax-ns#}about", ""),
            _child_text(node, "description", RSS1),
            _child_text(node, "date", DC),
        )
        if item:
            items.append(item)
    if items:
        return items

    # Atom
    for node in root.findall(f".//{{{ATOM}}}entry"):
        link_node = node.find(f"{{{ATOM}}}link")
        item = _record(
            _child_text(node, "title", ATOM),
            link_node.attrib.get("href", "") if link_node is not None else "",
            _child_text(node, "id", ATOM),
            _child_text(node, "summary", ATOM) or _child_text(node, "content", ATOM),
            _child_text(node, "published", ATOM) or _child_text(node, "updated", ATOM),
        )
        if item:
            items.append(item)
    return items


def ingest_rss(source: SourceSpec, store, fetcher=fetch_feed) -> dict:
    source.validate()
    if not source.enabled:
        return {"source_id": source.source_id, "items_seen": 0, "items_added": 0, "skipped": True}
    payload = fetcher(source.url)
    if len(payload) > MAX_FEED_BYTES:
        raise ValueError("feed exceeds configured size limit")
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
            "documentation_url": source.documentation_url,
            "external_id": external_id,
            # A changed item with the same publisher GUID is a correction, not a duplicate.
            # Hash normalized content so each distinct version remains immutable.
            "version": hashlib.sha256(
                json.dumps(item, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            ).hexdigest(),
            "item": item,
            "raw_snapshot_sha256": snapshot["sha256"],
            "snapshot_retrieved_at": snapshot["retrieved_at"],
            "raw_snapshot_path": snapshot["raw_path"],
        }
        if store.save_record(normalized):
            added += 1
    return {"source_id": source.source_id, "items_seen": len(items), "items_added": added, "snapshot_sha256": snapshot["sha256"]}
