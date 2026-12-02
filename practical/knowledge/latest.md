# Practical Discovery — Latest Cycle

- Run: 2026-12-02T08:52:22.111076+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 28
- Passed content-quality filters: 23
- Verified open: 23
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 23
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 27
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 2/5 | 5.78 | [Night bot status](https://github.com/Jlore-Studios/JackiOh/issues/148) | — | Public activity context only: 22 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days |
| skip | github | open | 1/5 | 5.78 | [[P3] Text size picker: test and clipping nits](https://github.com/beatzball/caribou/issues/342) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.25 | [Correctness nits: missing docs directory passes, last line unread, comma-separated repositories dropped (docs checks, se](https://github.com/KevinDeBenedetti/github-workflows/issues/223) | — | Low public activity (context only; not evidence of demand); Title describes a missing capability; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| watch | github | open | 2/5 | 5.03 | [No CI workflow runs kubeconform on pull requests](https://github.com/shikanime-labs/manifests/issues/3579) | — | Public activity context only: 5 comments (excluded from opportunity score); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 0/5 | 5.03 | [[Gantt] ScrollButtons misaligned with task rows after animated expand/collapse of a parent task](https://github.com/bryntum/bryntum/issues/14310) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.03 | [[Bug]: Can´t play any song from my library](https://github.com/nenadjokic/navibeat-linux/issues/45) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [[ci-scan] Test failure: System.Text.RegularExpressions.Tests.RegexCompileToAssemblyTests.CompileToAssembly_SimpleTest](https://github.com/dotnet/runtime/issues/135574) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Python: Error in source rendering of instance methods](https://github.com/elan-language/LanguageAndIDE/issues/3658) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [CI failure: AttributeReadingPerformanceTests: Scaling ratio exceeded](https://github.com/dotnet/runtime/issues/135489) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Polish journey B: a guest joins the recording room (covers, lobby, room)](https://github.com/calebn/sharecut-studio/issues/3834) | — | Public activity context only: 32 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 3/5 | 4.65 | [[ci-scan] Test failure: NetworkStreamTest.ZeroByteRead_BlocksUntilDataAvailableOrNops](https://github.com/dotnet/runtime/issues/135487) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Test tracing/eventpipe/reverseouter/reverseouter/reverseouter.cmd failed due to timed out](https://github.com/dotnet/runtime/issues/135406) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [promote_hub_release crashes on HTTPException during slot switch and leaks .next temp file on copy failure](https://github.com/nwverse/persona/issues/20747) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [galaxy-sync alerts](https://github.com/alai-sh/galaxy-sync/issues/1) | — | Public activity context only: 27 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [Dashboard panels and charts](https://github.com/sandeepkumar-prime/infosec-dashboard-angular-svelte/issues/28) | — | Public activity context only: 11 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |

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
