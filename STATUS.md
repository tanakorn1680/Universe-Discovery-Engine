# Status — 2026-12-03

## Confirmed repository state
- The scientific engine remains intact: Ising 2D, Potts q=3, noisy cellular automata (PCA), event-sourced state, content-addressed artifacts, resumability, hash verification, and deterministic self-tests.
- Existing scientific candidates remain inconclusive where confidence intervals are too broad; no new scientific discovery is claimed.
- `practical/` remains optional legacy functionality.

## Product direction
Personal World Intelligence and Decision Support:
World Observation → Evidence & Knowledge → Intelligence & Discovery → Forecasting → Decision Intelligence → Personal Assistant → Feedback & Learning.

## Ingestion foundation
- `world_intelligence/` supports RSS 2.0, RSS 1.0 RDF, Atom, source registry validation, bounded fetching, immutable content-addressed raw snapshots, provenance metadata, normalized records, deduplication, and per-source failure isolation.
- The legacy BOT FX RSS endpoint is retired/disabled after a live GitHub Actions check returned HTTP 404 on 2026-12-03.
- BOT's current Exchange Rates portal documents the gateway `https://gateway.api.bot.or.th/Stat-ExchangeRate/v2`, Authorization API-key header, and a plan rate limit of 200 calls/hour. The official page lists daily/monthly/quarterly/annual operations. See [official product page](https://portal.api.bot.or.th/portal/catalogue-products/exchange-rates-1) and [terms](https://portal.api.bot.or.th/terms).
- `world_intelligence/http_json.py` provides read-only JSON transport restricted to the official BOT gateway host, HTTPS only, `BOT_API_KEY` environment-secret loading, response-size and timeout bounds, JSON validation, sanitized errors, and redirect denial.
- `world_intelligence/bot_exchange.py` adds a provisional daily exchange-rate request, normalizer, and `ingest_daily_exchange_rates()` integration with `EvidenceStore`. Each run stores a deterministic raw JSON snapshot, SHA-256 and source metadata, then writes normalized records linked to that snapshot. Corrected provider responses create a new immutable record version; identical snapshots are idempotent. The normalizer records quote units (JPY per 100, IDR per 1,000, others per 1) and skips completely blank placeholder rows returned for no-data periods. Endpoint path/response envelope remain based on observed third-party examples; the official downloadable OpenAPI spec has not yet been verified. Do not enable live use until checked against that spec.
- Mocked tests cover HTTP transport, BOT response normalization, raw snapshot/provenance storage, idempotent ingestion, and corrected-response versioning. CI discovers every `tests/test_*.py` file.
- No BOT API key is configured and no live API request has been made. Never commit credentials.
- CI run #16 (`47104180620`) completed successfully on adapter commit `bbc4343`: compile passed and all 17 tests passed (4 adapter + 4 transport + 9 ingestion).

## Latest verified CI
- Commit `a606895`: workflow run #26 (`47107319794`) succeeded; compile passed and all 21 tests passed, including raw snapshot/provenance storage, idempotent ingestion, corrected-response versioning, JPY/IDR quote units, and blank no-data rows.

## Not yet implemented
- No real BOT API ingestion run; no production-ready public-data ingestion cycle yet.
- No production knowledge graph/evidence database, real-world forecast ledger, scheduled briefing/notification bot, or personalized decision engine.
- These are planned capabilities, not completed features.

## Next engineering step
1. Compare the provisional BOT adapter against the portal's downloadable OpenAPI specification; correct endpoint, parameters, and response mapping.
2. Run full CI including the new storage integration tests.
3. Only after the official contract is verified and the user provides a BOT API key through a secure GitHub Actions secret, perform one bounded read-only live request.
4. Verify the real response and normalized records before adding another source.
5. Build a traceable daily briefing only after a real source ingestion works.
