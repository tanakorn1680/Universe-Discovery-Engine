#!/usr/bin/env python3
"""Restore engine.py from the base64-encoded zip.

Usage (from repo root):
    python tools/restore_engine_from_b64.py

This writes a clean, full, working engine.py (the version from restore-engine-v12).
"""
import base64
import zipfile
import io
import os
import sys

B64_PATH = "engine_restore.zip.b64"

def main():
    if not os.path.exists(B64_PATH):
        print(f"Missing {B64_PATH}")
        sys.exit(1)

    with open(B64_PATH, "r") as f:
        b64 = f.read()

    raw = base64.b64decode(b64)
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        data = zf.read("engine.py")

    with open("engine.py", "wb") as f:
        f.write(data)

    print(f"Restored engine.py ({len(data)} bytes)")

    # quick syntax check
    import ast
    ast.parse(data.decode("utf-8"))
    print("Syntax check: OK")
    print("Done. You can now run: python engine.py selftest --quick")

if __name__ == "__main__":
    main()
