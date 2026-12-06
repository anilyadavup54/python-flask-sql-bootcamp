# ============================================================
# CONFTEST: SHARED TEST SETUP HELPERS (FIXTURES)
#
# pytest finds this file automatically.
# Every test file can use these fixtures without importing them.
# ============================================================

import json

import pytest


@pytest.fixture
def sample_product():
    """
    A sample product, like one product in the catalog.
    Each test gets a fresh copy.
    """

    return {
        "name": "Mouse",
        "price": 500,
        "stock": 50,
        "category": "Accessories"
    }


@pytest.fixture
def products_file(tmp_path):
    """
    A temporary products.json file with 2 products.
    tmp_path is a built-in pytest fixture: a new, empty folder for each test.
    """

    products = {
        "PR101": {"name": "Laptop", "price": 55000, "stock": 10, "category": "Electronics"},
        "PR102": {"name": "Mouse", "price": 500, "stock": 50, "category": "Accessories"}
    }

    path = tmp_path / "products.json"

    path.write_text(json.dumps(products), encoding="utf-8")

    return path
