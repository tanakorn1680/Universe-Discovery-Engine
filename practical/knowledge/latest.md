# Practical Discovery — Latest Cycle

- Run: 2026-12-02T06:35:02.576126+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 8
- Verified open: 8
- Verification unavailable: 0
- Evaluated: 8

> Scores are heuristic triage, not proof of demand. Unverified issues cannot be pursued automatically.

## Highest-scoring candidates

| Recommendation | Verified | Score | Candidate | Reasons |
|---|---:|---:|---|---|
| watch | open | 6.17 | [[$250] Travel card -"Let's make sure it's you" page is displayed after tapping back arrow](https://github.com/Expensify/App/issues/106793) | Engagement 100 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | open | 5.68 | [Ingest stores the fake LLM's echo as chunk descriptions when `llm.provider` is `fake`, and no op clears them](https://github.com/ClickHouse/loom/issues/1557) | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | open | 5.38 | [Add MCP stdio process proxy CLI command (tokentape mcp-wrap)](https://github.com/musbabaff/tokentape/issues/2) | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days |
| watch | open | 5.15 | [Windows: UDP links fail with WinError 10054 (ConnectionResetError)](https://github.com/kestrel-research/flypi/issues/21) | Some engagement (7 comments); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | open | 5.10 | [Gate quality: four merge-gate gaps with no tracker (final-offer question, Depends-on hold, CodeRabbit kind checks, a flo](https://github.com/WingedGuardian/GENesis-AGI/issues/4796) | Some engagement (14 comments); Maintainers asked for help; Updated within 0 days |
| watch | open | 5.10 | [Proposal: Contribute and maintain a Go implementation of the Dragonfly client](https://github.com/dragonflyoss/dragonfly/issues/5164) | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days |
| skip | open | 4.97 | [A code namespace that was never calibrated abstains on most correct hits, because it inherits the memory calibration](https://github.com/ClickHouse/loom/issues/1558) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | open | 4.75 | [Allow setting lookback in UTC](https://github.com/jaegertracing/jaeger-ui/issues/550) | Some engagement (5 comments); Maintainers asked for help; Updated within 0 days |

## Decision policy

- `pursue` means eligible for human review, not automatic approval to build.
- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.
- Do not infer market demand from comments alone.

## Assumptions and limitations

- Public GitHub issue activity is only a weak proxy for user pain.
- Current discovery covers GitHub issues only; it is not representative of all users or markets.
- Scoring is deterministic keyword/engagement heuristics, not an ML model.
- Issue text and metadata are untrusted external input.
