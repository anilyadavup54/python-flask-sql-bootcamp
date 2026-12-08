# ============================================================
# PRACTICE: GOOD, MISSING, AND DAMAGED FILES
#
# Run: python file_practice.py
# ============================================================

from storage import DATA_FOLDER, read_json_file


# 1. A good file
products = read_json_file(DATA_FOLDER / "products_import.csv", {})

print("Good file:", len(products), "products loaded")


# 2. A missing file
products = read_json_file(DATA_FOLDER / "missing.csv", {})

print("Missing file:", products)


# 3. A file with invalid data
try:

    products = read_json_file(DATA_FOLDER / "broken_products.csv", {})

except ValueError as error:

    print("Damaged file:", error)
