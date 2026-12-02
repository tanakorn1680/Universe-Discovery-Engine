# Practical Discovery — Latest Cycle

- Run: 2026-12-02T08:08:09.322198+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 29
- Passed content-quality filters: 22
- Verified open: 22
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 22
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 26
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 2/5 | 6.15 | [Content tools write blocks in the wrong culture on a single-language page](https://github.com/umbraco/Umbraco.AI/issues/825) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 1/5 | 5.78 | [Copilot CLI: confirm the agentStop hook sends the agent back on a broken test](https://github.com/DiffCI/core/issues/135) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| watch | github | open | 2/5 | 5.78 | [get_transcript reports a rate-limited or failed redacted-audio lookup as an expired link, with no next step](https://github.com/AssemblyAI/assemblyai-mcp/issues/104) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days |
| skip | github | open | 1/5 | 5.78 | [[CHORE] QA 기간 무인증 API 호출을 위한 QA 모드 설정 추가](https://github.com/Team-AnI/MOAMOA-Server/issues/114) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| watch | github | open | 2/5 | 5.03 | [Flaky: website test-order guard takes any // within three lines as the reason for shuffle: false](https://github.com/kirodotdev/KiroCrew/issues/45517) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 1/5 | 5.03 | [Non-ASCII names are lost in column options, HIGHLIGHT() field lists, infix_fields and percolate tags](https://github.com/manticoresoftware/manticoresearch/issues/5171) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [【erp3d】保存面统一：保存会话/保存抽屉（spec）](https://github.com/wzbzy/guoji-issues/issues/839) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [Support mounted macOS SwiftUI Slider binding interaction for audio seeking](https://github.com/jwfriese/Fleet/issues/132) | — | Public activity context only: 6 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [[Bug] start: tên nhánh từ title dài vượt giới hạn path Windows](https://github.com/omi-home/omi-hub/issues/226) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [Workspace Ownership.Store GenServer times out under load (dispatch fails to error) and the orchestrator runs :re.run ove](https://github.com/aiur-team/aiur/issues/8513) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 3/5 | 4.65 | [A prompt-only role reads issues, wake, sample and runs it declares](https://github.com/JN0V/workline/issues/1645) | — | Public activity context only: 13 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 2/5 | 4.65 | [Cannot update from 0.2.1 to 0.2.2](https://github.com/m1guelpf/Exo/issues/10) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Agent] Test refactoring journal](https://github.com/kapitalismho/PuriPuly-heart/issues/300) | — | Public activity context only: 14 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Latent regression and conditional plausible values (background covariates)](https://github.com/takuizum/flexpyirt/issues/179) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [Lane 4 - worker sign-in/out feed (III)](https://github.com/SoulSchoolAcademy/NayaPOWER/issues/3539) | — | Public activity context only: 168 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |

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
