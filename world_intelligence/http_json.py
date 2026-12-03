"""Bounded, read-only JSON transport for approved official API hosts.

Endpoint paths and query parameters must come from a verified API specification;
this module deliberately does not guess provider-specific contracts.
"""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

API_HOSTS = {"gateway.api.bot.or.th"}
MAX_JSON_BYTES = 5 * 1024 * 1024
USER_AGENT = "UniverseIntelligenceBot/0.3 (read-only public-data client)"


class _DenyRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _open_no_redirect(request, timeout):
    return build_opener(_DenyRedirects()).open(request, timeout=timeout)


def fetch_json(url: str, params: dict | None = None, api_key: str | None = None,
               environ=None, timeout: int = 15, opener=_open_no_redirect) -> dict | list:
    """Fetch JSON over HTTPS using a secret Authorization header.

    The allowlist prevents accidental credential disclosure to arbitrary hosts.
    Redirects are not followed because urllib's default redirect behavior is not
    an acceptable credential-boundary guarantee for this client.
    """
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in API_HOSTS or parsed.username or parsed.password:
        raise ValueError("API URL must use an approved HTTPS host")
    if parsed.query or parsed.fragment:
        raise ValueError("Pass query parameters separately; URL query and fragment are not accepted")
    if params and any(not isinstance(k, str) or not isinstance(v, (str, int, float)) for k, v in params.items()):
        raise ValueError("query parameters must be scalar strings or numbers")

    env = os.environ if environ is None else environ
    token = api_key or env.get("BOT_API_KEY")
    if not token or not token.strip():
        raise RuntimeError("BOT_API_KEY is not configured")
    query = urlencode(params or {})
    request_url = url + (("?" + query) if query else "")
    request = Request(request_url, headers={
        "Authorization": token.strip(),
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    }, method="GET")
    try:
        with opener(request, timeout=timeout) as response:
            payload = response.read(MAX_JSON_BYTES + 1)
    except HTTPError as exc:
        raise RuntimeError(f"API request failed with HTTP {exc.code}") from None
    except (URLError, TimeoutError) as exc:
        raise RuntimeError(f"API transport failed: {type(exc).__name__}") from None
    if len(payload) > MAX_JSON_BYTES:
        raise ValueError("API response exceeds configured size limit")
    try:
        decoded = json.loads(payload.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("API response is not valid UTF-8 JSON") from None
    if not isinstance(decoded, (dict, list)):
        raise ValueError("API JSON root must be an object or array")
    return decoded
