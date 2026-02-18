#!/usr/bin/env python3
"""Basic linter for Oz GitHub workflow YAML files.

Checks for:
- .yml/.yaml extension
- presence of top-level `on:` and `jobs:`
- use of `warpdotdev/oz-agent-action@v1`
- presence of `warp_api_key` and a prompt source

Usage:
  python scripts/example.py .github/workflows/oz-example.yml
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


def fail(msg: str) -> int:
    print(f"ERROR: {msg}")
    return 1


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/example.py <workflow.yml>")
        return 2

    p = Path(sys.argv[1]).resolve()
    if not p.exists() or not p.is_file():
        return fail(f"file not found: {p}")

    if p.suffix not in {".yml", ".yaml"}:
        return fail("workflow file must be .yml or .yaml")

    text = p.read_text(encoding="utf-8", errors="replace")

    problems = []

    if not re.search(r"(?m)^on:\s*$", text):
        problems.append("missing top-level 'on:'")
    if not re.search(r"(?m)^jobs:\s*$", text):
        problems.append("missing top-level 'jobs:'")
    if "warpdotdev/oz-agent-action@v1" not in text:
        problems.append("missing 'warpdotdev/oz-agent-action@v1' step")
    if "warp_api_key:" not in text:
        problems.append("missing 'warp_api_key' input")

    has_prompt = ("prompt:" in text) or ("saved_prompt:" in text)
    if not has_prompt:
        problems.append("missing prompt source ('prompt' or 'saved_prompt')")

    if problems:
        print("Workflow check failed:")
        for item in problems:
            print(f"- {item}")
        return 1

    print(f"OK: {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
