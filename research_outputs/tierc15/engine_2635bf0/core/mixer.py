"""The mixer (B5): wishes in, wanted positions out.

For a book with attachments S and risk shares w_S (summing to 1), coin c, bell t:
  unit   u = clip(0.01 / vol, 0.25, 4)            (the ruler's own unit)
  g      = sum over S of w_S * kappa_S * wish_S   (kappa_S = 1 / sd of S's daily panel P&L on the reference)
  wanted f = B * g * u / n                        (n = coins of the book past warm-up at the bell)
  band   a coin is traded to f only when |f - held| >= band * B * (sum of w_S * kappa_S) * u / n
Paper equity is 1; results add.  Lot rounding and the venue's minimum order are written here, tested, and
switched off on paper.
"""
import math


def check_shares(shares: dict) -> None:
    if abs(sum(shares.values()) - 1.0) > 1e-12 or any(w < 0 for w in shares.values()):
        raise SystemExit(f"HALT: a book's risk shares must be non-negative and sum to 1, not {sum(shares.values())!r}")


def gross_wish(shares: dict, kappa: dict, wish: dict) -> float:
    return sum(w * kappa[s] * wish[s] for s, w in shares.items())


def full_position(shares: dict, kappa: dict, B: float, u: float, n: int) -> float:
    """The size of a wish of 1 from every attachment: the yardstick of the dead-band."""
    return B * sum(w * kappa[s] for s, w in shares.items()) * u / n


def wanted(shares: dict, kappa: dict, B: float, wish: dict, u: float, n: int) -> float:
    return B * gross_wish(shares, kappa, wish) * u / n


def trade(f: float, held: float, band: float, full: float) -> bool:
    return abs(f - held) >= band * full


# ── helpers for a real venue; OFF on paper (paper is arithmetic)
def lot_round(quantity: float, size_decimals: int) -> float:
    """Round a quantity toward zero to the venue's lot (10^-size_decimals)."""
    q = 10 ** size_decimals
    return math.trunc(quantity * q + (1e-9 if quantity > 0 else -1e-9)) / q


def meets_minimum(quantity: float, price: float, minimum_usd: float = 10.0) -> bool:
    """The venue refuses an order worth less than 10 dollars."""
    return abs(quantity) * price >= minimum_usd
