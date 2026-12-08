# ============================================================
# STORAGE: SAVE AND LOAD DATA
#
# TOPICS:
# 1. JSON files for orders
# 2. CSV files for products
# 3. File paths with pathlib
# 4. Reading and writing files with "with"
# 5. Missing and damaged files
# ============================================================

# Built-in modules
import csv
import json
from pathlib import Path

# The shared data that other modules use
from data import inventory, order_history


# ------------------------------------------------------------
# FILE PATHS
# ------------------------------------------------------------

# The folder where this file is saved.
PROJECT_FOLDER = Path(__file__).parent

# The data folder and storage files inside it.
DATA_FOLDER = PROJECT_FOLDER / "data"

PRODUCTS_FILE = DATA_FOLDER / "products.csv"

# ORDERS_FILE = DATA_FOLDER / "orders.json"

PRODUCT_COLUMNS = ["code", "name", "price", "stock", "category"]


# ------------------------------------------------------------
# READ A CSV FILE
# ------------------------------------------------------------

def read_csv_file(path: Path, empty_value):
    """
    Read a product CSV file.

    Missing file: return empty_value.
    Missing columns or invalid rows: raise ValueError.
    """

    if not path.exists():

        print(f"{path.name} not found. Starting with empty data.")

        return empty_value

    products = {}

    try:

        with open(path, "r", encoding="utf-8", newline="") as file:

            reader = csv.DictReader(file)

            if reader.fieldnames is None:

                raise ValueError(f"{path.name} contains no column names.")

            missing_columns = [
                column
                for column in PRODUCT_COLUMNS
                if column not in reader.fieldnames
            ]

            if missing_columns:

                raise ValueError(
                    f"{path.name} is missing columns: "
                    f"{', '.join(missing_columns)}"
                )

            for line_number, row in enumerate(reader, start=2):

                code = (row["code"] or "").strip().upper()

                name = (row["name"] or "").strip()

                category = (row["category"] or "").strip() or "General"

                if not code:

                    raise ValueError(
                        f"{path.name} line {line_number}: Product code cannot be empty."
                    )

                if not name:

                    raise ValueError(
                        f"{path.name} line {line_number}: Product name cannot be empty."
                    )

                try:

                    price = float(row["price"])

                    stock = int(row["stock"])

                except (TypeError, ValueError):

                    raise ValueError(
                        f"{path.name} line {line_number}: "
                        "Price must be a number and stock must be an integer."
                    )

                if price <= 0:

                    raise ValueError(
                        f"{path.name} line {line_number}: "
                        "Price must be greater than zero."
                    )

                if stock < 0:

                    raise ValueError(
                        f"{path.name} line {line_number}: "
                        "Stock cannot be negative."
                    )

                if code in products:

                    raise ValueError(
                        f"{path.name} line {line_number}: "
                        f"Duplicate product code: {code}"
                    )

                products[code] = {
                    "name": name,
                    "price": price,
                    "stock": stock,
                    "category": category
                }

    except csv.Error as error:

        raise ValueError(f"{path.name} contains invalid CSV data: {error}")

    return products


# ------------------------------------------------------------
# READ A JSON FILE
# ------------------------------------------------------------

# def read_json_file(path: Path, empty_value):
#     """
#     Read data from a JSON file.

#     Missing file: return empty_value.
#     Damaged file: raise ValueError, so the file is not overwritten.
#     """

#     # The file does not exist yet.
#     if not path.exists():

#         print(f"{path.name} not found. Starting with empty data.")

#         return empty_value

#     try:

#         # "with" closes the file automatically.
#         with open(path, "r", encoding="utf-8") as file:

#             return json.load(file)

#     except json.JSONDecodeError:

#         # The file exists, but it is not valid JSON.
#         raise ValueError(
#             f"{path.name} contains invalid data. Please fix or restore it."
#         )


# # ------------------------------------------------------------
# # WRITE A JSON FILE SAFELY
# # ------------------------------------------------------------

# def write_json_file(path: Path, data) -> None:
#     """
#     Save data to a JSON file safely.
#     """

#     # Create the data folder if it does not exist.
#     path.parent.mkdir(exist_ok=True)

#     # STEP 1: Write to a temporary file first.
#     temp_path = path.with_suffix(".tmp")

#     with open(temp_path, "w", encoding="utf-8") as file:

#         json.dump(data, file, indent=4)

#     # STEP 2: Replace the real file only after writing finished.
#     temp_path.replace(path)


# ------------------------------------------------------------
# WRITE A CSV FILE SAFELY
# ------------------------------------------------------------

def write_csv_file(path: Path, data: dict) -> None:
    """
    Save product inventory to a CSV file safely.
    """

    path.parent.mkdir(exist_ok=True)

    temp_path = path.with_suffix(".tmp")

    with open(temp_path, "w", encoding="utf-8", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=PRODUCT_COLUMNS)

        writer.writeheader()

        for code, product in data.items():

            writer.writerow({
                "code": code,
                "name": product["name"],
                "price": product["price"],
                "stock": product["stock"],
                "category": product["category"]
            })

    temp_path.replace(path)


# ------------------------------------------------------------
# LOAD ALL DATA
# ------------------------------------------------------------

def load_data() -> None:
    """
    Load products and orders from the JSON files.
    """

    # Read BOTH files first.
    # If one file is damaged, nothing is changed.
    products = read_csv_file(PRODUCTS_FILE, {})

    # orders = read_json_file(ORDERS_FILE, [])

    # Fill the shared inventory and order_history.
    # We use clear() and update()/extend() instead of "=",
    # because other modules share these same objects.
    inventory.clear()

    inventory.update(products)

    order_history.clear()

    order_history.extend(orders)


# ------------------------------------------------------------
# SAVE ALL DATA
# ------------------------------------------------------------

def save_data() -> None:
    """
    Save products and orders to the JSON files.
    """

    write_csv_file(PRODUCTS_FILE, inventory)

    # write_json_file(ORDERS_FILE, order_history)


# ------------------------------------------------------------
# RUN THIS FILE DIRECTLY TO TEST IT
# ------------------------------------------------------------

# This runs only with: python storage.py

if __name__ == "__main__":

    load_data()

    print("Products loaded:", len(inventory))

    print("Orders loaded:", len(order_history))
