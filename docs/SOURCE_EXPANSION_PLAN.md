# Thai source expansion — evidence-first plan

## Why this is the next milestone

The remote evidence store now has a successful end-to-end continuity test. The next bottleneck is coverage: the current scheduled brief has one enabled live source (USGS earthquakes), while the World Bank and legacy BOT RSS sources are disabled. An earthquake-only brief cannot support useful conclusions about income, employment, prices, business conditions, or practical opportunities.

Do not enable a source merely because an API endpoint exists. Each source must pass contract, access, reuse-terms, live-response, provenance, normalization, and repeat-run checks.

## Candidate sources and current evidence

| Priority | Publisher / dataset | What it can contribute | Access and verification | Current decision |
|---|---|---|---|---|
| 1 | Trade Policy and Strategy Office (TPSO), Consumer Price Index (CPI) | Monthly inflation and price-level trends; provincial CPI can later support regional cost-of-living context | Official TPSO API documentation describes HTTPS API host `index-api.tpso.go.th`, POST `/OpenApi/Cpig/Month`, request fields `yearBase`, `year`, `month`, `type`, `commodities`, and response fields including index and change rates. Live GitHub Actions verification confirmed MasterData shape, current base year 2566, national type code `TG`, and 175 October 2569 rows. Live adapter ingestion stored 175 rows in ephemeral CI and stored zero duplicates on repeat. | Adapter and live contract verified; production source remains disabled pending explicit reuse-terms confirmation. |
| 2 | National Statistical Office (NSO), SDMX-JSON | Labour-force, unemployment, employment, wages and household statistics | Official NSO documentation describes REST SDMX-JSON at `dws.nso.go.th`; it requires an access token. Dataset identifiers and dimension codes must be discovered from NSO metadata, not guessed. | High value, but requires token and dataset selection. |
| 3 | Bank of Thailand (BOT), SDDS / real-sector indicators | GDP, employment, unemployment, wages and macro context | Official BOT pages aggregate economic and financial indicators and link to the underlying publishers. The provisional FX adapter remains fail-closed until its downloadable OpenAPI contract is verified. | Use as a source map; do not bypass the FX contract guard. |
| 4 | Open Government Data Thailand / Government Data Catalog | Discovery of official datasets across agencies, including economy, labour and regional statistics | Official portal advertises dataset APIs and machine-readable formats. The catalogue has many datasets; each resource still needs independent publisher, freshness, schema and licence checks. | Build curated discovery, not blind bulk ingestion. |

## Acceptance gates for each source

1. **Publisher and contract:** official publisher page and API documentation identify the endpoint, method, parameters, response schema, and update cadence.
2. **Access:** determine whether a key, registration, quota, or approval is required. Secrets must remain in GitHub Actions Secrets.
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

- NSO API documentation: https://gis.nso.go.th/?page_id=984
- BOT real-sector indicator directory: https://www.bot.or.th/en/statistics/real-sector.html
- BOT SDDS indicators: https://www.bot.or.th/en/statistics/sdds.html
- TPSO CPI page: https://www.tpso.go.th/economic-data/consumer-price-index
- TPSO CPI monthly API documentation: https://index.tpso.go.th/document/cpig/post-month
- Thailand Open Government Data: https://data.go.th/en/dataset

Research references and live API checks were performed on 2026-12-04. TPSO API reachability, response shape, and idempotent adapter behavior are verified; this is not proof that unrestricted downstream redistribution is permitted. Production ingestion remains disabled pending terms confirmation.
