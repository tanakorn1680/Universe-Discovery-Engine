#!/usr/bin/env python3
"""Offline checks for verification fail-closed behavior."""
from github_issue_verify import verify_candidates


def main() -> None:
    result = verify_candidates([{"title": "candidate without API URL"}])[0]
    assert result["verification"]["checked"] is False
    assert result["verification"]["status"] == "missing_api_url"
    assert result["verification"].get("is_open") is None
    print("ok: missing verification remains explicitly unverified")


if __name__ == "__main__":
    main()
