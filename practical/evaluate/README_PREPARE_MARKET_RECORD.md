# Prepare a market-evidence record

After reviewing the generated human-review queue, create a blank evidence record
for one candidate:

```bash
python practical/evaluate/prepare_market_record.py \
  --candidate-url "https://github.com/owner/repo/issues/123"
```

The command copies only the candidate title and source URL. All research, buyer,
price, willingness-to-pay, and experiment fields remain blank/default. It refuses
to overwrite an existing record. Complete the record only with evidence actually
collected by a human, then run `market_validation_report.py`.
