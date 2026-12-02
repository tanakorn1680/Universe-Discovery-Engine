# Practical Discovery — Latest Cycle

- Run: 2026-12-02T08:00:20.358149+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 30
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
| skip | github | open | 2/5 | 5.78 | [IDE: the page polls /api/live every 15 s after the server answers LIVE_NOT_CONFIGURED](https://github.com/qOeOp/trade/issues/4119) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| watch | github | open | 2/5 | 5.78 | [XDRIVE: when the client disappears mid-download, the server uploads the rest of the response and keeps the session for m](https://github.com/XTLS/Xray-core/issues/7208) | — | Public activity context only: 290 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days |
| skip | github | open | 1/5 | 5.03 | [ci: a stalled test-binary download ran a chaos cell into its 90-minute job timeout (main 9efe168)](https://github.com/kirmorozov/lazyview/issues/448) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 5.03 | [bug: Media Previous and Media Next keys double skip tracks](https://github.com/crest-browser/Crest/issues/1463) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.03 | [bug: Crest receives hardware media keys but does not play/pause the video](https://github.com/crest-browser/Crest/issues/1509) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [Audit B247: NumPy indexing pass: advanced + basic mixed indexing, boolean masks with broadcasting, ellipsis/newaxis, ass](https://github.com/sagemathinc/sagebrush/issues/3017) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 2/5 | 4.65 | [merge-pr.sh --release-hold merges a long-held PR on checks that predate main's movement: two consumer mains went red on ](https://github.com/2AMLogic/loom/issues/16144) | — | Public activity context only: 16 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [Ideas for overhauling the settings (per #144)](https://github.com/magnetite-browser/magnetite/issues/211) | — | Public activity context only: 21 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [test: add fuzz targets for the argv builder, allowlist matcher and DLP rules (Scorecard Fuzzing 0/10)](https://github.com/glaborie/citadel/issues/414) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 1/5 | 4.65 | [Restore encounter links and review decisions when an allocation or ED visit import is reprocessed](https://github.com/nplhse/collaborative-ivena-statistics/issues/2108) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [[UI/UX + Refactor] Failed loads spin forever or show no error – extract one data-loading hook](https://github.com/keithfykai/blockshare/issues/9) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [Audit B246: NumPy ufunc pass: out=, where=, casting=, dtype=, reduce with initial/where, accumulate, reduceat, outer, at](https://github.com/sagemathinc/sagebrush/issues/3016) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 2/5 | 4.65 | [[ExpressRoute] Model remote VNet and non-VWAN route-learning controls on standalone and VWAN gateways](https://github.com/erjosito/vwan-visual-topology/issues/527) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Bug] Deleting an account leaves pending requests open – they can still be approved](https://github.com/keithfykai/blockshare/issues/6) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 3/5 | 4.65 | [Frontend themes: allow a custom font for the table info pane (and wheel labels)](https://github.com/vpinball/vpinball/issues/4608) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |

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
