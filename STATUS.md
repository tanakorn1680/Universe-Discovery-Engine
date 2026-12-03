# Status — 2026-12-03

## Confirmed repository state
- Main branch head before this product-direction update: 6c65be8.
- Scientific validation workflow run #16 (47023545661) completed successfully for 6c65be8.
- engine.py supports Ising 2D, Potts q=3, and noisy cellular-automata experiments.
- Existing infrastructure includes event-sourced state, content-addressed artifacts, resumability, hash verification, and self-tests.
- Existing scientific candidates remain inconclusive where confidence intervals are too broad; no new scientific discovery is claimed.
- practical/ remains optional legacy functionality.

## Product direction
The project is specified as a Personal World Intelligence and Decision Support System:
World Observation → Evidence & Knowledge → Intelligence & Discovery → Forecasting → Decision Intelligence → Personal Assistant → Feedback & Learning.

## Documentation delivered in the product-direction commit
- README mission and architecture aligned.
- VISION rewritten around world intelligence and decision support.
- Technical architecture specifies evidence, knowledge, forecasting, decisions, delivery, privacy, and governance.
- PRODUCT_SPEC defines daily briefs, urgent alerts, weekly reviews, monitoring, and success metrics.
- ROADMAP defines staged delivery and acceptance gates.

## Ingestion foundation implemented
- `world_intelligence/` now contains source validation, RSS 2.0/RSS 1.0 RDF/Atom parsing, source registry loading, bounded fetches, content-addressed raw snapshots, snapshot metadata, normalized records, deduplication, and per-source failure isolation.
- `config/sources.json` records the legacy Bank of Thailand FX RSS endpoint as retired/disabled. A manual GitHub Actions live check on 2026-12-03 returned HTTP 404, so this endpoint must not be enabled.
- BOT's current Exchange Rates product documents the gateway `https://gateway.api.bot.or.th/Stat-ExchangeRate/v2`, the `Authorization` API-key header, and a rate limit of 200 calls/hour (the page also labels quota unlimited). The product page lists daily/monthly/quarterly/annual average-rate operations, but the exact parameter/response schema is not exposed in the retrieved documentation. No API key is configured and no live request has been made.
- Added `world_intelligence/http_json.py`: read-only JSON transport restricted to the official BOT gateway host, HTTPS only, secret from `BOT_API_KEY`, bounded response size, timeout, JSON-root validation, sanitized transport errors, and redirects denied to protect the credential boundary. Four mocked transport tests cover auth, query encoding, missing key, host/scheme rejection, and malformed JSON.
- Validation workflow run #8 (`47103343039`) completed successfully on commit `3494829`: compile passed and all 9 world-intelligence tests passed.
- Manual legacy BOT RSS probe run #1 (`47103349522`) completed with failure because the endpoint returned HTTP 404. This is a source availability failure, not a unit-test failure.

## Not yet implemented
- No production-ready public-data ingestion pipeline; the current foundation has not yet completed a real-source ingestion cycle. The BOT transport is generic infrastructure only, not a completed provider adapter.
- No production knowledge graph or evidence database.
- No real-world forecasting engine or calibrated forecast ledger.
- No scheduled daily/hourly monitoring bot or notification integration.
- No personalized decision engine.

These are planned capabilities, not completed features.

## Next engineering step
Retrieve the BOT Exchange Rates OpenAPI specification from the portal and verify operation path, required parameters, response envelope, and terms. Then implement the provider-specific mapper and mocked schema contract tests. Only after a user supplies a key through GitHub Actions secrets/environment variables should a bounded live read-only request be attempted. Never put credentials in the repository. Preserve the scientific engine unchanged.
