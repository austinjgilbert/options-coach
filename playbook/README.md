# Playbook

How to run this curriculum and the daily paper game from whatever day you start.
Version 1 was written Wed Dec 9, 2026.
Rule changes go in the change log after a weekly review. The macro calendar is
[macro-calendar.md](macro-calendar.md).

The dollar caps below use the starting $100,000 paper account. After equity
moves, 2% means 2% of current paper equity, and the weekly review is what
changes the base. Until that review, use the table as written.

## Setup

1. Read the repository README once, including the paper-only line.
2. Read this file and `math/account.yaml`. They are the same rules.
3. Start at Lesson 1 even if you open the repo months after Dec 9, 2026. The curriculum does not skip ahead because the calendar did.
4. Keep the ledger columns stable. `scripts/daily_sync.py` expects `paper-ledger.csv` with those columns.
5. Do not connect a brokerage. Do not enter a real order. There is no "GO" step in this repo that spends money.

## Hard rules

1. PAPER ONLY. No real orders, no brokerage connection, no money movement.
2. Defined risk only. Every trade is a long option or a spread with a known max loss. No naked short options, no undefined-risk structures.
3. Max risk per trade: 2% of account = $2,000 to start (2% of the current paper equity once it moves; reviewed weekly).
4. Max 3 open event trades at once.
5. Cite every price with time (CT) and source. No source, no trade. If a real option quote can't be pulled, log nothing.
6. Entry price = mid of bid/ask at the cited time. Mids are optimistic; note the bid/ask spread in the trade notes.
7. Never call a trade guaranteed. Use "high-conviction, defined risk." Probability of profit (POP) is a model estimate; state the method.
8. Every trade has written kill criteria before entry.

## Sizing by conviction

Risk means the max loss of the position.

| Conviction | Max risk | $ at $100k |
|---|---|---|
| 1 | 0.5% | $500 |
| 2 | 1.0% | $1,000 |
| 3 | 1.5% | $1,500 |
| 4 | 2.0% | $2,000 |
| 5 | 2.0% (cap) | $2,000 |

If that budget buys zero contracts, skip the trade.

## Exits (defaults)

- Credit spreads and condors: take profit at about 50% of max gain. Stop when the cost to close is about 2x the credit received (loss about equal to the credit), or on a kill trigger.
- Debit spreads: take profit at about 60-70% of max gain. Stop at about 50% of the debit lost, or on a kill trigger.
- Close or review everything before expiration week ends. Do not hold through expiration unless the lesson you are on calls for it.

## The daily loop

Do these in order. Skip a step only by writing down why.

1. Read [macro-calendar.md](macro-calendar.md). If you also keep a Macro Desk board outside this repo, read it as a second source and do not drop the in-repo calendar. Times in the calendar are already CT.
2. Take the three-question quiz for the lesson you are on. Score it against the answer key, which stays in a separate file. Log the score in `curriculum/QUIZ-LOG.md`.
3. Build at most one to three paper trades, and only inside the open-event cap. Pull quotes yourself. This repository does not fetch them.
4. Log the trade in the ledger with every column filled, including source and CT time. Then run `python scripts/daily_sync.py --source <export>` or `python scripts/regenerate.py` so the daily file and the scoreboard match the ledger.
5. After the close, mark open trades to the mid and fill the mark columns. Until that mark exists, the daily log's mark-to-market section stays pending.
6. Update `paper-trades/account.csv` when cash, reserved max loss, or equity changes. Zero commissions unless a later review says otherwise.

## The pre-market idea

Write the idea before you look for a strike that flatters it.

- What event is on the calendar, at what CT time, and how was that time checked (official page, second-hand calendar, or a recurring rule)? The calendar file's tags are the vocabulary.
- What has to be true of the underlying for the idea to be right? One sentence.
- What would show the idea is wrong? That sentence becomes the kill line.
- Is this long premium or short premium? Say which, and say what IV crush or a gap would do.
- Conviction is an integer from 1 to 5. It sets the risk budget. It is not a probability. The POP, if you state one, is a separate number with a method. The method in `math/FORMULAS.md` is the risk-neutral lognormal one, and its assumptions have to be named in the ledger.

## Trade construction checklist

- [ ] Ticker, structure, and each leg (buy or sell, strike, call or put).
- [ ] Expiry.
- [ ] Quantity from the conviction budget and the max-loss formula, not from a round number of contracts you liked first.
- [ ] Entry is the mid. Bid and ask of each leg are in the notes, with timestamp (CT) and source.
- [ ] Max loss, max gain, and breakeven computed with `math/optionsmath` (or the formulas) and written in the ledger.
- [ ] POP, if stated, names the method. For the risk-neutral lognormal method, write spot, IV, and the year-fraction you used, and that it is not a real-world guarantee.
- [ ] Kill criteria and the prove line are filled before the status is OPEN.
- [ ] Open event trades, including this one, are three or fewer.
- [ ] The structure is defined risk. If it is not, it is not a trade in this system.
- [ ] A chart snapshot path is reserved under `paper-trades/charts/YYYY-MM-DD/` even if the file is not saved yet.

## After-close mark

- Mark each open trade at the mid of the same structure, with a new CT time and a source.
- Put that mid in `mark_price`, the date in `mark_date`, and the difference from entry in `unrealized_pnl`. Use a loss as a negative number.
- Do not carry the entry mid forward and call it a mark. If you could not get a quote, leave the mark pending and write that in the notes.
- Realized P&L stays blank until status is CLOSED. Closing needs `close_date`, `close_price`, `close_source`, and `realized_pnl`.
- Then run `python scripts/regenerate.py`.

## Scoring

- A win is a closed trade with realized P&L greater than zero. A loss is realized P&L less than zero. Zero is a scratch and is not a win.
- Win rate uses closed trades only.
- Conviction calibration compares, inside each conviction bucket, the win rate with the average POP you wrote down. The procedure is in `tuning/calibration.md`.
- A rule break is anything in the `rule_breaks` column other than empty or `none`. It stays on the scoreboard after the trade is closed.

## The weekly review

Copy `tuning/weekly-review-template.md` to `tuning/weekly/YYYY-MM-DD.md` (create the folder when you do). Fill it. The review covers:

- Win rate, average win, average loss.
- Calibration: conviction versus outcome, from the scoreboard table.
- Rule breaks.
- For each event trade that resolved: the implied move you cited versus the move that actually printed, each with its source.
- Whether any rule should change. If it should, change `playbook/README.md` and `math/account.yaml` together and add a change-log line.

## Change log

- 2026-12-09: created from the seed playbook. Added the setup, pre-market, construction, mark, scoring, and weekly-review steps so the same loop can be started on a later date.
