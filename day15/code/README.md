# Inventory and Order Management System

A program that helps a small store keep track of its products, stock, and customer orders.

## Project Files

| File | What it contains |
|---|---|
| `main.py` | The starting file: shows the main menu |
| `data.py` | Shared inventory and order history (filled from the JSON files) |
| `validation.py` | Safe input functions and quantity checks |
| `products.py` | Display, search, add, update, and delete products |
| `orders.py` | Place, view, cancel, and return orders |
| `reports.py` | Sales report |
| `storage.py` | Save and load products and orders (JSON files) |
| `csv_files.py` | Import products and export the low-stock report (CSV files) |
| `money.py` | The `to_money` helper: exact money amounts with `Decimal` |
| `draft_orders.py` | Create draft orders with several products, dates, and totals |
| `order_item.py` | The `OrderItem` class: one product line in an order |
| `compare_order_item.py` | Compares `OrderItem.line_total()` with the earlier calculation |
| `summaries.py` | Save a readable order summary file |
| `calculation_checks.py` | Checks for money, quantities, totals, and saved prices |
| `data/products.json` | Practice product data |
| `data/orders.json` | Saved orders (starts empty) |
| `data/draft_orders.json` | Saved draft orders (starts empty) |
| `data/broken_products.json` | A damaged file, for practice |
| `data/products_import.csv` | Sample product details to import (has 2 invalid rows) |
| `data/bad_columns.csv` | A CSV file with a missing column, for practice |
| `data/low_stock_report.csv` | The exported low-stock report |
| `data/summaries/` | Saved order summary files (created when you save one) |
| `file_practice.py` | Tries a good, a missing, and a damaged file |
| `requirements.txt` | Packages the project needs |
| `pytest.ini` | pytest settings: where to find the code and the tests |
| `tests/conftest.py` | Shared test setup helpers (fixtures) |
| `tests/test_validation.py` | Tests for quantity checks |
| `tests/test_money.py` | Tests for price conversion |
| `tests/test_orders.py` | Tests for order totals and saved prices |
| `tests/test_storage.py` | Tests for loading and saving JSON files |
| `tests/test_summaries.py` | Tests for get_product and order summaries |

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Complete Workflow

1. **Load products:** start the program. Products, orders, and draft orders load from the `data` folder.
2. **Prepare an order:** choose **14. Create Draft Order** and add several products. Press Enter to finish.
3. **Save its summary:** choose **16. Save Order Summary** and enter the draft order ID (for example `D1001`).
   The summary is saved in `data/summaries/`.

## Menu

| Option | Action |
|---|---|
| 1 | Display All Products |
| 2 | Search Product |
| 3 | Add New Product |
| 4 | Update Product Details |
| 5 | Place Customer Order |
| 6 | View Order History |
| 7 | Cancel Customer Order |
| 8 | Return Ordered Product |
| 9 | Delete Product |
| 10 | Generate Sales Report |
| 11 | Add Stock |
| 12 | Import Products (CSV) |
| 13 | Export Low-Stock Report (CSV) |
| 14 | Create Draft Order |
| 15 | View Draft Orders |
| 16 | Save Order Summary |
| 17 | Exit |

## Run Tests

```bash
pip install -r requirements.txt
pytest -v
```
