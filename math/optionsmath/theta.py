"""Theta models.

bs_theta is the Black-Scholes partial derivative with respect to a year of
calendar time, divided by 365 so the result is per calendar day. It is the
model's instantaneous decay, not a quoted market theta.

one_day_theta is the finite difference used in the seed research/theta.py:
price(T) - price(T - 1/365). The seed script's spot of 100, rate 4%, and
vol 20% are hypothetical illustration inputs, not a market.
"""

from __future__ import annotations

from math import exp, log, pi, sqrt

from optionsmath.black_scholes import norm_cdf, price


def _norm_pdf(x: float) -> float:
    return exp(-x * x / 2.0) / sqrt(2.0 * pi)


def bs_theta(
    spot: float,
    strike: float,
    t_years: float,
    rate: float,
    dividend_yield: float,
    vol: float,
    call_put: str,
) -> float:
    """Model theta in price points per calendar day (usually negative for longs)."""
    if t_years <= 0 or vol <= 0:
        return 0.0
    sqrt_t = sqrt(t_years)
    d1 = (log(spot / strike) + (rate - dividend_yield + vol * vol / 2.0) * t_years) / (
        vol * sqrt_t
    )
    d2 = d1 - vol * sqrt_t
    decay = -spot * _norm_pdf(d1) * vol * exp(-dividend_yield * t_years) / (2.0 * sqrt_t)
    if call_put == "C":
        annual = (
            decay
            - rate * strike * exp(-rate * t_years) * norm_cdf(d2)
            + dividend_yield * spot * exp(-dividend_yield * t_years) * norm_cdf(d1)
        )
    elif call_put == "P":
        annual = (
            decay
            + rate * strike * exp(-rate * t_years) * norm_cdf(-d2)
            - dividend_yield * spot * exp(-dividend_yield * t_years) * norm_cdf(-d1)
        )
    else:
        raise ValueError("call_put must be 'C' or 'P'")
    return annual / 365.0


def one_day_theta(
    spot: float,
    strike: float,
    t_years: float,
    rate: float,
    dividend_yield: float,
    vol: float,
    call_put: str,
) -> float:
    """Price today minus price one calendar day closer to expiry."""
    later = price(spot, strike, t_years, rate, dividend_yield, vol, call_put)
    sooner_t = max(t_years - 1.0 / 365.0, 1e-9)
    sooner = price(spot, strike, sooner_t, rate, dividend_yield, vol, call_put)
    return later - sooner


def sqrt_extrinsic_fraction(days_left: float, days_start: float) -> float:
    """Rough ATM sketch: extrinsic left ≈ starting extrinsic * sqrt(t / t0).

    This is not Black-Scholes. It ignores rates, skew, and the fact that
    deep in-the-money options have little extrinsic left to decay.
    """
    if days_left < 0 or days_start <= 0:
        raise ValueError("days must be non-negative and days_start positive")
    if days_left > days_start:
        raise ValueError("days_left cannot exceed days_start")
    return sqrt(days_left / days_start)
