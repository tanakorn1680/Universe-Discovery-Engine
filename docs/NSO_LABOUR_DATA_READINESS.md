# NSO Labour Data Integration — Readiness Note

Date: 2026-12-04
Status: discovery complete; ingestion blocked pending access and licence verification.

## Candidate official datasets

The Thailand National Statistical Office (NSO) publishes an SDMX metadata registry. Its current dataflow catalogue includes:

- `TNSO:DF_02NUM1_LFS:1.2` — Number of unemployment dataflow.
- `TNSO:DF_02RATE1_LFS:1.3` — Unemployment rate data structure is listed in the registry; verify the corresponding dataflow and current version before use.
- `TNSO:DF_02AWE:1.1` — Average Wages dataflow.
- `TNSO:DF_02EMP_POPR:1.0` — Employment-to-population ratio dataflow.
- `TNSO:DF_02KILM:1.0` — Key Indicators Labour Market dataflow.

The first pilot should prefer the unemployment count/rate plus average wages only if the definitions, reference period, population coverage, and units can be verified from the data structure and metadata. Avoid mixing survey-based unemployment with administrative job-placement counts as if they measured the same thing.

Registry: https://sdmx.nso.go.th/FusionMetadataRegistry/data/overview.html
Structure registry: https://sdmx.nso.go.th/FusionMetadataRegistry/webservice/schema.html

## Access contract — not yet production-ready

NSO's published SDMX-JSON guide documents a legacy endpoint pattern:

`https://dws.nso.go.th/api/sdmx-json/data/<dataset-id>/<filter>/<agency>?startTime=<year>&endTime=<year>&atk=<token>`

The guide explicitly states that an access token is required and must be obtained by registering for API use. It also explains that the filter encodes geographic and classification dimensions. This is sufficient to establish that guessing a dataset path or filter would be unsafe.

Guide: https://gis.nso.go.th/?page_id=984

NSO also identifies `https://oshub.nso.go.th/` as an SDMX API automation service and maintains a separate SDMX registry. Its exact public REST base path, authentication requirements, dataflow query syntax, response media type, and current availability have not yet been verified for this project. Do not assume the legacy `dws.nso.go.th` token rules apply to OSHUB, or that OSHUB is anonymously accessible.

## Licence and usage gate

No dataset-specific licence/terms statement was verified in this research pass. Do not enable ingestion or redistribute normalized observations until the selected dataset's reuse terms and attribution requirements are confirmed from official NSO/Government Data Catalog metadata.

## Implementation gates

1. Obtain/verify an authorized access method (API token if using the legacy DWS endpoint, or a documented OSHUB access contract).
2. Retrieve the dataflow and DSD metadata for the selected unemployment and wage series; record exact dimension order, codelists, frequency, units, reference period, and observation status flags.
3. Verify the official reuse licence and attribution requirements.
4. Make one bounded live request for a small, known period; save the raw response and verify its structure before writing a normalizer.
5. Add strict host allowlisting, HTTPS-only transport, response-size/time limits, schema validation, immutable raw evidence, content-versioned observations, and idempotency tests.
6. Keep the source disabled until live smoke tests pass twice and the daily brief can render a correctly labelled indicator with provenance and freshness caveats.

## Interpretation constraints

Unemployment rate, number of unemployed people, employment-to-population ratio, and average wages are distinct measures. They must retain their official definitions and units. Monthly CPI and quarterly/annual labour observations may have different frequencies and revision schedules; do not interpolate or claim causal relationships without a defensible method. A combined brief may describe co-movement, not causation.

## Sources consulted

- NSO, SDMX-JSON API usage guide: https://gis.nso.go.th/?page_id=984
- TNSO Metadata Registry, dataflow catalogue: https://sdmx.nso.go.th/FusionMetadataRegistry/data/overview.html
- TNSO Metadata Registry, SDMX web-service/schema interface: https://sdmx.nso.go.th/FusionMetadataRegistry/webservice/schema.html
- NSO strategy document describing OSHUB SDMX automation services: https://www.nso.go.th/nsoweb/storage/ssmp_details_file/2026/20260713162856_41505.pdf
