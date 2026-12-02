# Practical Discovery — Latest Cycle

- Run: 2026-12-02T07:34:31.785319+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 28
- Passed content-quality filters: 20
- Verified open: 20
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 20
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 24
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 3/5 | 5.78 | [Night bot status](https://github.com/Jlore-Studios/JackiOh/issues/148) | — | Public activity context only: 22 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days |
| watch | github | open | 2/5 | 5.78 | [sec-cli: scan-prompt --format text and events --summary print scanned-prompt control bytes raw to the operator's termina](https://github.com/agentic-os-org/ANOLISA/issues/7825) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days |
| watch | github | open | 1/5 | 5.25 | [`gfx1102` support missing from ghcr.io published build](https://github.com/stew675/llama-cpp-rdna-boosts/issues/404) | — | Public activity context only: 9 comments (excluded from opportunity score); Title describes a missing capability; Updated within 0 days |
| watch | github | open | 1/5 | 5.03 | [kotlin: field-level alef(skip) is ignored and the field is emitted with a fallback type](https://github.com/xberg-io/alef/issues/986) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 0/5 | 5.03 | [macos: 开启自然滚动后，滚动方向不对](https://github.com/nsgo-dev/nsgo/issues/2934) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 4/5 | 4.65 | [Codex: an early provider reset is invisible while accounts are held, and the manual release is per workspace](https://github.com/2AMLogic/loom/issues/16472) | — | Public activity context only: 15 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [NT-Native Lab — resultados Fedora](https://github.com/AlexDevJSC/144mb/issues/239) | — | Public activity context only: 17 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [BUG: Read-aloud sentence highlight includes the opening quotation mark of the next sentence in CJK books](https://github.com/readest/readest/issues/8217) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 3/5 | 4.65 | [MACVENTURE: Macintosh Interface, Graphics and Input Fidelity](https://github.com/fermix42/scummvm-comfort-edition/issues/316) | — | Public activity context only: 8 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [feature: DM a node that doesn't hold your key yet (single-key DM introduction)](https://github.com/OffbandMesh/meshcore-firmware/issues/2327) | — | Public activity context only: 7 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Add bounded synthetic GitHub read boundary](https://github.com/sharkdevs/orchestrator/issues/6) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [board: lane dependable plan 90](https://github.com/banodoco/astrid-dev/issues/2449) | — | Public activity context only: 253 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [M03 release gate: approved Windows confinement backend and native negative matrix](https://github.com/skytuhua-org/Gen-V1/issues/774) | — | Public activity context only: 180 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [Feature Request: enable composition or virtual scrolling with DBCustomSelect](https://github.com/db-ux-design-system/core-web/issues/8904) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [ci(acceptance): a self-vehicle PR can merge with ticked criteria citing a failed, non-ancestor run — body gate has no li](https://github.com/asimov-agent/llgenie/issues/3476) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |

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
