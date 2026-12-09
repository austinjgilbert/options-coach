# Chart snapshots

Chart snapshots live here. A TradingView PNG, or a markdown file that only
contains a link, goes at:

```
paper-trades/charts/YYYY-MM-DD/<trade_id>-<entry|mark>-<ticker>-<timeframe>.png
paper-trades/charts/YYYY-MM-DD/<trade_id>-<entry|mark>-<ticker>-<timeframe>.md
```

Examples of the names, with no files behind them yet:

- `charts/2026-12-09/T001-entry-SPY-1D.png`
- `charts/2026-12-09/T002-entry-TLT-1D.md`

`<entry|mark>` is `entry` for the open and `mark` for a later mark-to-market.
The date in the folder is the CT date of that snapshot. The image or the link
is the chart. The price used in the ledger still needs its own timestamp and
source. A picture of a chart is not a substitute for the quote in the ledger.

Nothing has been saved yet.
