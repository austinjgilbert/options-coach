# Conviction calibration

Conviction is a sizing label from 1 to 5. It is not a probability. The
probability of profit, when a trade states one, is a separate model number
and has to name its method. With zero closed trades, every cell below
is the procedure, not a result.

## The score

When a trade closes:

1. Read `conviction_1to5` from the row as it was written at entry. Do not edit it after the outcome.
2. A win is `realized_pnl` greater than zero. A loss is less than zero. A zero is a scratch. Scratches count as closed trades and not as wins.
3. Parse the POP you wrote, if it contains a percent. Average those percents inside the conviction bucket. Trades with no percent stay out of the average and still count in the win rate.
4. Compare the bucket's win rate with its average stated POP.

`scripts/regenerate.py` writes that table onto the scoreboard from the ledger.
The comparison is descriptive. It does not change the sizing table by itself.

## How to read a bucket

- If the win rate sits near the average POP you stated, the stated confidence and the outcomes are in the same neighborhood. That still is not proof the model is right. The sample is the closed trades in that bucket, and the POP was usually a risk-neutral expiry probability, which is not a real-world win rate. `math/FORMULAS.md` lists those assumptions.
- If the win rate is well below the POP you keep writing down, you are stating more confidence than the closes have earned. The weekly review says so in a sentence. The allowed responses are: lower the conviction you assign next time, or stop stating a POP you cannot explain. Raising size is not a response.
- If the win rate is well above the POP, do not treat that as permission to size past the 2% cap. A few winners will do that by luck. Wait for more closes.
- Conviction 5 uses the same 2% cap as conviction 4. A "5" cannot buy more risk than a "4". Calibration can still show whether a 5 wins more often than a 4. If it does not, stop using 5.

There is no minimum sample written into the rules. The weekly review names the count it is looking at. A bucket with one close is a story, not a rate.

## Rule breaks

A rule break is not a calibration event. It is recorded on the trade and on
the scoreboard. A winning trade that broke a rule stays a rule break. Do not
average it into "what worked" without the break beside it.
