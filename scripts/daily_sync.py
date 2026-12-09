#!/usr/bin/env python3
"""Copy a seed-shaped export into this repo and refresh generated files.

The source directory looks like the options-coach seed:

    lessons/                 lesson markdown and answer keys
    paper-ledger.csv         required
    account.csv              optional, copied when present
    SCOREBOARD.md            ignored for numbers; the scoreboard is rebuilt
    quiz-results.csv         optional columns date,lesson,score,notes
    macro-calendar.md        optional, copied to playbook/

Usage:
    python scripts/daily_sync.py --source /path/to/export
    python scripts/daily_sync.py --source /path/to/export --repo /path/to/repo

Idempotent: running it twice on an unchanged source leaves the git tree unchanged.
It does not fetch quotes.
"""

from __future__ import annotations

import argparse
import csv
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from paperlib import LESSON_TITLES, regenerate, render_quiz_log  # noqa: E402


def _copy_if_present(src: Path, dest: Path) -> None:
    if not src.exists():
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)


def _sync_lessons(source: Path, repo: Path) -> None:
    lessons = source / "lessons"
    if not lessons.is_dir():
        return
    by_number = {number: filename for number, filename, _title in LESSON_TITLES}
    for path in sorted(lessons.glob("*.md")):
        name = path.name
        if name == "lesson-01.md":
            dest = repo / "curriculum" / by_number[1]
        elif name == "lesson-01-answers.md":
            dest = repo / "curriculum" / "01-calls-and-puts-answers.md"
        elif name.startswith("lesson-") and name[7:9].isdigit():
            number = int(name[7:9])
            dest_name = by_number.get(number, name)
            dest = repo / "curriculum" / dest_name
        else:
            dest = repo / "curriculum" / "synced" / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, dest)


def _sync_quiz(source: Path, repo: Path) -> None:
    candidates = [
        source / "quiz-results.csv",
        source / "lessons" / "quiz-results.csv",
    ]
    src = next((path for path in candidates if path.exists()), None)
    if src is None:
        return
    dest = repo / "curriculum" / "quiz-results.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    with dest.open(newline="") as handle:
        results = list(csv.DictReader(handle))
    (repo / "curriculum" / "QUIZ-LOG.md").write_text(render_quiz_log(results))


def sync(source: Path, repo: Path) -> None:
    source = source.resolve()
    repo = repo.resolve()
    ledger = source / "paper-ledger.csv"
    if not ledger.is_file():
        raise SystemExit(f"missing {ledger} (source must contain paper-ledger.csv)")
    trades = repo / "paper-trades"
    trades.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ledger, trades / "ledger.csv")
    _copy_if_present(source / "account.csv", trades / "account.csv")
    # Copied for the mapping, then rebuilt from the ledger so numbers cannot drift.
    _copy_if_present(source / "SCOREBOARD.md", trades / "SCOREBOARD.md")
    _copy_if_present(source / "macro-calendar.md", repo / "playbook" / "macro-calendar.md")
    _sync_lessons(source, repo)
    _sync_quiz(source, repo)
    regenerate(repo)


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync a seed-shaped paper-trading export into the repo.")
    parser.add_argument("--source", type=Path, required=True, help="Directory laid out like the seed.")
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root (default: parent of scripts/).",
    )
    args = parser.parse_args()
    sync(args.source, args.repo)


if __name__ == "__main__":
    main()
