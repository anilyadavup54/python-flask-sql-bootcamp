# ============================================================
# STORAGE: SAVE AND LOAD DATA AS JSON FILES
#
# TOPICS:
# 1. JSON files
# 2. File paths with pathlib
# 3. Reading and writing files with "with"
# 4. Missing and damaged files
# ============================================================

# Built-in modules
import json
from pathlib import Path

# The shared data that other modules use
from data import inventory, order_history, draft_orders


# ------------------------------------------------------------
# FILE PATHS
# ------------------------------------------------------------

# The folder where this file is saved.
PROJECT_FOLDER = Path(__file__).parent

# The data folder and the two JSON files inside it.
DATA_FOLDER = PROJECT_FOLDER / "data"

PRODUCTS_FILE = DATA_FOLDER / "products.json"

ORDERS_FILE = DATA_FOLDER / "orders.json"

DRAFTS_FILE = DATA_FOLDER / "draft_orders.json"


# ------------------------------------------------------------
# READ A JSON FILE
# ------------------------------------------------------------

def read_json_file(path: Path, empty_value):
    """
    Read data from a JSON file.

    Missing file: return empty_value.
    Damaged file: raise ValueError, so the file is not overwritten.
    """

    # The file does not exist yet.
    if not path.exists():

        print(f"{path.name} not found. Starting with empty data.")

        return empty_value

    try:

        # "with" closes the file automatically.
        with open(path, "r", encoding="utf-8") as file:

            return json.load(file)

    except json.JSONDecodeError:

        # The file exists, but it is not valid JSON.
        raise ValueError(
            f"{path.name} contains invalid data. Please fix or restore it."
        )


# ------------------------------------------------------------
# WRITE A JSON FILE SAFELY
# ------------------------------------------------------------

def write_json_file(path: Path, data) -> None:
    """
    Save data to a JSON file safely.
    """

    # Create the data folder if it does not exist.
    path.parent.mkdir(exist_ok=True)

    # STEP 1: Write to a temporary file first.
    temp_path = path.with_suffix(".tmp")

    with open(temp_path, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)

    # STEP 2: Replace the real file only after writing finished.
    temp_path.replace(path)


# ------------------------------------------------------------
# LOAD ALL DATA
# ------------------------------------------------------------

def load_data() -> None:
    """
    Load products, orders, and draft orders from the JSON files.
    """

    # Read ALL files first.
    # If one file is damaged, nothing is changed.
    products = read_json_file(PRODUCTS_FILE, {})

    orders = read_json_file(ORDERS_FILE, [])

    drafts = read_json_file(DRAFTS_FILE, [])

    # Fill the shared inventory, order_history, and draft_orders.
    # We use clear() and update()/extend() instead of "=",
    # because other modules share these same objects.
    inventory.clear()

    inventory.update(products)

    order_history.clear()

    order_history.extend(orders)

    draft_orders.clear()

    draft_orders.extend(drafts)


# ------------------------------------------------------------
# SAVE ALL DATA
# ------------------------------------------------------------

def save_data() -> None:
    """
    Save products, orders, and draft orders to the JSON files.
    """

    write_json_file(PRODUCTS_FILE, inventory)

    write_json_file(ORDERS_FILE, order_history)

    write_json_file(DRAFTS_FILE, draft_orders)


# ------------------------------------------------------------
# RUN THIS FILE DIRECTLY TO TEST IT
# ------------------------------------------------------------

# This runs only with: python storage.py

if __name__ == "__main__":

    load_data()

    print("Products loaded:", len(inventory))

    print("Orders loaded:", len(order_history))

    print("Draft orders loaded:", len(draft_orders))
