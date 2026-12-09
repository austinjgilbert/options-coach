# Walk-forward backtests

Results of walk-forward tests will be saved in this folder. None are here yet.

A backtest is not a track record of the
paper account. The paper account is the ledger.

## What a result file should contain

Name it `YYYY-MM-DD-<short-name>.md`.

- The rule set, and the git revision or the playbook change-log date it came from.
- The in-sample window and the out-of-sample window, as dates.
- Every price series named with its source. Do not paste a price that has no source.
- The position-sizing rule used (the conviction table, or a simpler fixed fraction).
- Costs, if any. The paper account currently assumes zero commissions. Say so if the test does too.
- What was measured: max drawdown, average trade, and how many trades, at a minimum.
- A one-line statement that the result is hypothetical relative to the live paper ledger.

Do not drop a parameter search into this folder without the out-of-sample window. A single in-sample table is a note in the file's "rejected" section, not a result.
