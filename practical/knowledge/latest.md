# Practical Discovery — Latest Cycle

- Run: 2026-12-02T08:54:26.594083+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 21
- Verified open: 21
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 21
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 25
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 4/5 | 5.78 | [macOS client: DNS dead after wake from long sleep; Restart SIGTERMs mDNSResponder, which never exits (reboot required)](https://github.com/microsoft/GlobalSecureAccess/issues/63) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days |
| watch | github | open | 2/5 | 5.25 | [Microsoft.Extensions.FileProviders.Physical.Tests.PhysicalFilesWatcherTests.WildcardToken_DoesNotThrow_WhenRootIsMissing](https://github.com/dotnet/runtime/issues/137743) | — | Low public activity (context only; not evidence of demand); Title describes a missing capability; Updated within 0 days |
| skip | github | open | 1/5 | 5.03 | [`nouter-sor environment status` sin `--json` imprime JSON en lugar de texto](https://github.com/Nouter-ai/feedback/issues/73) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| watch | github | open | 2/5 | 5.03 | [[Known Build Error] PersistentStorageTelemetryE2ETests.ItPersistsTraceTelemetryToTheStorageDirectory fails: trace teleme](https://github.com/dotnet/sdk/issues/57169) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 1/5 | 5.03 | [`nouter-sor whoami` pone la fecha de las 24 h como vencimiento de la sesión de 7 días](https://github.com/Nouter-ai/feedback/issues/72) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [Test failure: System.Diagnostics.Tests.ProcessTests.Kill_EntireProcessTree_True_EntireTreeTerminated](https://github.com/dotnet/runtime/issues/137794) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [RESOL Dashboard: one capability-driven application with Settings and Engineering](https://github.com/npinguin/hass-Deltasol-KM2/issues/19) | — | Public activity context only: 37 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 1/5 | 4.65 | [feat(serve): list first-turn `create_sub_session` launches in the composer chip](https://github.com/QwenLM/qwen-code/issues/18943) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [fix: show dates, page numbers and document statistics from fields as [DATE], [PAGE], … in prose, so a save without edits](https://github.com/omertekin2002/Pilcrow/issues/96) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 0/5 | 4.65 | [Loom lane status](https://github.com/quadseven/loom/issues/74) | — | Public activity context only: 62 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [Splash w/ GGUF model doesn't load mmproj: loads as text-only](https://github.com/jundot/omlx/issues/5827) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 2/5 | 4.65 | [[ci-scan] Test failure: System.Transactions.Tests.OleTxTests (OleTxFixture constructor fails with 0x8004D00E)](https://github.com/dotnet/runtime/issues/137714) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [XPIDER Local Business Data Crawler Pro — Independent Development & UAT Workspace](https://github.com/goodkie/v-show/issues/24) | — | Public activity context only: 7 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 2/5 | 4.65 | [Project roadmap: start here and follow the next feature](https://github.com/ForhanShahriarFahim/cse-academic-operations-hub/issues/16) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [Reviewer Triage Board](https://github.com/valkey-io/valkey-search/issues/1346) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |

## Similar-problem groups — human review required

No duplicate/near-duplicate groups detected in this cycle.
## Decision policy

- `pursue` means eligible for human review, not automatic approval to build.
- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.
- Evidence count is textual clue coverage only, not a probability or market-demand score.
- Similarity does not establish that two records describe the same root cause; inspect every member.
- Multiple records in one cluster must not be counted as independent confirmations without manual verification.
- A pursue label only opens human review; willingness to pay and business viability remain unverified.
- Human review must validate affected users, frequency, cost, and existing alternatives.
- Do not infer market demand from comments alone.

## Assumptions and limitations

- Public GitHub issue activity is only a weak proxy for user pain.
- Discovery covers GitHub Issues and Ask HN only; neither is representative of all users or markets.
- Ask HN entries are public discussions, not independently verified problems or open tickets.
- Opportunity score uses gap, feasibility, and impact; comment activity is reported separately and excluded from ranking and total.
- Similarity uses deterministic token overlap and may miss paraphrases or group unrelated items; human review is mandatory.
- Scoring is deterministic heuristics, not an ML model.
- Issue text and metadata are untrusted external input.
