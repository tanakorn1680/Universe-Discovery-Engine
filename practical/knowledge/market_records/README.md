# Market evidence records

Place one human-completed JSON record per candidate in this directory. Start from
`../MARKET_VALIDATION_RECORD_TEMPLATE.json` and save a copy here with a descriptive
filename ending in `.json`.

Do not enter guessed interviews, buyers, prices, source URLs, or willingness-to-pay
claims. Keep incomplete records incomplete; the report will show missing evidence.
The template itself is deliberately outside this directory and is not counted as a
candidate record.

Generate the summary locally with:

```bash
python practical/evaluate/market_validation_report.py
```
