#!/usr/bin/env python3
"""Rebuild engine.py from split parts.

This exists because large single-file writes through the current connector
have been unreliable. Once rebuilt, the scientific engine is fully functional.
"""
import os
import sys
import ast

PARTS = [
    "engine.py.part1",
    "engine.py.part2",
    "engine.py.part3",
    "engine.py.part4",
]

def main():
    missing = [p for p in PARTS if not os.path.exists(p)]
    if missing:
        print("Missing parts:", missing)
        sys.exit(1)

    with open("engine.py", "w", encoding="utf-8") as out:
        for p in PARTS:
            with open(p, encoding="utf-8") as f:
                out.write(f.read())

    # Verify
    with open("engine.py", encoding="utf-8") as f:
        src = f.read()
    try:
        ast.parse(src)
        print(f"Rebuilt engine.py successfully ({len(src)} bytes). Syntax OK.")
    except SyntaxError as e:
        print("Syntax error after rebuild:", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
