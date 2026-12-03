"""Bank of Thailand exchange-rate adapter.

The operation and response shape are isolated here so they can be revised
against the downloadable provider specification before live activation.
No network request is made at import time.
"""
from datetime import date
from decimal import Decimal, InvalidOperation

from .http_json import fetch_json

BASE_URL = "https://gateway.api.bot.or.th/Stat-ExchangeRate/v2"
DAILY_PATH = "/DAILY_AVG_EXG_RATE/"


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
        if not isinstance(period, str) or not isinstance(currency, str):
            raise ValueError("BOT row is missing period or currency_id")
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
        records.append({
            "source_id": source_id,
            "external_id": f"{period}:{currency}",
            "record_type": "daily_exchange_rate",
            "event_time": period,
            "currency": currency,
            "unit": "THB per 1 unit of foreign currency",
            "rates": rates,
        })
    return records


def fetch_daily_exchange_rates(start_period: str, end_period: str, currency: str | None = None,
                               api_key: str | None = None, environ=None, fetcher=fetch_json) -> list[dict]:
    """Fetch one bounded daily range. Provider currently limits range per request."""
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
    payload = fetcher(BASE_URL + DAILY_PATH, params=params, api_key=api_key, environ=environ)
    return normalize_daily_exchange_response(payload)
