# Tuning

What to keep, what to drop, and how conviction gets checked against results.

This folder starts empty of opinions on purpose. On Dec 9, 2026 the paper
account had two open trades and nothing closed, so there is no result yet
that "worked."

## What goes here

- `calibration.md`: how a conviction of 1 through 5 is scored after a trade closes.
- `weekly-review-template.md`: the blank review. Copy it. Do not fill the template in place.
- `weekly/YYYY-MM-DD.md`: a filled review, added when a week has actually been reviewed.
- `backtests/`: walk-forward studies. See `backtests/README.md`. None are stored yet.
- A short note, after a review, of a rule that was broken (`rule_breaks` on the ledger) and whether the rule or the behavior changes. Do not silently edit history out of the ledger.

## What worked / what did not

Add a dated paragraph only after a closed trade or a finished review. Include
the trade id. Do not add a moral before the outcome exists.
