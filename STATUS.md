# Status — 2026-12-04

## Confirmed repository state
- The scientific engine remains intact: Ising 2D, Potts q=3, noisy cellular automata (PCA), event-sourced state, content-addressed artifacts, resumability, hash verification, and deterministic self-tests.
- Existing scientific candidates remain inconclusive where confidence intervals are too broad; no new scientific discovery is claimed.
- `practical/` remains optional legacy functionality.
- Product direction remains Personal World Intelligence and Decision Support: World Observation → Evidence & Knowledge → Intelligence & Discovery → Forecasting → Decision Intelligence → Personal Assistant → Feedback & Learning.

## Durable evidence storage and scheduled operation
- Private Supabase Storage is configured through GitHub Actions Secrets: `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, and `SUPABASE_BACKUP_BUCKET`. No SQL tables are required; the bucket is private.
- Daily workflow run #7 (GitHub Actions run `47260161239`, commit `e19f112`) successfully created and uploaded the first backup to `evidence-store/latest.zip`: 292 files, 355,336 bytes.
- Daily workflow run #8 (GitHub Actions run `47260370085`, commit `e19f112`) successfully downloaded that remote archive and restored 292 files, ingested 3 additional USGS records, exported a 297-file archive, and uploaded the replacement latest archive (383,878 bytes). This verifies cross-run restore and persistence.
- GitHub Actions artifacts remain a secondary 14-day copy. Supabase object path `evidence-store/latest.zip` is overwritten on each successful daily run; historical backup versioning/retention is not yet implemented.
- Scheduled daily workflow runs at 22:00 Thailand time; manual dispatch is available. A successful manual run verifies the workflow, but does not guarantee future scheduled runs will always succeed.

## Evidence, ingestion, and briefing
- Immutable raw snapshots, provenance metadata, versioned normalized feed records, claims, entity mentions, signal candidates, change detection, source health checks, deterministic briefing, and integrity-checked backup/restore are implemented.
- USGS past-day earthquake Atom feed is the only source enabled in the production source registry. A live repeat run confirmed idempotent ingestion and a later run added three new observations.
- The current daily brief is still narrow and must not be represented as broad world intelligence or a source of financial opportunities.
- World Bank Thailand annual macro adapter is staged but disabled because live requests timed out from GitHub Actions.
- Legacy BOT RSS remains disabled after HTTP 404. The provisional BOT FX adapter remains fail-closed pending verification against the official OpenAPI contract; no BOT key or live request is configured.
- Opportunity/risk candidate triage is a human-review schema only; automatic opportunity discovery and recommendations are not enabled.

## TPSO monthly CPI integration
- Added `world_intelligence/tpso_cpi.py`, a bounded HTTPS-only read-only adapter with strict host/method checks, response size limit, dynamic latest-period discovery from MasterData, national type-code validation, documented field checks, immutable raw response snapshot, normalized observations, and content-versioned idempotent records.
- The official TPSO API was reached from GitHub Actions. Live MasterData returned national type code `TG`, latest available period October 2569, and base year 2566. The official monthly endpoint rejected an empty `type` field with HTTP 400; using the documented catalogue's national code `TG` resolved the request and returned 175 rows with documented fields.
- Live API contract smoke run #9 (GitHub Actions run `47261070167`, commit `8cffb5d`) succeeded for the real GET MasterData + POST monthly CPI request. It verified 175 rows for 2569-10, base year 2566. That run was a probe only; it did not persist the payload.
- TPSO source is registered but disabled in `config/sources.json`. Public API access and returned schema are verified; reuse/licensing terms have not yet been sufficiently confirmed. Live adapter smoke run #10 (GitHub Actions run `47261164655`, commit `2f599bf`) stored 175 observations in an ephemeral CI directory on the first run and added zero on the repeated run; the raw snapshot hash matched. No TPSO data was persisted to the production Supabase store. Do not enable production ingestion until reuse terms are confirmed.
- The official CPI reports page lists national and regional CPI series and update dates; API documentation defines the monthly request and response fields. This confirms provider contract details, not permission for unrestricted redistribution.

## Thai data-source expansion
- `docs/SOURCE_EXPANSION_PLAN.md` records source candidates and acceptance gates.
- NSO SDMX labour/employment data remains a candidate; it requires an access token and verified dataflow/dimension metadata.
- BOT real-sector pages and Thailand's open-data catalogue remain source directories; individual datasets require independent checks.

## Latest verification
- Commit `2f599bf1c1920628236b8fa24dfe3548d017a99d`: validation workflow #126 (run `47261148216`) passed; all 91 tests passed.
- TPSO live adapter smoke run #10 (run `47261164655`) passed; 175 rows ingested in ephemeral CI, repeated run added zero duplicates, same raw snapshot hash.
- Earlier Supabase restore/upload end-to-end test passed in daily workflow run #8 (run `47260370085`).

## Next engineering steps
1. Complete the live TPSO adapter repeat-run test in ephemeral CI storage; keep production source disabled.
2. Confirm TPSO data reuse terms with the agency or a clear licence before enabling scheduled persistence.
3. Verify NSO SDMX labour/employment dataflow identifiers, dimensions, and access-token requirements; add a second independent Thai economic dataset.
4. Add cross-source trend/anomaly analysis only after at least two independent, fresh, provenance-complete datasets exist.
5. Later add bounded historical backup retention and test recovery from a previous version.
