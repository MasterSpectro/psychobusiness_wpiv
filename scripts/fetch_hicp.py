#!/usr/bin/env python3
"""Fetch and archive the filtered official Eurostat HICP monthly series."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from wpiv.hicp import archive_response, fetch_jsonstat


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default=str(ROOT / "data" / "raw" / "hicp_eurostat"))
    parser.add_argument("--timeout", type=int, default=90)
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    raw = fetch_jsonstat(timeout=args.timeout)
    metadata = archive_response(raw, args.output_dir)
    print(json.dumps(metadata, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
