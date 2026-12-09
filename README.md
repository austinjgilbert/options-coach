# Options Coach

A public, start-from-zero curriculum and a daily **paper-trading** game for
listed options. **Paper only. Not financial advice.** No real orders, no
brokerage connection, and no market-data fetch anywhere in this repo.

Every price in the ledger was copied from a named source with a Central Time
timestamp. The system does not invent quotes. Illustrative numbers in the tax
lesson and in the theta research notes are labeled hypothetical.

The starting paper account is $100,000, opened 2026-12-09. Two trades were
opened at 9:57 AM CT that day from Nasdaq.com quotes: T001, an SPY iron
condor, and T002, a TLT bear put spread. Both are still a learning record.
See `paper-trades/2026/2026-12-09.md`.

## Folder map

| Path | What it is |
|---|---|
| `curriculum/` | Lessons in order. Lesson 1 and the tax lesson are written. The rest are stubs. The paper-only line for this lesson set is in `curriculum/INDEX.md`. |
| `math/` | Payoff, breakeven, probability-of-profit, and theta formulas (`FORMULAS.md`), the `optionsmath` package, unit tests, and `account.yaml`. |
| `tuning/` | Calibration, the blank weekly review, and `backtests/` for later walk-forward writeups. |
| `paper-trades/` | `ledger.csv`, `account.csv`, the generated scoreboard and index, daily logs under `YYYY/`, and `charts/`. |
| `playbook/` | The daily game, the rules, and `macro-calendar.md`. |
| `scripts/daily_sync.py` | Copies a seed-shaped export into the folders above and rebuilds generated files. |
| `scripts/regenerate.py` | Rebuilds the scoreboard, daily logs, and indexes from the ledger only. |
| `.github/workflows/daily.yml` | Weekday job after the US close. Runs the tests, regenerates, and commits. |

## Repeat it from any starting point

You do not need to start on Dec 9, 2026. The ledger is just the first page.

1. Read `playbook/README.md` (setup, the daily loop, the pre-market idea, the construction checklist, the after-close mark, scoring, the weekly review, and the rules).
2. Start at `curriculum/01-calls-and-puts.md`. Pass a stage at 80% twice, then log one paper trade that uses that stage, before the next stage. The stage list is in `curriculum/INDEX.md`.
3. When you have an export shaped like the original seed (`paper-ledger.csv`, optional `account.csv`, `lessons/`, `SCOREBOARD.md`, `quiz-results.csv`, `macro-calendar.md`), run the sync below. Generated files are a pure function of the ledger and the account file, so the same export can be applied again without drifting.

Account rules live in `math/account.yaml` and in the playbook: defined risk only, max 2% of the account at risk on a trade, max 3 open event trades, conviction 1–5 sizing inside that cap.

## Prices

Do not type a price that you cannot point at. The ledger columns `entry_source` and `close_source` have to carry the source and the CT time. `math/optionsmath` only computes. It does not download anything. If a quote cannot be pulled, the trade is not logged.

## Daily sync

```bash
python scripts/daily_sync.py --source /path/to/export
python scripts/daily_sync.py --source /path/to/export --repo /path/to/options-coach
```

`--repo` defaults to this repository (the parent of `scripts/`).

The source directory is the seed layout:

- `paper-ledger.csv` (required) is copied to `paper-trades/ledger.csv`.
- `account.csv`, when present, is copied to `paper-trades/account.csv`.
- `SCOREBOARD.md`, when present, is copied to `paper-trades/SCOREBOARD.md` and then immediately rebuilt from the ledger so the committed numbers match the trades.
- `lessons/lesson-01.md` and `lessons/lesson-01-answers.md` map onto `curriculum/01-calls-and-puts.md` and `curriculum/01-calls-and-puts-answers.md`. A later `lesson-NN.md` maps onto the numbered curriculum file when that lesson exists.
- `quiz-results.csv` (columns `date,lesson,score,notes`), in the source root or in `lessons/`, is copied to `curriculum/quiz-results.csv` and rendered into `curriculum/QUIZ-LOG.md`.
- `macro-calendar.md`, when present, is copied to `playbook/macro-calendar.md`.

The script then writes `paper-trades/YYYY/YYYY-MM-DD.md` for each open date in the ledger, plus `paper-trades/SCOREBOARD.md`, `paper-trades/INDEX.md`, and `curriculum/INDEX.md`. Running it again on an unchanged source does not change file contents.

Rebuild without a source export:

```bash
python scripts/regenerate.py
python scripts/regenerate.py --repo /path/to/options-coach
```

Tests:

```bash
python -m unittest discover -s math/tests -v
```

The tests check T001 and T002 max loss, max gain, and breakevens against the ledger. They use the standard library only.

## GitHub Action

`.github/workflows/daily.yml` runs on a schedule of 22:30 UTC Monday through Friday (`30 22 * * 1-5`) and on `workflow_dispatch`. 22:30 UTC is 4:30 PM CT while the US is on standard time and 5:30 PM CT while on daylight time, which is after the 3:00 PM CT cash close either way.

The job checks out the repo, runs the math unit tests, runs `scripts/regenerate.py`, and commits any diff with the default `GITHUB_TOKEN`. The workflow sets `permissions: contents: write`. It does not call a market-data API and it does not read secrets. If the ledger did not change, the job commits nothing.

Scheduled workflows run only after the workflow file is on the default branch, and only if Actions are enabled for the repository. A brand-new repo sometimes has Actions turned off until they are allowed in the repository settings.
