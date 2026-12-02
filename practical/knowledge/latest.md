# Practical Discovery — Latest Cycle

- Run: 2026-12-02T07:47:45.772572+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 27
- Passed content-quality filters: 24
- Verified open: 24
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 24
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 28
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| skip | github | open | 1/5 | 6.15 | [iOS: first coordinate click after a fresh simulator boot is sometimes dropped](https://github.com/callstack/agent-device/issues/4412) | — | Public activity context only: 9 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| watch | github | open | 2/5 | 5.78 | [Refuse Odds API requests that mix regions whose bookmaker keys overlap](https://github.com/Acusick1/odds/issues/942) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days |
| skip | github | open | 1/5 | 5.78 | [Installed update action cannot find the CLI in the product checkout](https://github.com/lutzseverino/repo-standards/issues/534) | — | Public activity context only: 9 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.78 | [[BUG] Pictures from Clipboard provides an Error](https://github.com/storytold/wordcraft/issues/1368) | — | Public activity context only: 9 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.78 | [SNS: a subscriber in another account cannot read, change or remove its own subscription unless the topic policy allows i](https://github.com/ministackorg/ministack/issues/2839) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| watch | github | open | 2/5 | 5.03 | [False positive: rce-canary blocks benign __import__ check + printed report-fp link opens nothing when paused](https://github.com/PrismorSec/prismor/issues/1058) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 2/5 | 5.03 | [Zotero transport bounds frames but not session lifetime, accumulated errors, or writes](https://github.com/storytold/wordcraft/issues/1332) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 1/5 | 4.65 | [`vault verify` counts a cache file named for a digest plus a space as an artifact, and warns that it `disappeared`](https://github.com/goedelsoup/yidam/issues/1928) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [🛰 Estado del equipo](https://github.com/BauDahn/junction/issues/1) | — | Public activity context only: 189 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [Please publish v0.3.x to npm — `dsh-auth@0.2.3` (current `latest`) cannot activate on DSH 0.2.x](https://github.com/hxy91819/dsh-auth/issues/64) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Reforecast the remaining Codex budget after ten accepted changes](https://github.com/EquineSync/EquineSync-V5/issues/1823) | — | Public activity context only: 7 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [docs/QUALITY.md: measure the 11 corpus designs XST now reads (#6720, #6738, #6798, #6835)](https://github.com/pmnmalo/Silinx/issues/6856) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [INTEGRATION-001 — pinned standalone Windows collection and target convergence](https://github.com/techrote/FM-1-VIBEWARE/issues/34) | — | Public activity context only: 220 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [P0 UAT 55: independent panes, buffers and explicit focus; startup tutorial regression](https://github.com/rdearman/WritersIDE/issues/79) | — | Public activity context only: 102 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 3/5 | 4.65 | [graph 0.16.x: guarded bootstrap SQL uses $$, so initdb fails on CloudNativePG (syntax error at or near "$")](https://github.com/konnektr-io/charts/issues/14) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |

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
