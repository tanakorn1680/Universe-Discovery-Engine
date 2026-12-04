# Thai source expansion — evidence-first plan

## Why this is the next milestone

The remote evidence store has a successful end-to-end continuity test. The current scheduled brief has two enabled live sources: USGS earthquakes and TPSO national CPI. This is enough to validate the ingestion and briefing pipeline, but not enough to make broad claims about Thailand's economy, jobs, income, business conditions, or practical opportunities. The next source must add genuinely independent decision value, not just another feed.

Do not enable a source merely because an API endpoint exists. Each source must pass contract, access, reuse-terms, live-response, provenance, normalization, and repeat-run checks.

## Candidate sources and current evidence

| Priority | Publisher / dataset | What it can contribute | Access and verification | Current decision |
|---|---|---|---|---|
| 1 | Trade Policy and Strategy Office (TPSO), Consumer Price Index (CPI) | Monthly inflation and price-level trends; provincial CPI can later support regional cost-of-living context | Official API contract was live-verified from GitHub Actions: MasterData advertised national type `TG`, latest period 2569-10, base year 2566; monthly POST returned 175 rows. Adapter stored 175 rows and zero duplicates on repeat in ephemeral CI. The Thai Government Data Catalog lists this Thailand headline CPI dataset as Open Data Common (G0), public, and without access restrictions. | Enabled in production source registry with TPSO attribution; daily polling and 45-day content freshness threshold. Daily workflow ingestion and Supabase backup succeeded. |
| 2 | Thailand Government Data Catalog (DGA) — curated individual resources | Discover official datasets for labour, household costs, agriculture, transport, tourism and regional activity | Catalogue is useful for discovery and exposes machine-readable resource metadata. The official Data API requires registration and an API key; do not assume it is anonymous. Individual resource downloads may have separate public HTTPS URLs and must be tested directly. | Discovery only. Select one resource manually by value, freshness, licence and unauthenticated live availability; no crawler. |
| 3 | National Statistical Office (NSO), SDMX-JSON | Labour-force, unemployment, employment, wages and household statistics | Legacy observation API documentation explicitly requires a registered access token. Registry dataflow/DSD identifiers and provision agreements did not establish a verified observation endpoint or full dimension/codelist contract. | Paused. Reconsider only if a direct public file or documented no-auth HTTPS endpoint is found; no further endpoint guessing. |

## Candidates rejected before implementation

- EPPO retail refined-fuel prices (`dataset_11_58`): the catalogue page is maintained in October 2026 and labels the resource monthly, but its statistical coverage ends in 2022 and the underlying data-update field is 2024-07-12. This is metadata freshness, not observation freshness; reject it as a current cost-of-living signal unless a newer underlying file is found.
- EPPO electricity generation by fuel (`dataset_11_27`): public CSV, Open Data Common, and catalogue-maintained October 2026, but the catalogue reports statistical coverage only through 2567 and the underlying data-update field 2024-06-12. It may be useful for historical structure analysis, but not as a current operating signal. Do not ingest it into the daily brief without a newer data file.

These examples demonstrate why catalogue `Maintain date` must never be treated as the latest observation date. Always inspect the underlying data period and resource-level update metadata before accepting a source.
| 4 | Bank of Thailand (BOT), SDDS / real-sector indicators | Financial and real-sector context | Official pages are useful as a source directory. Legacy FX RSS returned HTTP 404; provisional FX adapter remains fail-closed pending official API contract and access verification. | Discovery only; do not implement until the exact contract and access path are verified. |

## Acceptance gates for each source

1. **Publisher and contract:** official publisher page and API documentation identify the endpoint, method, parameters, response schema, and update cadence.
2. **Access:** prefer no-auth public HTTPS downloads. If a source requires registration/API keys, do not make it a dependency by default; record the requirement and compare the benefit against the setup, quota, secret-management, and maintenance burden. Secrets must remain in GitHub Actions Secrets.
3. **Reuse terms:** record explicit licence/terms or mark the source blocked pending clarification. Attribution alone is not a licence.
4. **Live smoke test:** make one bounded read-only request from GitHub Actions; record status, response size, retrieval time, and schema validation without logging credentials.
5. **Evidence lineage:** save immutable raw response, SHA-256, source metadata, normalized observations, period, unit, geography, and transformation version.
6. **Quality:** validate dates/periods, units, missing values, revisions, duplicates, and plausible ranges; never silently convert unknown units.
7. **Repeat run:** identical data must be idempotent; provider corrections must create a new version.
8. **Briefing:** clearly label publication period and retrieval time. Monthly/quarterly statistics are not real-time prices or forecasts.

## Initial product coverage

The first useful Thai economy brief should combine at least:
- consumer-price inflation (monthly, national; provincial only after geography mapping is verified),
- employment/unemployment (monthly or quarterly, with survey period and definitions),
- GDP or production activity (quarterly/monthly, with revision status).

Do not generate income opportunities or recommendations from a single CPI series. Cross-source context and evidence-backed reasoning are required.

## Sources reviewed

- NSO API documentation (legacy SDMX-JSON access requires registration/token): https://gis.nso.go.th/?page_id=984
- Thailand Government Data Catalog: https://data.go.th/en/dataset
- DGA Data API registration and token information: https://opend.data.go.th/register_api/
- DGA Data API developer manual: https://data.go.th/uploads/page_images/2025-07-08-051605.3384232025-03-07-DATAGOTH3USERMANUAL.pdf
- BOT real-sector indicator directory: https://www.bot.or.th/en/statistics/real-sector.html
- BOT SDDS indicators: https://www.bot.or.th/en/statistics/sdds.html
- TPSO CPI page: https://www.tpso.go.th/economic-data/consumer-price-index
- TPSO CPI monthly API documentation: https://index.tpso.go.th/document/cpig/post-month
- TPSO headline CPI dataset and declared Open Data Common licence: https://data.go.th/en/dataset/tpso_data_61
- Government Data Catalog Open Data Common (G0) definition: https://gdhelppage.gdcatalog.go.th/p00_03_new7.html
- Thailand Open Government Data: https://data.go.th/en/dataset

Research references and live API checks were performed on 2026-12-04. The TPSO dataset's catalogue metadata declares Open Data Common (G0) and public access without restrictions; the adapter preserves TPSO attribution and the original source URL. Live ingestion is enabled in production and remains subject to monitoring of source quality, revisions, and freshness.
