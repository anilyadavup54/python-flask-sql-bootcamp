# ============================================================
# CSV FILES: IMPORT PRODUCTS AND EXPORT REPORTS
#
# TOPICS:
# 1. CSV files
# 2. DictReader and DictWriter
# 3. Checking column names and invalid rows
# 4. List comprehensions
# 5. Sorting by a chosen field
# ============================================================

# Built-in modules
import csv
from pathlib import Path

# Shared data and file paths from our own modules
from data import inventory
from storage import DATA_FOLDER


# ------------------------------------------------------------
# FILE PATHS AND SETTINGS
# ------------------------------------------------------------

IMPORT_FILE = DATA_FOLDER / "products_import.csv"

REPORT_FILE = DATA_FOLDER / "low_stock_report.csv"

# Products with stock at or below this number are "low stock".
LOW_STOCK_LIMIT = 10

# Columns that the import file must have.
REQUIRED_COLUMNS = ["code", "name", "price", "category"]


# ------------------------------------------------------------
# CHECK ONE ROW
# ------------------------------------------------------------

def check_row(row: dict) -> dict:
    """
    Check one row from the import file.
    Return clean product details, or raise ValueError.
    """

    code = row["code"].strip().upper()

    name = row["name"].strip()

    category = row["category"].strip() or "General"

    # Product code cannot be empty.
    if not code:

        raise ValueError("Product code cannot be empty.")

    # Product name cannot be empty.
    if not name:

        raise ValueError("Product name cannot be empty.")

    # In a CSV file, every value is text. Convert price to a number.
    try:

        price = float(row["price"])

    except ValueError:

        raise ValueError("Price must be a number.")

    # Price must be greater than zero.
    if price <= 0:

        raise ValueError("Price must be greater than zero.")

    return {
        "code": code,
        "name": name,
        "price": price,
        "category": category
    }


# ------------------------------------------------------------
# IMPORT PRODUCT DETAILS
# ------------------------------------------------------------

def import_products(path: Path = IMPORT_FILE) -> tuple:
    """
    Import product details from a CSV file.

    Existing product: update name, price, and category.
                      Stock is NOT changed.
    New product: add it with stock 0.

    Return (number of imported products, list of error messages).
    """

    if not path.exists():

        raise ValueError(f"{path.name} not found.")

    imported = 0

    errors = []

    with open(path, "r", encoding="utf-8", newline="") as file:

        # Read each row as a dictionary.
        reader = csv.DictReader(file)

        # STEP 1: Check column names. If one is missing, import nothing.
        for column in REQUIRED_COLUMNS:

            if reader.fieldnames is None or column not in reader.fieldnames:

                raise ValueError(f"Missing column: {column}")

        # STEP 2: Check and import each row.
        # Line 1 is the header, so the first product is on line 2.
        for line_number, row in enumerate(reader, start=2):

            try:

                details = check_row(row)

            except ValueError as error:

                # Skip this row and remember why.
                errors.append(f"Line {line_number}: {error}")

                continue

            code = details["code"]

            if code in inventory:

                # Existing product: update details only. Stock stays the same.
                product = inventory[code]

                product["name"] = details["name"]

                product["price"] = details["price"]

                product["category"] = details["category"]

            else:

                # New product: start with stock 0.
                # Use "Add Stock" when the goods arrive.
                inventory[code] = {
                    "name": details["name"],
                    "price": details["price"],
                    "stock": 0,
                    "category": details["category"]
                }

            imported += 1

    return imported, errors


def import_products_menu() -> None:
    """
    Import products and show a report.
    """

    print("\n========== IMPORT PRODUCTS ==========")

    print("Import file:", IMPORT_FILE.name)

    try:

        imported, errors = import_products()

        print(f"Imported {imported} product(s).")

        if errors:

            print(f"Skipped {len(errors)} invalid row(s):")

            for error in errors:

                print(" ", error)

    except ValueError as error:

        print("Import Failed:", error)


# ------------------------------------------------------------
# EXPORT LOW-STOCK REPORT
# ------------------------------------------------------------

def get_stock(product: dict) -> int:
    """
    Return the stock of a product. Used for sorting.
    """

    return product["stock"]


def export_low_stock_report(path: Path = REPORT_FILE) -> int:
    """
    Save low-stock products to a CSV file, lowest stock first.
    Return the number of products in the report.
    """

    # Build one row (dictionary) for each product.
    all_rows = []

    for code, product in inventory.items():

        all_rows.append({
            "code": code,
            "name": product["name"],
            "stock": product["stock"],
            "category": product["category"]
        })

    # Keep only low-stock products (list comprehension).
    low_stock = [row for row in all_rows if row["stock"] <= LOW_STOCK_LIMIT]

    # Sort by stock, lowest first.
    low_stock = sorted(low_stock, key=get_stock)

    # Write the rows to a CSV file.
    with open(path, "w", encoding="utf-8", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["code", "name", "stock", "category"]
        )

        writer.writeheader()

        writer.writerows(low_stock)

    return len(low_stock)


def export_report_menu() -> None:
    """
    Export the low-stock report and show where it was saved.
    """

    print("\n========== EXPORT LOW-STOCK REPORT ==========")

    count = export_low_stock_report()

    print(f"Low-stock report saved: {REPORT_FILE.name} ({count} product(s))")

    print(f"Low stock means {LOW_STOCK_LIMIT} units or fewer.")
