# ============================================================
# TESTS: CATALOG LOADING (JSON FILES)
#
# These tests use temporary files (tmp_path),
# so the real data folder is never touched.
# ============================================================

import pytest

from storage import read_json_file, write_json_file


def test_load_good_file(products_file):
    products = read_json_file(products_file, {})

    assert len(products) == 2
    assert products["PR101"]["name"] == "Laptop"


def test_missing_file_gives_empty_data(tmp_path):
    products = read_json_file(tmp_path / "missing.json", {})

    assert products == {}


def test_damaged_file_is_rejected(tmp_path):
    path = tmp_path / "broken.json"

    path.write_text("{ not valid json", encoding="utf-8")

    with pytest.raises(ValueError):
        read_json_file(path, {})


def test_save_then_load(tmp_path, sample_product):
    path = tmp_path / "products.json"

    write_json_file(path, {"PR102": sample_product})

    loaded = read_json_file(path, {})

    assert loaded == {"PR102": sample_product}
