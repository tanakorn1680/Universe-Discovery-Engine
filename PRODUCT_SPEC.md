# Product Specification — Personal World Intelligence Bot

## Product promise
A user should spend a few minutes reviewing a concise report and understand what materially changed, why it matters, what remains uncertain, and what practical action (if any) is worth considering.

The bot must maximize useful awareness and decision quality while minimizing noise, not maximize notifications.

## User-facing modes

### 1. Daily Intelligence Brief
A scheduled summary containing:
1. Most important verified changes.
2. Why each item matters and who/what may be affected.
3. Relevant opportunities: income, work, learning, tools, cost savings.
4. Risks and early warning signals.
5. Forecasts or scenarios with explicit uncertainty.
6. Recommended actions, including wait, verify, or no action.
7. Sources and timestamps.

Each item answers: What happened? How do we know? Why does it matter? What could happen next? What can the user do?

### 2. Urgent Alert
Send only when:
- Potential impact is material.
- Evidence quality passes a configured threshold.
- The event is new or materially changed.
- There is a time-sensitive action or meaningful reason to know now.

Deduplicate related reports. If evidence is weak, label it as an unconfirmed signal and avoid alarmist wording. Do not alert merely because another article repeats a known event.

### 3. Weekly Strategic Review
- What changed over the week.
- Trends that strengthened or weakened.
- Forecasts due for resolution and their scores.
- Opportunities worth testing.
- Risks to prepare for.
- Previous recommendations that helped, failed, or became irrelevant.
- Suggested priority changes.

### 4. On-demand Intelligence Query
Answer using stored evidence and current permitted sources. Show sources, data age, conflicting evidence, assumptions, and uncertainty. Ask one clarifying question only when needed.

## Report quality contract
- Separate facts, attributed claims, analysis, forecasts, and recommendations.
- Cite primary sources where available and corroborate consequential claims.
- Display publication time and retrieval time where available.
- State when information is stale, incomplete, disputed, or unverified.
- No fabricated probabilities, precision, causal claims, or certainty.
- Explain why an item was selected and why others were omitted when useful.
- Keep the default report concise; provide detail on request.

## Monitoring policy
- Poll sources according to update cadence, terms, quotas, and operational cost.
- Hourly checks are a possible scheduler setting, not a guarantee that every source updates hourly.
- Use change detection and event deduplication.
- Generate a daily report at a user-configured local time.
- Trigger urgent alerts only through explicit severity/evidence/actionability rules.
- Weekly review consolidates long-term patterns and outcomes.

## Initial scope
Do not begin by monitoring every topic on Earth. Start with one end-to-end vertical slice and a small source set. Recommended first pilot:
- Official economic/statistical releases and selected reliable public sources.
- Practical technology and work/skill developments.
- High-impact local/national notices where official sources exist.

The first pilot must ingest, preserve provenance, deduplicate, assess evidence, produce a useful brief, deliver it, and collect feedback. Add domains only after this works.

## Personalization
Personalization is opt-in. Initial settings should be limited to preferred language/time zone, report time/quiet hours, broad interests/goals, optional location granularity, and alert sensitivity.

Do not request sensitive financial, medical, identity, or relationship data for the first release. User-specific recommendations should state which preferences or constraints they rely on.

## Success metrics
- Percentage of material report items with complete provenance.
- Duplicate and false-alert rate.
- User-rated usefulness and actionability.
- Important events missed in reviewed samples.
- Forecast calibration when forecasts resolve.
- Time saved or decisions improved, based on explicit feedback.
- Cost per useful report and source failure rate.

Number of fetched articles, AI calls, or messages is not product success.
