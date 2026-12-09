"""Expiry payoffs for defined-risk structures.

Dollar figures use the standard equity-option multiplier of 100.
max_loss and max_gain are positive amounts (how much you can lose / make).
None means the side is unlimited. Short straddles and short strangles are
rejected: account rules allow defined risk only.
"""

from __future__ import annotations

from dataclasses import dataclass
import re


MULTIPLIER = 100


@dataclass(frozen=True)
class Payoff:
    max_loss: float | None
    max_gain: float | None
    breakevens: tuple[float, ...]
    defined_risk: bool


def _dollars(per_share: float, qty: int) -> float:
    return per_share * MULTIPLIER * qty


def long_call(strike: float, premium: float, qty: int = 1) -> Payoff:
    if premium < 0 or qty <= 0:
        raise ValueError("premium and qty must be positive")
    return Payoff(_dollars(premium, qty), None, (strike + premium,), True)


def long_put(strike: float, premium: float, qty: int = 1) -> Payoff:
    if premium < 0 or qty <= 0:
        raise ValueError("premium and qty must be positive")
    return Payoff(_dollars(premium, qty), None, (strike - premium,), True)


def bull_call_debit(long_strike: float, short_strike: float, debit: float, qty: int = 1) -> Payoff:
    width = short_strike - long_strike
    return _debit_vertical(width, debit, qty, breakeven=long_strike + debit)


def bear_put_debit(long_strike: float, short_strike: float, debit: float, qty: int = 1) -> Payoff:
    width = long_strike - short_strike
    return _debit_vertical(width, debit, qty, breakeven=long_strike - debit)


def bull_put_credit(short_strike: float, long_strike: float, credit: float, qty: int = 1) -> Payoff:
    width = short_strike - long_strike
    return _credit_vertical(width, credit, qty, breakeven=short_strike - credit)


def bear_call_credit(short_strike: float, long_strike: float, credit: float, qty: int = 1) -> Payoff:
    width = long_strike - short_strike
    return _credit_vertical(width, credit, qty, breakeven=short_strike + credit)


def _debit_vertical(width: float, debit: float, qty: int, breakeven: float) -> Payoff:
    if width <= 0 or debit <= 0 or debit >= width or qty <= 0:
        raise ValueError("debit vertical needs width > debit > 0")
    return Payoff(_dollars(debit, qty), _dollars(width - debit, qty), (breakeven,), True)


def _credit_vertical(width: float, credit: float, qty: int, breakeven: float) -> Payoff:
    if width <= 0 or credit <= 0 or credit >= width or qty <= 0:
        raise ValueError("credit vertical needs width > credit > 0")
    return Payoff(_dollars(width - credit, qty), _dollars(credit, qty), (breakeven,), True)


def iron_condor(
    long_put: float,
    short_put: float,
    short_call: float,
    long_call: float,
    credit: float,
    qty: int = 1,
) -> Payoff:
    """Short put spread plus short call spread, opened for a net credit."""
    put_width = short_put - long_put
    call_width = long_call - short_call
    if min(put_width, call_width) <= 0 or short_put >= short_call:
        raise ValueError("iron condor strikes must be long put < short put < short call < long call")
    if credit <= 0 or credit >= max(put_width, call_width) or qty <= 0:
        raise ValueError("credit must be positive and smaller than the wider wing")
    wider = max(put_width, call_width)
    return Payoff(
        _dollars(wider - credit, qty),
        _dollars(credit, qty),
        (short_put - credit, short_call + credit),
        True,
    )


def long_straddle(strike: float, debit: float, qty: int = 1) -> Payoff:
    if debit <= 0 or qty <= 0:
        raise ValueError("debit and qty must be positive")
    return Payoff(_dollars(debit, qty), None, (strike - debit, strike + debit), True)


def long_strangle(put_strike: float, call_strike: float, debit: float, qty: int = 1) -> Payoff:
    if call_strike <= put_strike or debit <= 0 or qty <= 0:
        raise ValueError("strangle needs put strike < call strike and a positive debit")
    return Payoff(
        _dollars(debit, qty),
        None,
        (put_strike - debit, call_strike + debit),
        True,
    )


def long_calendar(debit: float, qty: int = 1) -> Payoff:
    """Long calendar (short near, long far), same strike.

    Max loss is the debit if the position is held as a defined-risk package
    and the short leg is not left naked after expiry. Max gain and breakevens
    have no closed form: at the near expiry they are the spots where the
    remaining long option's value equals the debit, which depends on the
    implied vol still in the back month.
    """
    if debit <= 0 or qty <= 0:
        raise ValueError("debit and qty must be positive")
    return Payoff(_dollars(debit, qty), None, (), True)


_LEG = re.compile(r"(BUY|SELL)\s+([0-9]+(?:\.[0-9]+)?)([CP])", re.IGNORECASE)
_PREMIUM = re.compile(r"([0-9]+(?:\.[0-9]+)?)\s+(credit|debit)", re.IGNORECASE)


def parse_legs(legs: str) -> list[tuple[str, float, str]]:
    found = [(side.upper(), float(strike), right.upper()) for side, strike, right in _LEG.findall(legs)]
    if not found:
        raise ValueError(f"no legs parsed from {legs!r}")
    return found


def parse_premium(entry_price: str) -> tuple[str, float]:
    match = _PREMIUM.search(entry_price)
    if not match:
        raise ValueError(f"no credit/debit parsed from {entry_price!r}")
    return match.group(2).lower(), float(match.group(1))


def position_payoff(structure: str, legs: str, entry_price: str, qty: int) -> Payoff:
    """Dispatch on the ledger's structure name and leg string."""
    kind, premium = parse_premium(entry_price)
    parsed = parse_legs(legs)
    name = structure.lower()
    if "iron condor" in name:
        if kind != "credit":
            raise ValueError("iron condor ledger rows are net credit")
        puts = [(side, strike) for side, strike, right in parsed if right == "P"]
        calls = [(side, strike) for side, strike, right in parsed if right == "C"]
        long_put_k = next(strike for side, strike in puts if side == "BUY")
        short_put_k = next(strike for side, strike in puts if side == "SELL")
        short_call_k = next(strike for side, strike in calls if side == "SELL")
        long_call_k = next(strike for side, strike in calls if side == "BUY")
        return iron_condor(long_put_k, short_put_k, short_call_k, long_call_k, premium, qty)
    if "bear put" in name:
        if kind != "debit":
            raise ValueError("bear put debit expected")
        long_k = next(strike for side, strike, right in parsed if side == "BUY" and right == "P")
        short_k = next(strike for side, strike, right in parsed if side == "SELL" and right == "P")
        return bear_put_debit(long_k, short_k, premium, qty)
    if "bull call" in name:
        long_k = next(strike for side, strike, right in parsed if side == "BUY" and right == "C")
        short_k = next(strike for side, strike, right in parsed if side == "SELL" and right == "C")
        return bull_call_debit(long_k, short_k, premium, qty)
    if "bull put" in name:
        short_k = next(strike for side, strike, right in parsed if side == "SELL" and right == "P")
        long_k = next(strike for side, strike, right in parsed if side == "BUY" and right == "P")
        return bull_put_credit(short_k, long_k, premium, qty)
    if "bear call" in name:
        short_k = next(strike for side, strike, right in parsed if side == "SELL" and right == "C")
        long_k = next(strike for side, strike, right in parsed if side == "BUY" and right == "C")
        return bear_call_credit(short_k, long_k, premium, qty)
    if "straddle" in name and "short" not in name:
        strike = parsed[0][1]
        return long_straddle(strike, premium, qty)
    if "strangle" in name and "short" not in name:
        put_k = min(strike for _, strike, right in parsed if right == "P")
        call_k = max(strike for _, strike, right in parsed if right == "C")
        return long_strangle(put_k, call_k, premium, qty)
    if "calendar" in name:
        return long_calendar(premium, qty)
    raise ValueError(f"unsupported structure {structure!r}")
