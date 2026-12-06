# ============================================================
# TESTS: GET PRODUCT, ORDER SUMMARY (DAY 15)
# ============================================================

import pytest

from draft_orders import format_item
from order_item import OrderItem
from products import get_product
from summaries import build_summary_text, save_order_summary


@pytest.fixture
def sample_order():
    """
    A sample draft order with 2 products.
    """

    return {
        "order_id": "D1001",
        "created_at": "2026-12-07 10:30:45",
        "status": "Draft",
        "items": [
            OrderItem("PR102", "Mouse", 500, 2).to_dict(),
            OrderItem("PR105", "USB Cable", 200, 3).to_dict()
        ],
        "total": "1600.00"
    }


def test_get_product_missing_code_is_rejected():
    with pytest.raises(ValueError):
        get_product("ZZ999")


def test_format_item(sample_order):
    item = sample_order["items"][0]

    assert format_item(item) == "2 x Mouse @ Rs 500.00 = Rs 1000.00"


def test_summary_text_has_items_and_total(sample_order):
    text = build_summary_text(sample_order)

    assert "Order ID: D1001" in text
    assert "3 x USB Cable @ Rs 200.00 = Rs 600.00" in text
    assert "Total: Rs 1600.00" in text


def test_save_summary_file(tmp_path, sample_order):
    path = save_order_summary(sample_order, folder=tmp_path)

    assert path.name == "D1001.txt"
    assert path.read_text(encoding="utf-8") == build_summary_text(sample_order)
