# ============================================================
# TESTS: ORDER TOTALS AND SAVED PRICES
# ============================================================

from decimal import Decimal

import pytest

from draft_orders import calculate_order_total
from money import to_money
from order_item import OrderItem


def test_line_total():
    # Arrange
    item = OrderItem("PR102", "Mouse", 500, 2)

    # Act
    actual = item.line_total()

    # Assert
    assert actual == Decimal("1000.00")


def test_line_total_matches_earlier_calculation():
    # The class must give the same result as the Day 12 calculation.
    item = OrderItem("PR103", "Keyboard", "1199.50", 4)

    earlier_total = to_money("1199.50") * 4

    assert item.line_total() == earlier_total


def test_order_item_rejects_zero_quantity():
    with pytest.raises(ValueError):
        OrderItem("PR102", "Mouse", 500, 0)


def test_order_total_with_several_products():
    order = {
        "items": [
            OrderItem("PR102", "Mouse", 500, 2).to_dict(),
            OrderItem("PR105", "USB Cable", 200, 3).to_dict()
        ]
    }

    assert calculate_order_total(order) == Decimal("1600.00")


def test_saved_price_does_not_change(sample_product):
    # The price is copied when the item is created.
    item = OrderItem("PR102", sample_product["name"], sample_product["price"], 2)

    # The catalog price changes later.
    sample_product["price"] = 550

    assert item.unit_price == Decimal("500.00")
