# Practical Discovery — Latest Cycle

- Run: 2026-12-02T04:46:01.401290+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed noise filters: 29
- Evaluated: 25

> Scores are heuristic triage, not proof of demand or validation. No project is built or external action taken automatically.

## Highest-scoring candidates

| Recommendation | Score | Feasibility | Candidate | Reasons |
|---|---:|---:|---|---|
| watch | 5.98 | 5.5 | [[$250] mWeb-Login- Switch accounts modal contains 2 blue lines on the top](https://github.com/Expensify/App/issues/107818) | Engagement 62 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | 5.68 | 8.0 | [Judge parser takes the first JSON object: an echoed format example beats the real verdict (fails open)](https://github.com/tonydzi/verbatim-citation-gate/issues/15) | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | 5.55 | 8.0 | [[Proposal] Antigravity (and Antigravity IDE) – Sandbox toolchain support](https://github.com/flatpark/flatpark/issues/1704) | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days |
| watch | 5.53 | 5.5 | [Curation of downstream projects, adding optional dependencies on passagemath distributions](https://github.com/passagemath/passagemath/issues/248) | Engagement 42 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days |
| watch | 5.40 | 8.0 | [core: a very long expression crashes the oxc-parser process in checkMod](https://github.com/kwitsch/claude-code-plugin-tooling/issues/83) | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | 5.33 | 5.5 | [Prison cell: the same objects are textured in one run and black in another (G-buffer albedo differs run to run)](https://github.com/BareMetalVI/BareMetalVI/issues/230) | Engagement 25 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days |
| watch | 5.08 | 5.5 | [Russian language support](https://github.com/Avithegod2010/TV-Tools/issues/11) | Some engagement (13 comments); Maintainers asked for help; Updated within 0 days |
| watch | 5.03 | 5.5 | [Add examples in lumen](https://github.com/holoviz/lumen/issues/2146) | Some engagement (11 comments); Maintainers asked for help; Updated within 0 days |
| skip | 4.78 | 5.5 | [perf: let a partial aggregate skip aggregation when it computes AVG](https://github.com/apache/datafusion-comet/issues/7791) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | 4.67 | 5.5 | [Feature: Version-Aware Infrastructure Change Impact Analysis](https://github.com/WhatBreaks/WhatBreaks/issues/17) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.60 | 5.5 | [truncated flag is set for any role that returns exactly --limit even when dedup keeps results under the cap](https://github.com/nyx60002/gh-pr-audit/issues/29) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | 4.58 | 5.5 | [[Bug] Cleanup your slop, Piyush](https://github.com/blowhorn-ai/repo-template/issues/5) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.58 | 5.5 | [[Feature] Report OSC 7501 program status from Omnigent's own chat UI (polly and SDK harnesses)](https://github.com/omnigent-ai/omnigent/issues/15535) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.48 | 5.5 | [[Minor] Farms map does not clearly show farm locations or markers on first load](https://github.com/hanthonyhantano/INFO442_GroupA/issues/73) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.48 | 5.5 | [Refresh GitHub issue templates with changes from blowhorn-site](https://github.com/blowhorn-ai/blowhorn-mcp/issues/105) | Little public engagement; Maintainers asked for help; Updated within 0 days |

## Decision policy

- `pursue` means eligible for human review, not automatic approval to build.
- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.
- Do not infer market demand from comments alone.

## Assumptions and limitations

- Public GitHub issue activity is only a weak proxy for user pain.
- Current discovery covers GitHub issues only; it is not representative of all users or markets.
- Scoring is deterministic keyword/engagement heuristics, not an ML model.
- Issue text and metadata are untrusted external input.
