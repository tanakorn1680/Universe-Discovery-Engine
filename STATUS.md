# Status — 2026-12-04

## Confirmed repository state
- The scientific engine remains intact: Ising 2D, Potts q=3, noisy cellular automata (PCA), event-sourced state, content-addressed artifacts, resumability, hash verification, and deterministic self-tests.
- Existing scientific candidates remain inconclusive where confidence intervals are too broad; no new scientific discovery is claimed.
- `practical/` remains optional legacy functionality.
- Product direction remains Personal World Intelligence and Decision Support: World Observation → Evidence & Knowledge → Intelligence & Discovery → Forecasting → Decision Intelligence → Personal Assistant → Feedback & Learning.

## Durable evidence storage and scheduled operation
- Private Supabase Storage is configured through GitHub Actions Secrets: `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, and `SUPABASE_BACKUP_BUCKET`. No SQL tables are required; the bucket is private.
- Daily workflow run #7 (GitHub Actions run `47260161239`, commit `e19f112`) successfully created and uploaded the first backup to `evidence-store/latest.zip`: 292 files, 355,336 bytes.
- Daily workflow run #8 (GitHub Actions run `47260370085`, commit `e19f112`) successfully downloaded that remote archive and restored 292 files, ingested 3 additional USGS records, exported a 297-file archive, and uploaded the replacement latest archive (383,878 bytes). This verifies cross-run restore and persistence, not just mocked transport.
- GitHub Actions artifacts remain a secondary 14-day copy. Supabase object path `evidence-store/latest.zip` is overwritten on each successful daily run; historical backup versioning/retention is not yet implemented.
- Scheduled daily workflow runs at 22:00 Thailand time; manual dispatch is available. A successful manual run verifies the workflow, but does not guarantee future scheduled runs will always succeed.

## Evidence, ingestion, and briefing
- Immutable raw snapshots, provenance metadata, versioned normalized feed records, claims, entity mentions, signal candidates, change detection, source health checks, deterministic briefing, and integrity-checked backup/restore are implemented.
- USGS past-day earthquake Atom feed is the only currently enabled live source. A live repeat run confirmed idempotent ingestion and a later run added three new observations.
- The current brief is still narrow and must not be represented as broad world intelligence or a source of financial opportunities.
- World Bank Thailand annual macro adapter is staged but disabled because live requests timed out from GitHub Actions.
- Legacy BOT RSS remains disabled after HTTP 404. The provisional BOT FX adapter remains fail-closed pending verification against the official OpenAPI contract; no BOT key or live request is configured.
- Opportunity/risk candidate triage is a human-review schema only; automatic opportunity discovery and recommendations are not enabled.

## Thai data-source expansion
- Official source candidates and acceptance gates are documented in `docs/SOURCE_EXPANSION_PLAN.md`.
- TPSO monthly CPI is the leading next candidate: official API documentation describes its POST contract, but live response schema, access requirements, current base year, and reuse terms must be checked before enabling.
- NSO provides SDMX-JSON REST access but requires an access token and careful dataset/dimension selection.
- BOT real-sector pages and Thailand's open-data catalogue are useful source directories; their presence does not prove every underlying dataset is accessible or reusable.
- No additional Thai economic source has been enabled yet.

## Latest verification
- Commit `e19f1122548e8bfc738edcd53b44fdef37355f07`: validation workflow #112 (run `47260157034`) passed.
- Daily workflow #8 (run `47260370085`) completed successfully, including remote restore, ingestion, health check, archive creation, Supabase upload, and GitHub artifact publication.

## Next engineering steps
1. Implement and live-verify the TPSO CPI adapter, but keep it disabled until official response contract and reuse terms are confirmed.
2. Add a second independent Thai labour/employment source (NSO SDMX once token and dataflow schema are verified).
3. Add cross-source analysis only after at least two independent, fresh, provenance-complete datasets exist.
4. Later add bounded historical backup retention and test recovery from a previous version.
5. Build forecast calibration and decision-support only after data coverage and quality are adequate.
