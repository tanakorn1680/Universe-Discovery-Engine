"""Bounded public World Bank Indicators API ingestion for Thailand."""
import hashlib
import json
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen

from .models import SourceSpec

API_HOST = "api.worldbank.org"
MAX_RESPONSE_BYTES = 5 * 1024 * 1024
USER_AGENT = "UniverseIntelligenceBot/0.4 (read-only public-data client)"
INDICATORS = {
    "NY.GDP.MKTP.KD.ZG": "GDP growth (annual %)",
    "FP.CPI.TOTL.ZG": "Inflation, consumer prices (annual %)",
    "SL.UEM.TOTL.ZS": "Unemployment, total (% of total labor force)",
}


def fetch_world_bank(url, params=None, timeout=45):
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname != API_HOST or parsed.username or parsed.password:
        raise ValueError("World Bank API URL must use the approved HTTPS host")
    if parsed.query or parsed.fragment:
        raise ValueError("Pass World Bank query parameters separately")
    query = urlencode(params or {})
    request = Request(url + ("?" + query if query else ""), headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    }, method="GET")
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = response.read(MAX_RESPONSE_BYTES + 1)
    except HTTPError as exc:
        raise RuntimeError(f"World Bank API request failed with HTTP {exc.code}") from None
    except (URLError, TimeoutError) as exc:
        raise RuntimeError(f"World Bank API transport failed: {type(exc).__name__}") from None
    if len(payload) > MAX_RESPONSE_BYTES:
        raise ValueError("World Bank API response exceeds configured size limit")
    try:
        decoded = json.loads(payload.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("World Bank API response is not valid UTF-8 JSON") from None
    if not isinstance(decoded, list) or len(decoded) != 2 or not isinstance(decoded[0], dict):
        raise ValueError("World Bank API response has an unexpected envelope")
    return decoded


def ingest_world_bank(source: SourceSpec, store, fetcher=fetch_world_bank):
    source.validate()
    if not source.enabled:
        return {"source_id": source.source_id, "items_seen": 0, "items_added": 0, "skipped": True}
    indicators = ";".join(INDICATORS)
    url = f"https://{API_HOST}/v2/country/TH/indicator/{indicators}"
    payload = fetcher(url, {"format": "json", "source": 2, "mrnev": 5, "per_page": 100})
    metadata, observations = payload
    if not isinstance(metadata, dict) or not isinstance(observations, list):
        raise ValueError("World Bank API returned no observation list")
    if metadata.get("pages", 1) != 1:
        raise ValueError("World Bank API response unexpectedly requires pagination")
    if len(observations) > 100:
        raise ValueError("World Bank API returned more observations than requested")
    snapshot_bytes = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    snapshot = store.save_snapshot(source, snapshot_bytes)
    added = 0
    for observation in observations:
        if not isinstance(observation, dict):
            raise ValueError("World Bank observation must be an object")
        indicator = observation.get("indicator") or {}
        country = observation.get("country") or {}
        code = indicator.get("id")
        if code not in INDICATORS or country.get("id") != "TH":
            raise ValueError("World Bank observation is outside the configured indicator/country scope")
        year = observation.get("date")
        if not isinstance(year, str) or not re.fullmatch(r"\d{4}", year):
            raise ValueError("World Bank observation has an invalid annual date")
        value = observation.get("value")
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float))):
            raise ValueError("World Bank observation value must be numeric or null")
        external_id = f"{code}:{year}"
        item = {
            "indicator_code": code,
            "indicator": indicator.get("value") or INDICATORS[code],
            "country_code": "TH",
            "country": country.get("value") or "Thailand",
            "year": year,
            "value": value,
            "unit": observation.get("unit") or "",
            "observation_status": observation.get("obs_status") or "",
            "source_note": observation.get("sourceNote") or "",
            "source_organization": observation.get("sourceOrganization") or "",
            "source_url": url,
        }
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
        "items_seen": len(observations),
        "items_added": added,
        "snapshot_sha256": snapshot["sha256"],
        "indicators": sorted({(item.get("indicator") or {}).get("id") for item in observations}),
    }
