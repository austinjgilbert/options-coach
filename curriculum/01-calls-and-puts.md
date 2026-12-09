# Lesson 1: What an option is, calls vs puts, payoff, moneyness
Not financial advice. Paper trading and education only.

**What an option is.** A contract that gives you the right, not the obligation, to buy or sell 100 shares of something at a fixed price (the strike) on or before a set date (the expiry). You pay a price up front, the premium. That premium is the most you can lose when you buy one.

**Call vs put.**
- Call = right to BUY at the strike. You want the stock to go up.
- Put = right to SELL at the strike. You want the stock to go down.

**Payoff at expiry (per share).**
- Call = max(stock - strike, 0) - premium paid
- Put = max(strike - stock, 0) - premium paid
Breakeven: call = strike + premium. Put = strike - premium.

**Moneyness.** Compare stock price to strike.
- Call: strike below stock = in the money (ITM); near stock = at the money (ATM); above stock = out of the money (OTM). Puts are the mirror image.

**Worked example, SPY.** SPY traded at $725.48 at 9:57 AM CT, Dec 9, 2026 (Nasdaq.com, real-time). SPY Dec 14 options, quotes as of 9:57 AM CT (Nasdaq.com option chain):
- 725 call: bid 7.16 / ask 7.20, mid $7.18 = $718 per contract (x100). Breakeven at expiry = 732.18. Max loss = $718.
- 725 put: bid 6.30 / ask 6.34, mid $6.32 = $632. Breakeven = 718.68.
- If SPY ends at 740: call is worth $15, profit = 15 - 7.18 = $7.82/share = $782. The 740 call itself would be OTM today (mid 1.25), 710 call is ITM.

## Quiz (answers in lesson-01-answers.md)
1. You buy the SPY 725 call for $7.18. At expiry SPY is 735. Profit per share?
   A) $10.00  B) $7.18  C) $2.82  D) -$7.18
2. Which position gains when the stock falls?
   A) Long put  B) Long call  C) Neither  D) Both
3. SPY is 725.48. The 740 call is:
   A) ITM  B) OTM  C) ATM  D) Can't tell
