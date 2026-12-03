# Status — 2026-12-03

## Confirmed repository state
- The scientific engine remains intact: Ising 2D, Potts q=3, noisy cellular automata (PCA), event-sourced state, content-addressed artifacts, resumability, hash verification, and deterministic self-tests.
- Existing scientific candidates remain inconclusive where confidence intervals are too broad; no new scientific discovery is claimed.
- `practical/` remains optional legacy functionality.

## Product direction
Personal World Intelligence and Decision Support:
World Observation → Evidence & Knowledge → Intelligence & Discovery → Forecasting → Decision Intelligence → Personal Assistant → Feedback & Learning.

## Evidence, claims, and change detection
- RSS/RDF/Atom ingestion now versions each normalized feed item by a SHA-256 hash of its normalized content. If a publisher edits an item but keeps the same GUID, the correction is stored as a new immutable version instead of being silently discarded as a duplicate.
- `world_intelligence/changes.py` compares successive versions of the same source item and reports exactly which fields changed, with links to both before/after raw snapshot hashes and observation time. First-seen items and repeated identical versions are not reported as changes. The detector explicitly does not infer the reason or significance of a revision.
- `world_intelligence/claims.py` defines typed epistemic statuses: observed, reported, inferred, hypothesis, and forecast. Claims require at least one SHA-256 evidence-snapshot reference and a timezone-aware creation timestamp.
- `world_intelligence/claims.py` defines typed epistemic statuses: observed, reported, inferred, hypothesis, and forecast. Claims require at least one SHA-256 evidence-snapshot reference and a timezone-aware creation timestamp.
- Forecast claims alone may carry a probability/confidence value, constrained to 0–1, and must declare a horizon and resolution criteria. This prevents unsupported probability fields on ordinary observations and makes forecasts resolvable.
- `EvidenceStore.save_claim()` stores claims append-only and content-addressed; identical claim+evidence payloads are idempotent. Claim storage is a schema foundation, not yet an automated claim-extraction or reasoning pipeline.
- `world_intelligence/entities.py` adds a curated entity catalog and conservative exact-alias matching over normalized titles/descriptions. Each mention records entity ID/type, matched alias, field and text offsets, source/item identity, record ID when available, and raw snapshot SHA-256. Duplicate IDs and aliases ambiguous across entities are rejected; matching is case-insensitive and respects word boundaries. A mention means only that text names an entity—not that the entity caused or is materially connected to the reported event. The catalog starts empty in `config/entities.json`; no real-world entity set is enabled by default.
- `python -m world_intelligence.linking --store state-world-intelligence --entities config/entities.json` runs an explicit offline linking pass over stored records. It persists deterministic mentions under `entity_mentions/`, keyed by content hash and annotated with transformation name/version. Repeated runs are idempotent; new record versions produce new evidence-linked mentions. This is deliberately separate from ingestion-time enrichment.
- `world_intelligence/earthquakes.py` summarizes stored USGS records into magnitude bands and a latest-event list, preserving each event's source URL, record ID, and raw snapshot hash. It deliberately does not infer damage, local shaking, tsunami risk, or personal safety from magnitude alone.
- `world_intelligence/backup.py` exports/imports raw evidence, normalized records, claims, and entity mentions in a versioned ZIP with per-file SHA-256 verification, path/symlink checks, size/count limits, conflict refusal, and idempotent restore. It provides a portable persistence primitive; no remote storage or recurring schedule is configured.
- `world_intelligence/health.py` checks each enabled source for first ingestion, snapshot freshness (default threshold: three polling intervals), and raw snapshot hash integrity. Disabled sources do not make the store unhealthy. It does not claim that a source is currently reachable; that requires a live ingestion run.

## Ingestion foundation
- `python -m world_intelligence.run --check` now reports source-registry readiness without making network requests. It distinguishes enabled/disabled entries and exits with status 2 when no source is enabled. This is a configuration check, not proof that a provider endpoint is reachable or that its data is fresh.
- `world_intelligence/` supports RSS 2.0, RSS 1.0 RDF, Atom, source registry validation, bounded fetching, immutable content-addressed raw snapshots, provenance metadata, normalized records, deduplication, and per-source failure isolation.
- The official USGS past-day earthquake Atom feed is the first enabled ingestion source (five-minute configured polling interval; the feed documentation says updates are published every minute). A live GitHub Actions smoke test succeeded: 200 items fetched and stored, then a second identical run returned the same snapshot hash and added zero duplicate records. The legacy BOT FX RSS endpoint remains retired/disabled after a live GitHub Actions check returned HTTP 404 on 2026-12-03.
- BOT's current Exchange Rates portal documents the gateway `https://gateway.api.bot.or.th/Stat-ExchangeRate/v2`, Authorization API-key header, and a plan rate limit of 200 calls/hour. The official page lists daily/monthly/quarterly/annual operations. See [official product page](https://portal.api.bot.or.th/portal/catalogue-products/exchange-rates-1) and [terms](https://portal.api.bot.or.th/terms).
- `world_intelligence/http_json.py` provides read-only JSON transport restricted to the official BOT gateway host, HTTPS only, `BOT_API_KEY` environment-secret loading, response-size and timeout bounds, JSON validation, sanitized errors, and redirect denial.
- `world_intelligence/bot_exchange.py` adds a provisional daily exchange-rate request, normalizer, and `ingest_daily_exchange_rates()` integration with `EvidenceStore`. The official portal confirms the Exchange Rates product, `/Stat-ExchangeRate/v2` listen path, daily operation, and `Authorization` API-key header, but the downloadable OpenAPI parameter/response schema is still not verified. The default live transport is now fail-closed until `OFFICIAL_SPEC_VERIFIED` is deliberately changed after contract review; injected mock fetchers remain available for offline tests. Each run stores a deterministic raw JSON snapshot, SHA-256 and source metadata, then writes normalized records linked to that snapshot. Corrected provider responses create a new immutable record version; identical snapshots are idempotent. The normalizer records quote units (JPY per 100, IDR per 1,000, others per 1) and skips completely blank placeholder rows returned for no-data periods. Endpoint path/response envelope remain based on observed third-party examples; the official downloadable OpenAPI spec has not yet been verified. Do not enable live use until checked against that spec.
- Mocked tests cover HTTP transport, BOT response normalization, raw snapshot/provenance storage, idempotent ingestion, and corrected-response versioning. CI discovers every `tests/test_*.py` file.
- No BOT API key is configured and no live API request has been made. Never commit credentials. Do not bypass the unverified-contract guard for production calls.
- Earlier CI run #16 (`47104180620`) validated the first adapter version with 17 tests; superseded by the latest full validation below.

## Latest verified CI
- Commit `2224f39`: workflow run #68 (`47131434255`) succeeded; compile passed and all 50 tests passed, including three new earthquake-summary tests.
- Commit `2e16b03`: workflow run #53 (`47129281519`) succeeded; compile passed and all 44 tests passed. Coverage includes conservative entity matching, persisted offline linking, evidence and transformation lineage, repeat-run idempotency, new record versions, corrupt-record fail-closed behavior, and existing ingestion/claims/change-detection tests.
- Commit `6f0ce9e`: workflow run #36 (`47125877439`) succeeded; all 32 tests passed, including five change-detection tests covering first-seen items, revisions, duplicate versions, successive changes, and missing provenance.
- Commit `7d61c07`: workflow run #33 (`47125118951`) succeeded; all 27 tests passed, including six new claim-validation and storage tests. The workflow also runs Python compile checks.
- Commit `cd8fd36`: workflow run #30 (`47124386946`) succeeded; compile passed and all 21 tests passed. Coverage includes raw snapshot/provenance storage, idempotent ingestion, corrected-response versioning, JPY/IDR quote units, blank no-data rows, and stable original retrieval timestamps for identical snapshots. The subsequent documentation-only status update is commit `6f905e4`.

## Not yet implemented
- The first USGS live ingestion and repeat-run idempotency check are confirmed in GitHub Actions run #2 (`47130779355`). No real BOT API ingestion run has been made.
- No production knowledge graph/evidence database, automated claim extraction, cross-source contradiction analysis, real-world forecast ledger/backtesting, scheduled briefing/notification bot, or personalized decision engine. The earthquake summary is a deterministic first-domain report, not a general intelligence conclusion.
- These are planned capabilities, not completed features.

## Next engineering step
1. Design persistent scheduled ingestion storage and a compact run-health report. GitHub-hosted runners are ephemeral, so a schedule must explicitly restore/persist the evidence store before it can claim continuity.
2. Keep `config/entities.json` curated and empty until real source coverage justifies reviewed aliases; do not seed speculative entities.
3. Evaluate entity-linking precision and false positives on a reviewed real corpus before using mentions for cross-source analysis.
2. Obtain the downloadable official OpenAPI specification from the BOT portal (the public product page exposes a DOWNLOAD SPEC button but not its file URL in the accessible page text), then verify the provisional endpoint, parameters, response schema, and currency-unit conventions.
3. After the official contract is verified, update the adapter and add fixtures from the official schema; then run full CI.
4. Only after the official contract is verified and the user provides a BOT API key through a secure GitHub Actions secret, perform one bounded read-only live request and verify the raw response and normalized records.
5. Build a traceable daily briefing only after a real source ingestion works.
