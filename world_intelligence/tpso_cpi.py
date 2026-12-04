"""Bounded, read-only TPSO monthly CPI adapter.

The official API documents GET MasterData and POST Month. This adapter keeps
provider responses intact as raw evidence and rejects unknown response shapes.
"""
import hashlib
import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from .models import SourceSpec

API_HOST = "index-api.tpso.go.th"
MASTER_URL = f"https://{API_HOST}/OpenApi/Cpig/Month/MasterData"
MONTH_URL = f"https://{API_HOST}/OpenApi/Cpig/Month"
MAX_RESPONSE_BYTES = 5 *  1024 * 1024
USER_AGENT = "UniverseIntelligenceBot/0.5 (read-only public-data client)"
NATIONAL_TYPE_CODE = "TG"


def fetch_tpso_json(url, method="GET", body=None, timeout=20):
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname != API_HOST or parsed.username or parsed.password:
        raise ValueError("TPSO API URL must use the approved HTTPS host")
    if parsed.query or parsed.fragment:
        raise ValueError("TPSO API URL must not include query or fragment")
    if method not in {"GET", "POST"}:
        raise ValueError("TPSO API method is not allowed")
    data = None
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if method == "POST":
        if not isinstance(body, dict):
            raise ValueError("TPSO POST body must be an object")
        data = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        headers["Content-Type"] = "application/json"
    elif body is not None:
        raise ValueError("TPSO GET request cannot include a body")
    request = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = response.read(MAX_RESPONSE_BYTES + 1)
    except HTTPError as exc:
        try:
            detail = exc.read(2048).decode("utf-8", errors="replace")
            detail = " ".join(detail.split())[:500]
        except Exception:
            detail = ""
        suffix = f": {detail}" if detail else ""
        raise RuntimeError(f"TPSO API request failed with HTTP {exc.code}{suffix}") from None
    except (URLError, TimeoutError) as exc:
        raise RuntimeError(f"TPSO API transport failed: {type(exc).__name__}") from None
    if len(payload) > MAX_RESPONSE_BYTES:
        raise ValueError("TPSO API response exceeds configured size limit")
    try:
        decoded = json.loads(payload.decode("utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("TPSO API response is not valid UTF-8 JSON") from None
    if not isinstance(decoded, (dict, list)):
        raise ValueError("TPSO API JSON root must be an object or array")
    return decoded


def _master_types(payload):
    if isinstance(payload, list):
        types = payload
    elif isinstance(payload, dict) and isinstance(payload.get("types"), list):
        types = payload["types"]
    else:
        raise ValueError("TPSO master-data response has an unexpected types collection")
    if not types or any(not isinstance(item, dict) for item in types):
        raise ValueError("TPSO master-data response contains no valid type entries")
    return types


def _latest_period(master):
    candidates = []
    _master_types(master)
    if isinstance(master, dict) and isinstance(master.get("dataAvailablePeriods"), list):
        period_groups = [master["dataAvailablePeriods"]]
    else:
        period_groups = [region.get("dataAvailablePeriods", []) for region in _master_types(master)]
    for periods in period_groups:
        if not isinstance(periods, list):
            continue
        for period in periods:
            if not isinstance(period, dict) or period.get("periodType") != "month":
                continue
            year, month, base = period.get("endYear"), period.get("endPeriod"), period.get("yearBase")
            if all(isinstance(value, int) and not isinstance(value, bool) for value in (year, month, base)):
                if 1 <= month <= 12 and 2400 <= year <= 2700 and 2400 <= base <= 2700:
                    candidates.append((year, month, base))
    if not candidates:
        raise ValueError("TPSO master data has no valid monthly period")
    return max(candidates, key=lambda item: (item[0], item[1]))


def _response_rows(payload):
    if isinstance(payload, list):
        rows = payload
    elif isinstance(payload, dict) and isinstance(payload.get("data"), list):
        rows = payload["data"]
    else:
        raise ValueError("TPSO monthly CPI response has an unexpected row collection")
    if any(not isinstance(row, dict) for row in rows):
        raise ValueError("TPSO CPI response contains a non-object row")
    return rows


def ingest_tpso_cpi(source: SourceSpec, store, fetcher=fetch_tpso_json):
    source.validate()
    if not source.enabled:
        return {"source_id": source.source_id, "items_seen": 0, "items_added": 0, "skipped": True}
    master = fetcher(MASTER_URL, method="GET")
    year, month, year_base = _latest_period(master)
    available_types = {str(item.get("code")) for item in _master_types(master)}
    if NATIONAL_TYPE_CODE not in available_types:
        raise ValueError("TPSO master data does not advertise the configured national CPI type")
    request_body = {
        "yearBase": year_base,
        "year": year,
        "month": month,
        "type": NATIONAL_TYPE_CODE,
        "commodities": [],
    }
    payload = fetcher(MONTH_URL, method="POST", body=request_body)
    rows = _response_rows(payload)
    if len(rows) > 500:
        raise ValueError("TPSO CPI response exceeds the configured row limit")
    snapshot_payload = {
        "master_data": master,
        "request": {"method": "POST", "url": MONTH_URL, "body": request_body},
        "response": payload,
    }
    snapshot_bytes = json.dumps(snapshot_payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    snapshot = store.save_snapshot(source, snapshot_bytes)
    added = 0
    for row in rows:
        required = ("year", "month", "yearBase", "commodityCode", "index")
        if any(key not in row for key in required):
            raise ValueError("TPSO CPI row is missing required documented fields")
        if row["year"] != year or row["month"] != month or row["yearBase"] != year_base:
            raise ValueError("TPSO CPI row period does not match the requested period")
        if str(row.get("type") or "") != NATIONAL_TYPE_CODE:
            raise ValueError("TPSO CPI row is outside the configured national type")
        if not isinstance(row["commodityCode"], (str, int)):
            raise ValueError("TPSO CPI commodity code must be text or integer")
        for field in ("index", "change", "changeYear", "changeAVG"):
            value = row.get(field)
            if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float))):
                raise ValueError(f"TPSO CPI {field} must be numeric or null")
        item = {
            "country": "Thailand",
            "region_code": str(row.get("type") or NATIONAL_TYPE_CODE),
            "region": row.get("typeName") or "Thailand",
            "commodity_code": str(row["commodityCode"]),
            "commodity": row.get("commodityNameTH") or "",
            "year": year,
            "month": month,
            "year_base": year_base,
            "cpi_index": row.get("index"),
            "change": row.get("change"),
            "change_year": row.get("changeYear"),
            "change_average": row.get("changeAVG"),
            "level": row.get("level"),
            "created_at": row.get("createdAt") or "",
            "source_url": MONTH_URL,
        }
        external_id = f"{item['region_code']}:{item['commodity_code']}:{year:04d}-{month:02d}:base-{year_base}"
        version = hashlib.sha256(json.dumps(item, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
        normalized = {
            "record_type": "indicator_observation",
            "source_id": source.source_id,
            "publisher": source.publisher,
            "domain": source.domain,
            "source_url": source.url,
            "license": source.license,
            "terms_url": source.terms_url,
            "documentation_url": source.documentation_url,
            "external_id": external_id,
            "version": version,
            "item": item,
            "raw_snapshot_sha256": snapshot["sha256"],
            "snapshot_retrieved_at": snapshot["retrieved_at"],
            "raw_snapshot_path": snapshot["raw_path"],
        }
        if store.save_record(normalized):
            added += 1
    return {
        "source_id": source.source_id,
        "items_seen": len(rows),
        "items_added": added,
        "snapshot_sha256": snapshot["sha256"],
        "period": f"{year:04d}-{month:02d}",
        "year_base": year_base,
    }
