# ============================================================
# MONEY: THE PROVIDED DECIMAL HELPER
#
# float is not always exact:   0.1 + 0.2 = 0.30000000000000004
# Decimal is exact:            Decimal("0.1") + Decimal("0.2") = 0.3
# ============================================================

# Built-in module for exact decimal numbers
from decimal import Decimal, ROUND_HALF_UP


def to_money(value) -> Decimal:
    """
    Convert a price to an exact Decimal amount in Rs,
    with 2 decimal places.

    Examples:
        to_money("499.99") -> 499.99
        to_money(500)      -> 500.00
        to_money("12.345") -> 12.35
    """

    # Turn the value into text first, then into an exact Decimal.
    # Keep exactly 2 decimal places and round .005 and above up.
    return Decimal(str(value)).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )
