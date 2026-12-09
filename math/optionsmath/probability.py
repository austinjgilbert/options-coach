"""Risk-neutral lognormal probability of finishing in a region at expiry.

Assumptions (these are not optional fine print):

- The underlying follows geometric Brownian motion with constant volatility.
- Rates and dividend yield are constant. Defaults are zero, which matches the
  Dec 9, 2026 ledger note for T001 (ATM IV 19.5%, T = 5.2 days, ~67%).
- No jumps. Earnings gaps and FOMC gaps violate this.
- European exercise: the probability is about the terminal price only.
- The measure is the risk-neutral measure (drift r - q), not a forecast of
  real-world frequency. A higher real-world drift does not appear.
- "Probability of profit" below is P(terminal price is inside the expiry
  profit region). It ignores early exit, commissions, and assignment.
"""

from __future__ import annotations

from math import log, sqrt

from optionsmath.black_scholes import norm_cdf


def prob_above(
    spot: float,
    level: float,
    t_years: float,
    vol: float,
    rate: float = 0.0,
    dividend_yield: float = 0.0,
) -> float:
    if spot <= 0 or level <= 0 or t_years <= 0 or vol <= 0:
        raise ValueError("spot, level, time, and vol must be positive")
    d2 = (
        log(spot / level) + (rate - dividend_yield - vol * vol / 2.0) * t_years
    ) / (vol * sqrt(t_years))
    return norm_cdf(d2)


def prob_below(
    spot: float,
    level: float,
    t_years: float,
    vol: float,
    rate: float = 0.0,
    dividend_yield: float = 0.0,
) -> float:
    return 1.0 - prob_above(spot, level, t_years, vol, rate, dividend_yield)


def prob_between(
    spot: float,
    low: float,
    high: float,
    t_years: float,
    vol: float,
    rate: float = 0.0,
    dividend_yield: float = 0.0,
) -> float:
    if high <= low:
        raise ValueError("high must be above low")
    return prob_above(spot, low, t_years, vol, rate, dividend_yield) - prob_above(
        spot, high, t_years, vol, rate, dividend_yield
    )


def terminal_pop(
    kind: str,
    spot: float,
    t_years: float,
    vol: float,
    breakevens: tuple[float, ...],
    rate: float = 0.0,
    dividend_yield: float = 0.0,
) -> float:
    """Expiry POP for a defined-risk kind: long_call, long_put, credit_put,
    debit_put, credit_call, debit_call, iron_condor, long_straddle, long_strangle.
    """
    if kind in {"iron_condor", "long_straddle", "long_strangle"}:
        low, high = breakevens
        return prob_between(spot, low, high, t_years, vol, rate, dividend_yield)
    if kind in {"long_call", "debit_call", "credit_put"}:
        (level,) = breakevens
        return prob_above(spot, level, t_years, vol, rate, dividend_yield)
    if kind in {"long_put", "debit_put", "credit_call"}:
        (level,) = breakevens
        return prob_below(spot, level, t_years, vol, rate, dividend_yield)
    raise ValueError(f"unsupported kind {kind!r}")
