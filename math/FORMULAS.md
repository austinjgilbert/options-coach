# Option math used by this repo

Paper trading and education only. Not financial advice. None of the formulas
look up a price. Every market input has to come from a cited quote. Numbers
in the unit tests are the Dec 9, 2026 ledger rows (Nasdaq.com, 9:57 AM CT),
not new prices.

Contracts multiply by 100. `qty` is the number of spreads or condors.
Premiums below are per share. A credit is cash received. A debit is cash paid.

## Long call

\[
\text{payoff} = \max(S_T - K, 0) - P
\]

\[
\text{max loss} = 100 \cdot qty \cdot P, \quad \text{max gain} = \infty, \quad \text{breakeven} = K + P
\]

## Long put

\[
\text{payoff} = \max(K - S_T, 0) - P
\]

\[
\text{max loss} = 100 \cdot qty \cdot P, \quad \text{max gain} = \infty, \quad \text{breakeven} = K - P
\]

## Bull call debit spread

Long call at \(K_1\), short call at \(K_2 > K_1\), net debit \(D\). Width \(W = K_2 - K_1\).

\[
\text{max loss} = 100 \cdot qty \cdot D, \quad \text{max gain} = 100 \cdot qty \cdot (W - D), \quad \text{breakeven} = K_1 + D
\]

Requires \(0 < D < W\).

## Bear put debit spread

Long put at \(K_1\), short put at \(K_2 < K_1\), net debit \(D\). Width \(W = K_1 - K_2\).

\[
\text{max loss} = 100 \cdot qty \cdot D, \quad \text{max gain} = 100 \cdot qty \cdot (W - D), \quad \text{breakeven} = K_1 - D
\]

T002 is this structure: long 81 put, short 79 put, debit 0.72, qty 13.
Max loss \(0.72 \times 100 \times 13 = 936\). Max gain \(1.28 \times 100 \times 13 = 1664\).
Breakeven \(81 - 0.72 = 80.28\).

## Bull put credit spread

Short put at \(K_2\), long put at \(K_1 < K_2\), net credit \(C\). Width \(W = K_2 - K_1\).

\[
\text{max gain} = 100 \cdot qty \cdot C, \quad \text{max loss} = 100 \cdot qty \cdot (W - C), \quad \text{breakeven} = K_2 - C
\]

## Bear call credit spread

Short call at \(K_1\), long call at \(K_2 > K_1\), net credit \(C\). Width \(W = K_2 - K_1\).

\[
\text{max gain} = 100 \cdot qty \cdot C, \quad \text{max loss} = 100 \cdot qty \cdot (W - C), \quad \text{breakeven} = K_1 + C
\]

## Iron condor (net credit)

Long put \(K_{lp}\), short put \(K_{sp}\), short call \(K_{sc}\), long call \(K_{lc}\), with
\(K_{lp} < K_{sp} < K_{sc} < K_{lc}\), net credit \(C\).

\[
W = \max(K_{sp} - K_{lp},\; K_{lc} - K_{sc})
\]

\[
\text{max gain} = 100 \cdot qty \cdot C, \quad \text{max loss} = 100 \cdot qty \cdot (W - C)
\]

\[
\text{breakevens} = K_{sp} - C \quad \text{and} \quad K_{sc} + C
\]

Only one wing can finish in the money, so the wider wing sets the loss.
T001: 705/710 put and 740/745 call, credit 1.395, qty 4, wing 5.
Max loss \((5 - 1.395) \times 100 \times 4 = 1442\). Max gain \(1.395 \times 100 \times 4 = 558\).
Breakevens \(710 - 1.395 = 708.605\) and \(740 + 1.395 = 741.395\).

## Long straddle

Long call and long put at the same strike \(K\), combined debit \(D\).

\[
\text{max loss} = 100 \cdot qty \cdot D, \quad \text{max gain} = \infty
\]

\[
\text{breakevens} = K - D \quad \text{and} \quad K + D
\]

A short straddle has unlimited loss. The account rules do not allow it.

## Long strangle

Long put at \(K_p\), long call at \(K_c > K_p\), combined debit \(D\).

\[
\text{max loss} = 100 \cdot qty \cdot D, \quad \text{max gain} = \infty
\]

\[
\text{breakevens} = K_p - D \quad \text{and} \quad K_c + D
\]

A short strangle has unlimited loss. The account rules do not allow it.

## Long calendar (same strike)

Short the near expiry, long a later expiry, net debit \(D\).

\[
\text{max loss} = 100 \cdot qty \cdot D
\]

There is no closed-form max gain or breakeven. At the near expiry \(\tau\),
the short leg is gone and the long leg is worth the Black-Scholes price
\(V(S_\tau, K, T-\tau, \sigma)\). The breakeven spots solve

\[
V(S_\tau, K, T-\tau, \sigma) = D
\]

which depends on the implied volatility that is still in the back month.
Treat max gain as unknown until that volatility is cited. Leaving the short
leg to expire while keeping a naked long is still defined risk on the long;
do not sell the long and keep the short.

## Probability of profit (risk-neutral lognormal)

Under geometric Brownian motion, the risk-neutral distribution of the
terminal price satisfies

\[
\ln S_T \sim \mathcal{N}\!\left(\ln S_0 + (r - q - \tfrac{1}{2}\sigma^2)T,\; \sigma^2 T\right)
\]

\[
d_2(K) = \frac{\ln(S_0/K) + (r - q - \tfrac{1}{2}\sigma^2)T}{\sigma\sqrt{T}}
\]

\[
\mathbb{P}(S_T > K) = N(d_2(K)), \qquad \mathbb{P}(S_T < K) = N(-d_2(K))
\]

Expiry probability of profit uses the breakeven(s) above:

| Structure | Terminal POP |
|---|---|
| Long call, bull call debit, bull put credit | \(\mathbb{P}(S_T > BE)\) |
| Long put, bear put debit, bear call credit | \(\mathbb{P}(S_T < BE)\) |
| Iron condor, long straddle, long strangle | \(\mathbb{P}(BE_{low} < S_T < BE_{high})\) |

Assumptions, all of which are false often enough to matter:

- Volatility, rates, and dividend yield stay constant. One number for \(\sigma\) ignores skew. T002's ledger cites two implied vols (16.2% and 14.2%); a single-vol POP is a simplification.
- Paths are continuous. No earnings gap, no auction gap.
- Exercise is European. The number is about the expiration print only.
- The drift is \(r - q\), not a view. This is not a forecast of how often the trade wins in the real world.
- Early exits, the bid/ask spread, and assignment are ignored.

The ledger's T001 note (~67% at 19.5% IV and about 61% at 22%, \(T = 5.2/365\), spot taken from the cited Nasdaq quote) is this formula with \(r = q = 0\) and the condor breakevens. Code: `optionsmath.probability`.

## Theta

Black-Scholes theta per calendar day. \(\phi\) is the standard normal density.

\[
\Theta_{call}/365 = \frac{1}{365}\Big[
-\frac{S_0 \phi(d_1) \sigma e^{-qT}}{2\sqrt{T}}
- r K e^{-rT} N(d_2)
+ q S_0 e^{-qT} N(d_1)
\Big]
\]

\[
\Theta_{put}/365 = \frac{1}{365}\Big[
-\frac{S_0 \phi(d_1) \sigma e^{-qT}}{2\sqrt{T}}
+ r K e^{-rT} N(-d_2)
- q S_0 e^{-qT} N(-d_1)
\Big]
\]

A one-day finite difference, matching the seed research script, is

\[
\theta_{1d} = V(T) - V(T - 1/365)
\]

An optional ATM sketch, not Black-Scholes, is square-root time:

\[
\frac{E(t)}{E(t_0)} \approx \sqrt{t / t_0}
\]

for extrinsic value while spot stays pinned at the strike. Deep in-the-money
options do not follow it.

Hypothetical illustration only: the seed script walks a call with spot 100,
rate 4%, vol 20%. Those are not market prices.
