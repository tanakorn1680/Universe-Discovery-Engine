# NSO Labour Data Integration — Readiness Note

Date: 2026-12-04
Status: discovery complete; ingestion blocked pending access and licence verification.

## Candidate official datasets

The Thailand National Statistical Office (NSO) publishes an SDMX metadata registry. Its current dataflow catalogue includes:

- `TNSO:DF_02NUM1_LFS:1.2` — Number of unemployment dataflow.
- `TNSO:DF_02AWE:1.1` — Average Wages dataflow.
- `TNSO:DF_02EMP_POPR:1.0` — Employment-to-population ratio dataflow.
- `TNSO:DF_02KILM:1.0` — Key Indicators Labour Market dataflow.\n- `TNSO:DF_02EMP2_LFS:1.1` — Number of employed persons by work status.\n- `TNSO:DF_02EMP1_LFS:1.1` — Employees' work hours per week.\n- `TNSO:DF_02PIE:1.0` — Proportion of informal employment to total employment.\n- `TNSO:DF_02MIN_WAGE:1.1` — Minimum wage rate.

The first pilot should prefer the labour-force-survey unemployment count (`DF_02NUM1_LFS`) as the initial labour-market indicator, then assess employment by work status (`DF_02EMP2_LFS`) and weekly work hours (`DF_02EMP1_LFS`) as complementary measures. Informal employment share (`DF_02PIE`) and minimum wage (`DF_02MIN_WAGE`) are additional candidates. Average wages (`DF_02AWE`) should be included only if the definitions, reference period, population coverage, units, and observation freshness can be verified from the data structure and metadata. The registry catalogue confirms that these dataflow identifiers exist, but catalogue presence alone does not prove that observations are current, accessible, licensed for reuse, or suitable for production. The registry catalogue confirms the current listed version of `DF_02NUM1_LFS` as 1.2 and also lists the complementary dataflows above. The Provision Agreements catalogue separately contains entries named `DF_02NUM1_LFS_TNSO_TNSO` and `DF_02NUM1_LFS_TNSO_TNSO_1` for the unemployment-count dataset, and entries `DF_02RATE1_LFS_TNSO_TNSO`, `DF_02RATE1_LFS_TNSO_TNSO_1`, and `DF_02RATE1_LFS_TNSO_TNSO_2` described as NSO agreements for unemployment-rate data. These are provision-agreement identifiers, not proof that a matching public Dataflow version or observation endpoint is currently exposed. The registry's Load Data page lists `DSD_02RATE1_LFS` versions 1.0, 1.2, and 1.3. Do not infer a usable observation dataflow or endpoint from an agreement or DSD identifier alone. Avoid mixing survey-based unemployment with administrative job-placement counts as if they measured the same thing.

Registry: https://sdmx.nso.go.th/FusionMetadataRegistry/data/overview.html
Structure registry: https://sdmx.nso.go.th/FusionMetadataRegistry/webservice/schema.html

## Access contract — not yet production-ready

NSO's published SDMX-JSON guide documents a legacy endpoint pattern:

`https://dws.nso.go.th/api/sdmx-json/data/<dataset-id>/<filter>/<agency>?startTime=<year>&endTime=<year>&atk=<token>`

The guide explicitly states that an access token is required and must be obtained by registering for API use. It also explains that the filter encodes geographic and classification dimensions. This is sufficient to establish that guessing a dataset path or filter would be unsafe.

Guide: https://gis.nso.go.th/?page_id=984

NSO also identifies `https://oshub.nso.go.th/` as an SDMX API automation service. The metadata registry itself exposes a documented SDMX REST web-service entry URL at `https://sdmx.nso.go.th/FusionMetadataRegistry/sdmx/v2/`; its web interface offers structure type, agency, data structure, SDMX version, and response-type selection. The registry UI also exposes a dataflow detail view with dimensions, measures, dataset/series/observation attributes, and a View Dataflow action. The registry's Provision Agreements catalogue lists NSO agreements for both unemployment-count and unemployment-rate datasets: `DF_02NUM1_LFS_TNSO_TNSO` (and suffixed variants) and `DF_02RATE1_LFS_TNSO_TNSO` (and suffixed variants). Their descriptions identify NSO as the provider/agreement party, but these agreement entries do not establish the public observation URL or prove a direct mapping to the current Dataflow versions. The registry's Load Data page lists `DSD_02NUM1_LFS:1.2` and `DSD_02RATE1_LFS` versions 1.0, 1.2, and 1.3. This establishes that the DSD identifiers/versions are present in the registry's load interface, not that their full dimension/codelist definitions or observations have been retrieved. The Dataflow detail interface exposes a Data Providers selector and a Period selector. The Registered Data Sources page exposes fields for registered URL, dataflow, data provider, and registration type, but the public page content does not expose the actual registered observation URL or full DSD components. Therefore, no observation endpoint has yet been established. This establishes a supported metadata-discovery route, but does not establish the OSHUB observation-data endpoint or its authentication. Do not assume the legacy `dws.nso.go.th` token rules apply to OSHUB, or that OSHUB is anonymously accessible. The next technical investigation should resolve the listed NSO Provision Agreements against the relevant Dataflow versions, retrieve the DSDs and referenced codelists, and identify the registered observation-service contract before any request is attempted.\n\nA separate NSO Statistical Data Hub (StatHub) service directory was also discovered at `ns1-stathub.nso.go.th` and `ns2-stathub.nso.go.th`. The published service directory lists SDMX 2.1 SOAP services, SDMX Registry services, and REST API v1/v2 resources with Swagger documentation. However, the published service URLs use plain HTTP, not HTTPS. This is a discovery lead only: do not send credentials, rely on it for production ingestion, or weaken the HTTPS-only transport policy. First verify whether an official HTTPS hostname or supported secure gateway exists, and establish which dataflows are actually published there. This StatHub service must not be assumed to be the same interface as OSHUB.

## Licence and freshness findings

The Government Data Catalog entry for NSO's Average Monthly Wages dataset declares a Creative Commons Attribution licence and no access restriction. However, the resource metadata says the published statistical series currently covers only 2561–2562 (2018–2019), with resource update date 2021-06-30. The catalogue page itself was maintained later, but that does not mean the underlying observations are current. This dataset is legally more straightforward but too stale to serve as a current labour-market signal without a newer source.

Catalogue: https://data.go.th/en/dataset/0706_02_0019

The unemployment SDMX dataflow's dataset-specific reuse licence was not verified. Do not enable ingestion or redistribute normalized observations until the selected series' reuse terms and attribution requirements are confirmed from official NSO/Government Data Catalog metadata.

## Implementation gates

1. Obtain/verify an authorized access method (API token if using the legacy DWS endpoint, or a documented OSHUB access contract).
2. Use the registry's interactive Dataflow Details view to select `TNSO / DF_02NUM1_LFS / 1.2`, identify its provider and period, and export/read the linked DSD. Then assess `DF_02EMP2_LFS`, `DF_02EMP1_LFS`, `DF_02PIE`, `DF_02MIN_WAGE`, and `DF_02AWE`. Record exact dimension order, codelists, frequency, units, reference period, and observation status flags for each candidate before requesting observations.
3. Find a current wage resource: the catalogued NSO wage dataset is CC BY with no access restriction, but its actual published observations end in 2019, so do not treat it as current.
4. Verify the unemployment series' official reuse licence and attribution requirements.
5. Make one bounded live request for a small, known period; save the raw response and verify its structure before writing a normalizer.
6. Add strict host allowlisting, HTTPS-only transport, response-size/time limits, schema validation, immutable raw evidence, content-versioned observations, and idempotency tests.
7. Keep the source disabled until live smoke tests pass twice and the daily brief can render a correctly labelled indicator with provenance and freshness caveats.

## Interpretation constraints

Unemployment rate, number of unemployed people, employment-to-population ratio, and average wages are distinct measures. They must retain their official definitions and units. Monthly CPI and quarterly/annual labour observations may have different frequencies and revision schedules; do not interpolate or claim causal relationships without a defensible method. A combined brief may describe co-movement, not causation.

## Sources consulted

- NSO, SDMX-JSON API usage guide: https://gis.nso.go.th/?page_id=984
- TNSO Metadata Registry, dataflow catalogue: https://sdmx.nso.go.th/FusionMetadataRegistry/data/overview.html
- TNSO Metadata Registry, SDMX web-service/schema interface and REST entry URL: https://sdmx.nso.go.th/FusionMetadataRegistry/webservice/schema.html
- TNSO Metadata Registry, dataflow detail interface: https://sdmx.nso.go.th/FusionMetadataRegistry/data/overview.html
- NSO strategy document describing OSHUB SDMX automation services: https://www.nso.go.th/nsoweb/storage/ssmp_details_file/2026/20260713162856_41505.pdf\n- NSO Statistical Data Hub service directory (published SDMX and REST endpoints; HTTP-only discovery, not approved for production use): http://ns2-stathub.nso.go.th/ and http://ns1-stathub.nso.go.th/
- Government Data Catalog, NSO average monthly wages dataset and resource metadata: https://data.go.th/en/dataset/0706_02_0019
