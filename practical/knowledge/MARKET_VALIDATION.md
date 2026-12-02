# Market validation gate

This is a human-entered evidence record, not an automated market-research claim.

## Required evidence

- Reproducible problem with steps or observed workflow
- At least two independent user reports (not two comments in one thread), with at least two distinct HTTPS references in `independent_report_sources`; distinct URLs are traceability only, not proof of distinct people, so a human must verify independence
- Measured frequency and measurable cost/impact
- Existing alternatives reviewed
- Identified buyer role and proposed price
- Concrete willingness-to-pay evidence
- HTTPS source URLs for the supporting evidence
- A prototype experiment with a measurable pass/fail threshold

## Status meanings

- `insufficient_evidence`: problem evidence is incomplete.
- `problem_evidence_supported_market_unproven`: problem evidence is recorded, but buyer/payment evidence is incomplete.
- `market_validation_ready_for_human_review`: all required fields are present; this only permits human review.

A complete record does not prove sales, profitability, or product-market fit. Do not fabricate interviews, buyers, prices, source URLs, or commitments. Public issue counts, stars, reactions, and comments do not count as willingness-to-pay evidence.

Run the offline checks:

```bash
python practical/evaluate/selftest_market_validation.py
```
