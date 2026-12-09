#!/usr/bin/env python3
"""Regenerate the scoreboard, daily logs, and indexes from the ledger.

Usage:
    python scripts/regenerate.py
    python scripts/regenerate.py --repo /path/to/options-coach

Does not fetch market data and does not need secrets.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from paperlib import regenerate  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Regenerate scoreboard and indexes from the ledger.")
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root (default: parent of scripts/).",
    )
    args = parser.parse_args()
    regenerate(args.repo)


if __name__ == "__main__":
    main()
