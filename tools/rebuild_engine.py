#!/usr/bin/env python3
"""Reassemble engine.py from parts (temporary workaround)."""
import os
parts = ["engine.py.part1", "engine.py.part2", "engine.py.part3"]
missing = [p for p in parts if not os.path.exists(p)]
if missing:
    raise SystemExit(f"Missing parts: {missing}")
with open("engine.py", "w", encoding="utf-8") as out:
    for p in parts:
        with open(p, encoding="utf-8") as f:
            out.write(f.read())
print("Rebuilt engine.py successfully")
import ast
with open("engine.py") as f:
    ast.parse(f.read())
print("Syntax check passed")
