"""Dependency-light option payoff, probability, and theta helpers.

Educational paper-trading math. Not financial advice. Prices are inputs; this
package never fetches a market.
"""

from optionsmath.black_scholes import delta, implied_vol, price
from optionsmath.payoff import Payoff, position_payoff
from optionsmath.probability import terminal_pop
from optionsmath.theta import bs_theta, one_day_theta

__all__ = [
    "Payoff",
    "bs_theta",
    "delta",
    "implied_vol",
    "one_day_theta",
    "position_payoff",
    "price",
    "terminal_pop",
]
