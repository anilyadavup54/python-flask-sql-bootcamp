# ============================================================
# DRAFT ORDERS: ORDERS THAT ARE NOT YET CONFIRMED
#
# TOPICS:
# 1. Dates and times with datetime
# 2. Exact money with Decimal (to_money helper)
# 3. Positive whole-number quantities
# 4. Saving each item's price when it is added
# ============================================================

# Built-in modules: dates and times, and exact decimal numbers
from datetime import datetime
from decimal import Decimal

# Our own modules
from data import draft_orders
from money import to_money
from products import find_product
from validation import check_order_quantity, get_integer


# ------------------------------------------------------------
# CREATE A DRAFT ORDER
# ------------------------------------------------------------

def create_draft_order() -> dict:
    """
    Create a new, empty draft order with the current date and time.
    """

    # Draft IDs start with "D" so they are different from confirmed order IDs.
    order_id = f"D{1001 + len(draft_orders)}"

    order = {

        "order_id": order_id,

        # Save the date and time, year first, so it sorts correctly.
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "status": "Draft",

        # A list of products in this order.
        "items": [],

        # Money is saved as text, because JSON cannot store Decimal.
        "total": "0.00"

    }

    draft_orders.append(order)

    return order


# ------------------------------------------------------------
# ADD A PRODUCT TO A DRAFT ORDER
# ------------------------------------------------------------

def add_item_to_draft(
    order: dict,
    code: str,
    quantity: int
) -> dict:
    """
    Add a product to a draft order.

    The product's price is COPIED into the order now,
    so later catalog price changes do not change this order.
    """

    # STEP 1: Find the product.
    product = find_product(code)

    if product is None:

        raise KeyError("Product not found.")

    # STEP 2: Check the quantity.
    check_order_quantity(quantity)

    # STEP 3: Copy the current price and calculate the line total.
    unit_price = to_money(product["price"])

    line_total = unit_price * quantity

    item = {

        "code": code.strip().upper(),

        "name": product["name"],

        # The saved price: it never changes after this.
        "unit_price": str(unit_price),

        "quantity": quantity,

        "line_total": str(line_total)

    }

    # STEP 4: Add the item and update the order total.
    order["items"].append(item)

    order["total"] = str(calculate_order_total(order))

    return item


# ------------------------------------------------------------
# CALCULATE THE ORDER TOTAL
# ------------------------------------------------------------

def calculate_order_total(order: dict) -> Decimal:
    """
    Add up the line totals of all items, using Decimal.
    """

    total = to_money(0)

    for item in order["items"]:

        # Turn the saved text back into an exact Decimal.
        total = total + to_money(item["line_total"])

    return total


# ------------------------------------------------------------
# MENUS
# ------------------------------------------------------------

def draft_order_menu() -> None:
    """
    Create a draft order and add several products to it.
    """

    print("\n========== CREATE DRAFT ORDER ==========")

    order = create_draft_order()

    # Show the date and time in a format that people read easily.
    created = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    print(f"Draft order {order['order_id']} created on {created}")

    print("Press Enter without a product code to finish.")

    while True:

        code = input("\nProduct Code: ").strip()

        # An empty product code means "finished".
        if code == "":

            break

        # Check the product first, before asking for the quantity.
        if find_product(code) is None:

            print("Error: Product not found.")

            continue

        try:

            quantity = get_integer("Quantity: ")

            item = add_item_to_draft(order, code, quantity)

            print(
                f"Added: {item['quantity']} x {item['name']} "
                f"@ Rs {item['unit_price']} = Rs {item['line_total']}"
            )

        except (ValueError, KeyError) as error:

            print("Error:", error)

    # Do not keep an empty draft.
    if not order["items"]:

        draft_orders.remove(order)

        print("\nNo products added. Draft order removed.")

        return

    print(f"\nOrder Total: Rs {order['total']}")

    print("Draft order saved.")


def view_draft_orders_menu() -> None:
    """
    Show all draft orders with their saved prices.
    """

    print("\n========== DRAFT ORDERS ==========")

    if not draft_orders:

        print("No draft orders.")

        return

    for order in draft_orders:

        print(f"\nOrder ID: {order['order_id']}")

        print("Created:", order["created_at"])

        print("Status:", order["status"])

        for item in order["items"]:

            print(
                f"  {item['quantity']} x {item['name']} "
                f"@ Rs {item['unit_price']} = Rs {item['line_total']}"
            )

        print(f"Total: Rs {order['total']}")
