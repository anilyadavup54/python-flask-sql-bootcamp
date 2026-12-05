# ============================================================
# CALCULATION CHECKS
#
# Run: python calculation_checks.py
#
# 1. float vs Decimal
# 2. The to_money helper
# 3. Positive whole-number quantities
# 4. Order total with several products
# 5. Changing a catalog price does not change a saved order price
#
# This file uses its own practice data,
# so it does not change the real data files.
# ============================================================

from decimal import Decimal

from data import inventory
from draft_orders import add_item_to_draft, create_draft_order
from money import to_money
from validation import check_order_quantity


# ------------------------------------------------------------
# 1. FLOAT VS DECIMAL
# ------------------------------------------------------------

print("========== 1. FLOAT VS DECIMAL ==========")

print("float:  ", 0.1 + 0.2)

print("Decimal:", Decimal("0.1") + Decimal("0.2"))

print("float:  ", 1.10 * 3)

print("Decimal:", Decimal("1.10") * 3)


# ------------------------------------------------------------
# 2. THE TO_MONEY HELPER
# ------------------------------------------------------------

print("\n========== 2. TO_MONEY HELPER ==========")

print('to_money("499.99") =', to_money("499.99"))

print("to_money(500)      =", to_money(500))

print('to_money("12.345") =', to_money("12.345"))


# ------------------------------------------------------------
# 3. POSITIVE WHOLE-NUMBER QUANTITIES
# ------------------------------------------------------------

print("\n========== 3. QUANTITY CHECKS ==========")

for quantity in [3, 0, -2]:

    try:

        check_order_quantity(quantity)

        print(quantity, "-> valid")

    except ValueError as error:

        print(quantity, "->", error)

for text in ["2.5", "abc"]:

    try:

        int(text)

    except ValueError:

        print(text, "-> rejected by int()")


# ------------------------------------------------------------
# 4. ORDER TOTAL WITH SEVERAL PRODUCTS
# ------------------------------------------------------------

print("\n========== 4. ORDER TOTAL ==========")

# Practice products (only in memory, not saved to the files).
inventory["PR102"] = {"name": "Mouse", "price": 500, "stock": 50, "category": "Accessories"}

inventory["PR105"] = {"name": "USB Cable", "price": 200, "stock": 20, "category": "Accessories"}

order = create_draft_order()

add_item_to_draft(order, "PR102", 2)

add_item_to_draft(order, "PR105", 3)

for item in order["items"]:

    print(f"{item['quantity']} x {item['name']} @ Rs {item['unit_price']} = Rs {item['line_total']}")

print("Order Total: Rs", order["total"])

print("Correct total (1600.00)?", order["total"] == "1600.00")


# ------------------------------------------------------------
# 5. SAVED PRICE DOES NOT CHANGE
# ------------------------------------------------------------

print("\n========== 5. SAVED PRICE CHECK ==========")

# The store raises the price of Mouse in the catalog.
inventory["PR102"]["price"] = 550

print("Catalog price of Mouse now: Rs", to_money(inventory["PR102"]["price"]))

print("Price saved in the order:   Rs", order["items"][0]["unit_price"])

print("Order total is still:       Rs", order["total"])

print("Saved price unchanged?", order["items"][0]["unit_price"] == "500.00")
