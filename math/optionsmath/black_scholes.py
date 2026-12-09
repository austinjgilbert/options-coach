"""Black-Scholes prices, implied vol, and delta. Ported from the seed data/bs.py."""

from __future__ import annotations

from math import erf, exp, log, sqrt


def norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + erf(x / sqrt(2.0)))


def price(
    spot: float,
    strike: float,
    t_years: float,
    rate: float,
    dividend_yield: float,
    vol: float,
    call_put: str,
) -> float:
    """European call or put. call_put is 'C' or 'P'."""
    if t_years <= 0 or vol <= 0 or spot <= 0 or strike <= 0:
        intrinsic = max(spot - strike, 0.0) if call_put == "C" else max(strike - spot, 0.0)
        return intrinsic
    d1 = (log(spot / strike) + (rate - dividend_yield + vol * vol / 2.0) * t_years) / (
        vol * sqrt(t_years)
    )
    d2 = d1 - vol * sqrt(t_years)
    if call_put == "C":
        return spot * exp(-dividend_yield * t_years) * norm_cdf(d1) - strike * exp(
            -rate * t_years
        ) * norm_cdf(d2)
    if call_put == "P":
        return strike * exp(-rate * t_years) * norm_cdf(-d2) - spot * exp(
            -dividend_yield * t_years
        ) * norm_cdf(-d1)
    raise ValueError("call_put must be 'C' or 'P'")


def implied_vol(
    spot: float,
    strike: float,
    t_years: float,
    rate: float,
    dividend_yield: float,
    option_price: float,
    call_put: str,
) -> float:
    """Bisection implied vol. Returns a decimal (0.20 == 20%)."""
    lo, hi = 0.01, 4.0
    for _ in range(100):
        mid = (lo + hi) / 2.0
        if price(spot, strike, t_years, rate, dividend_yield, mid, call_put) > option_price:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2.0


def delta(
    spot: float,
    strike: float,
    t_years: float,
    rate: float,
    dividend_yield: float,
    vol: float,
    call_put: str,
) -> float:
    d1 = (log(spot / strike) + (rate - dividend_yield + vol * vol / 2.0) * t_years) / (
        vol * sqrt(t_years)
    )
    discount = exp(-dividend_yield * t_years)
    if call_put == "C":
        return discount * norm_cdf(d1)
    if call_put == "P":
        return discount * (norm_cdf(d1) - 1.0)
    raise ValueError("call_put must be 'C' or 'P'")


def prob_below(
    spot: float,
    strike: float,
    t_years: float,
    rate: float,
    dividend_yield: float,
    vol: float,
) -> float:
    """Risk-neutral P(S_T < strike) = N(-d2)."""
    d2 = (log(spot / strike) + (rate - dividend_yield - vol * vol / 2.0) * t_years) / (
        vol * sqrt(t_years)
    )
    return norm_cdf(-d2)
