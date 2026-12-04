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
- USGS past-day earthquake Atom feed and TPSO national monthly CPI are enabled production sources. USGS live repeat runs confirmed idempotent ingestion; TPSO's first production run added 175 observations for October 2569.
- The current daily brief is still narrow and must not be represented as broad world intelligence or a source of financial opportunities.
- World Bank Thailand annual macro adapter is staged but disabled because live requests timed out from GitHub Actions.
- Legacy BOT RSS remains disabled after HTTP 404. The provisional BOT FX adapter remains fail-closed pending verification against the official OpenAPI contract; no BOT key or live request is configured.
- Opportunity/risk candidate triage is a human-review schema only; automatic opportunity discovery and recommendations are not enabled.

## TPSO monthly CPI integration
- Added `world_intelligence/tpso_cpi.py`, a bounded HTTPS-only read-only adapter with strict host/method checks, response size limit, dynamic latest-period discovery from MasterData, national type-code validation, documented field checks, immutable raw response snapshot, normalized observations, and content-versioned idempotent records.
- The official TPSO API was reached from GitHub Actions. Live MasterData returned national type code `TG`, latest available period October 2569, and base year 2566. The official monthly endpoint rejected an empty `type` field with HTTP 400; using the documented catalogue's national code `TG` resolved the request and returned 175 rows with documented fields.
- Live API contract smoke run #9 (GitHub Actions run `47261070167`, commit `8cffb5d`) succeeded for the real GET MasterData + POST monthly CPI request. It verified 175 rows for 2569-10, base year 2566. That run was a probe only; it did not persist the payload.
- The Thai Government Data Catalog lists the TPSO Thailand headline CPI dataset as Open Data Common (G0), public, and without access restrictions. G0 guidance permits reuse, copying, distribution, and adaptation; retain attribution to TPSO and the source URL. See `https://data.go.th/en/dataset/tpso_data_61` and `https://gdhelppage.gdcatalog.go.th/p00_03_new7.html`.
- TPSO national CPI is enabled in `config/sources.json`, polled daily, and has a 45-day content freshness threshold because the underlying dataset updates monthly. Daily workflow run #9 (run `47261475379`) restored 297 files, ingested 175 October 2569 observations (base year 2566), passed source-health checks, generated the brief, and uploaded a 480-file archive to Supabase (635,584 bytes).
- Live adapter smoke run #11 (run `47261734184`) also verified the brief's national all-items CPI summary: October 2569 index 103.9, month-on-month change 0.94%, year-on-year change 3.9%, all linked to the raw snapshot SHA-256. Repeat ingestion stored zero duplicates.
- The official CPI reports page lists national and regional CPI series and update dates; API documentation defines the monthly request and response fields. The dataset's Open Data Common (G0) licence and public/no-restriction access status are declared in the Thai Government Data Catalog.

## Thai data-source expansion
- `docs/SOURCE_EXPANSION_PLAN.md` records source candidates and strict acceptance gates.
- NSO's SDMX route is paused: the legacy observation API requires a registered token, and the public metadata work has not established a verified observation endpoint. Do not spend further engineering time on this route unless a directly downloadable public resource is found and passes the same gates.
- Thailand's Government Data Catalog is a discovery index, not an automatic ingestion source. Its Data API requires user registration/API key; prefer individual public HTTPS resource downloads that can be tested without credentials. Do not build a catalogue-wide crawler.
- BOT remains a source directory only; no BOT source is enabled until the exact official endpoint, access method, terms, and live schema are verified.

## Revenue Engine — zero-budget track
- Added `world_intelligence/revenue.py`: append-only, content-addressed revenue events with integer satang accounting, idempotent recording, campaign-level summaries, and net confirmed revenue after refunds and costs.
- Added unit tests for event validation, duplicate replay, campaign isolation, conversion metrics, and confirmed net revenue.
- Added `docs/REVENUE_ENGINE.md` describing an affiliate-first workflow, free-tier constraints, approval gates, privacy, disclosure, and staged expansion.
- This is measurement infrastructure only. No affiliate program is connected, no content is auto-published, no audience/traffic is established, and no income is claimed.

## Latest verification
- Commit `9a986643b5a8c3a9a7ab6d6d623dea461426d5e7`: validation workflow #142 (run `47264123403`) passed; all 94 tests passed.
- Latest confirmed production daily workflow #9 (run `47261475379`) restored 297 files, ingested 175 TPSO CPI rows and 4 new USGS observations, passed health checks, and uploaded a 480-file archive (635,584 bytes) to Supabase.
- TPSO live adapter smoke run #11 (run `47261734184`) passed; 175 rows ingested, zero duplicates on repeat, and national CPI summary rendered with evidence lineage.

## Next engineering steps
1. Find one additional Thai economic or livelihood dataset published as a directly downloadable public HTTPS resource, with explicit reuse terms and a useful update cadence. Reject sources that require undocumented endpoints, private credentials, or repeated manual exports.
2. Run a bounded live fetch and repeat-run test before implementing a dedicated adapter; do not add generic catalog crawling.
3. After a second independent, fresh, provenance-complete dataset is operational, add narrowly scoped cross-source trend/anomaly analysis and review false positives.
4. Later add bounded historical backup retention and test recovery from a previous version.
