# Practical Discovery — Latest Cycle

- Run: 2026-12-02T06:36:48.790729+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 8
- Verified open: 8
- Verification unavailable: 0
- Evaluated: 8

> Scores are heuristic triage, not proof of demand. Unverified issues cannot be pursued automatically.

## Highest-scoring candidates

| Recommendation | Verified | Evidence | Score | Candidate | Reasons |
|---|---:|---:|---:|---|---|
| watch | open | 0/5 | 6.60 | [kle7rx v. trip5 discussion - (partition tables, audio isolation, audio curve, VS1053 fixes, more)](https://github.com/trip5/ehRadio/issues/94) | Engagement 479 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security; High comment count without a small-tool shape; impact capped |
| watch | open | 2/5 | 5.68 | [Ingest stores the fake LLM's echo as chunk descriptions when `llm.provider` is `fake`, and no op clears them](https://github.com/ClickHouse/loom/issues/1557) | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | open | 1/5 | 5.15 | [Windows: UDP links fail with WinError 10054 (ConnectionResetError)](https://github.com/kestrel-research/flypi/issues/21) | Some engagement (7 comments); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | open | 4/5 | 5.10 | [Gate quality: four merge-gate gaps with no tracker (final-offer question, Depends-on hold, CodeRabbit kind checks, a flo](https://github.com/WingedGuardian/GENesis-AGI/issues/4796) | Some engagement (14 comments); Maintainers asked for help; Updated within 0 days |
| watch | open | 0/5 | 5.10 | [Proposal: Contribute and maintain a Go implementation of the Dragonfly client](https://github.com/dragonflyoss/dragonfly/issues/5164) | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days |
| skip | open | 0/5 | 4.97 | [A code namespace that was never calibrated abstains on most correct hits, because it inherits the memory calibration](https://github.com/ClickHouse/loom/issues/1558) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | open | 2/5 | 4.75 | [Allow setting lookback in UTC](https://github.com/jaegertracing/jaeger-ui/issues/550) | Some engagement (5 comments); Maintainers asked for help; Updated within 0 days |
| skip | open | 1/5 | 4.53 | [[Umbrella][Docs][Transform-V2] Rewrite the transform plugin documents to the connector documentation standard](https://github.com/apache/seatunnel/issues/12809) | Engagement 47 comments (log-scaled, not linear); Maintainers asked for help; Scope looks like a large system change; Updated within 0 days |

## Decision policy

- `pursue` means eligible for human review, not automatic approval to build.
- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.
- Evidence count is textual clue coverage only, not a probability or market-demand score.
- Human review must validate affected users, frequency, cost, and existing alternatives.
- Do not infer market demand from comments alone.

## Assumptions and limitations

- Public GitHub issue activity is only a weak proxy for user pain.
- Current discovery covers GitHub issues only; it is not representative of all users or markets.
- Scoring is deterministic keyword/engagement heuristics, not an ML model.
- Issue text and metadata are untrusted external input.
