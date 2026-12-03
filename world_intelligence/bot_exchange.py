"""Bank of Thailand exchange-rate adapter.

The operation and response shape are isolated here so they can be revised
against the downloadable provider specification before live activation.
No network request is made at import time.
"""
from datetime import date
from decimal import Decimal, InvalidOperation

import json

from .http_json import fetch_json
from .models import SourceSpec

BASE_URL = "https://gateway.api.bot.or.th/Stat-ExchangeRate/v2"
DAILY_PATH = "/DAILY_AVG_EXG_RATE/"
# The portal confirms the product and listen path, but the downloadable OpenAPI
# contract (query parameters and response schema) has not been verified yet.
# Keep real network calls blocked until that contract is reviewed.
OFFICIAL_SPEC_VERIFIED = False


def _require_verified_contract(fetcher):
    if fetcher is fetch_json and not OFFICIAL_SPEC_VERIFIED:
        raise RuntimeError("BOT OpenAPI contract is unverified; live requests are disabled")


def normalize_daily_exchange_response(payload: dict, source_id: str = "bot-exchange-rates") -> list[dict]:
    """Normalize the documented result.data.data_detail response envelope.

    Monetary rates remain decimal strings; never coerce them to binary floats.
    """
    try:
        details = payload["result"]["data"]["data_detail"]
    except (KeyError, TypeError):
        raise ValueError("BOT response is missing result.data.data_detail") from None
    if not isinstance(details, list):
        raise ValueError("BOT data_detail must be an array")

    records = []
    for row in details:
        if not isinstance(row, dict):
            raise ValueError("BOT data_detail rows must be objects")
        period = row.get("period")
        currency = row.get("currency_id")
        # BOT may return placeholder rows with every field empty when the
        # requested range has no published observations (e.g. holidays).
        if period in (None, ""):
            continue
        if not isinstance(currency, str) or not currency:
            raise ValueError("BOT row is missing currency_id")
        if not isinstance(period, str):
            raise ValueError("BOT period must be an ISO date")
        try:
            date.fromisoformat(period)
        except ValueError:
            raise ValueError("BOT period must be an ISO date") from None
        rates = {}
        for field in ("buying_sight", "buying_transfer", "selling", "mid_rate"):
            value = row.get(field)
            if value in (None, ""):
                rates[field] = None
                continue
            try:
                rates[field] = format(Decimal(str(value)), "f")
            except InvalidOperation:
                raise ValueError(f"BOT {field} must be a decimal value") from None
        quote_units = {"JPY": 100, "IDR": 1000}.get(currency.upper(), 1)
        records.append({
            "source_id": source_id,
            "external_id": f"{period}:{currency.upper()}",
            "record_type": "daily_exchange_rate",
            "event_time": period,
            "currency": currency.upper(),
            "quote_units": quote_units,
            "unit": f"THB per {quote_units} {currency.upper()}",
            "rates": rates,
        })
    return records


def _request_params(start_period: str, end_period: str, currency: str | None) -> dict:
    start = date.fromisoformat(start_period)
    end = date.fromisoformat(end_period)
    if end < start:
        raise ValueError("end_period must not precede start_period")
    if (end - start).days > 30:
        raise ValueError("request at most 31 calendar days per call")
    params = {"start_period": start_period, "end_period": end_period}
    if currency:
        if len(currency) != 3 or not currency.isalpha():
            raise ValueError("currency must be a three-letter code")
        params["currency"] = currency.upper()
    return params


def fetch_daily_exchange_rates(start_period: str, end_period: str, currency: str | None = None,
                               api_key: str | None = None, environ=None, fetcher=fetch_json) -> list[dict]:
    """Fetch and normalize one bounded daily range; adapter schema is provisional."""
    _require_verified_contract(fetcher)
    params = _request_params(start_period, end_period, currency)
    payload = fetcher(BASE_URL + DAILY_PATH, params=params, api_key=api_key, environ=environ)
    return normalize_daily_exchange_response(payload)


def ingest_daily_exchange_rates(start_period: str, end_period: str, store, currency: str | None = None,
                                api_key: str | None = None, environ=None, fetcher=fetch_json) -> dict:
    """Fetch once, retain immutable raw evidence, then save provenance-linked records.

    This adapter remains disabled for production until its request/response contract
    is checked against the official BOT OpenAPI specification.
    """
    _require_verified_contract(fetcher)
    params = _request_params(start_period, end_period, currency)
    source = SourceSpec(
        source_id="bot-exchange-rates",
        url=BASE_URL + DAILY_PATH,
        publisher="Bank of Thailand",
        domain="thai-economy-and-currency",
        license="BOT API terms apply; review permitted use and redistribution before production",
        terms_url="https://portal.api.bot.or.th/terms",
        documentation_url="https://portal.api.bot.or.th/portal/catalogue-products/exchange-rates-1",
        enabled=False,
        update_interval_minutes=1440,
    )
    source.validate()
    payload = fetcher(BASE_URL + DAILY_PATH, params=params, api_key=api_key, environ=environ)
    raw_bytes = (json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    snapshot = store.save_snapshot(source, raw_bytes)
    records = normalize_daily_exchange_response(payload, source.source_id)
    added = 0
    for record in records:
        record.update({
            "version": snapshot["sha256"],
            "snapshot_sha256": snapshot["sha256"],
            "raw_path": snapshot["raw_path"],
            "source_url": snapshot["source_url"],
            "publisher": snapshot["publisher"],
            "license": snapshot["license"],
            "terms_url": snapshot["terms_url"],
            "documentation_url": snapshot["documentation_url"],
            "retrieved_at": snapshot["retrieved_at"],
        })
        added += int(store.save_record(record))
    return {
        "source_id": source.source_id,
        "records_received": len(records),
        "records_added": added,
        "snapshot_sha256": snapshot["sha256"],
        "raw_path": snapshot["raw_path"],
        "retrieved_at": snapshot["retrieved_at"],
    }
