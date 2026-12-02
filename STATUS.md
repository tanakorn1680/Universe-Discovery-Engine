# Status — 2026-12-02 10:11+07

## Current State

- Connector "A" is working again.
- `engine.py` on `main` is still broken (only a few bytes).
- Full working engine exists on branch **`restore-engine-v12`** (~50 KB, syntax OK).

## Highest Priority (do this first)

Restore the scientific core with one command:

```bash
git fetch origin
git checkout restore-engine-v12 -- engine.py
git add engine.py
git commit -m "Restore full working engine.py from restore-engine-v12"
git push
```

After this, `python engine.py selftest --quick` should pass again.

## What is already good on main

- VISION.md + ROADMAP.md
- Practical Layer skeleton (`practical/`)
  - Discover (GitHub issues scanner)
  - Evaluate (scoring)
  - First experiment logs
- STATUS / CHANGELOG tracking

## Priority after restore

1. Confirm `engine.py` works (`selftest --quick`)
2. Re-apply percolation mission + null_short cleanly on the restored base
3. Continue Practical Layer → pick one small high-feasibility candidate and prototype

## Principle

Core stability first. Features second.
