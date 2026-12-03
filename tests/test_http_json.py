import unittest

from world_intelligence.http_json import fetch_json


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, limit):
        return self.payload[:limit]


class HttpJsonTests(unittest.TestCase):
    def test_fetches_json_with_authorization_and_query(self):
        captured = {}
        def opener(request, timeout):
            captured["url"] = request.full_url
            captured["authorization"] = request.get_header("Authorization")
            captured["timeout"] = timeout
            return FakeResponse(b'{"result": {"ok": true}}')
        result = fetch_json(
            "https://gateway.api.bot.or.th/Stat-ExchangeRate/v2/DAILY_AVG_EXG_RATE/get",
            {"start_period": "2026-12-01", "end_period": "2026-12-02"},
            environ={"BOT_API_KEY": "test-secret"}, opener=opener,
        )
        self.assertTrue(result["result"]["ok"])
        self.assertEqual(captured["authorization"], "test-secret")
        self.assertIn("start_period=2026-12-01", captured["url"])
        self.assertEqual(captured["timeout"], 15)

    def test_missing_key_fails_before_network(self):
        with self.assertRaisesRegex(RuntimeError, "BOT_API_KEY"):
            fetch_json("https://gateway.api.bot.or.th/example", environ={}, opener=lambda *a, **k: self.fail("network called"))

    def test_rejects_unapproved_host_and_http(self):
        for url in ("http://gateway.api.bot.or.th/x", "https://example.org/x"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                fetch_json(url, api_key="x", opener=lambda *a, **k: self.fail("network called"))

    def test_rejects_non_json_and_scalar_json(self):
        for payload in (b"not json", b"42"):
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                fetch_json("https://gateway.api.bot.or.th/x", api_key="x", opener=lambda *a, **k: FakeResponse(payload))


if __name__ == "__main__":
    unittest.main()
