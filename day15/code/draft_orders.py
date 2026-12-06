# ============================================================
# DRAFT ORDERS: ORDERS THAT ARE NOT YET CONFIRMED
#
# TOPICS:
# 1. Dates and times with datetime
# 2. Exact money with Decimal (to_money helper)
# 3. Positive whole-number quantities
# 4. Saving each item's price when it is added
#
# Day 13: each item is now created with the OrderItem class.
# ============================================================

# Built-in modules: dates and times, and exact decimal numbers
from datetime import datetime
from decimal import Decimal

# Our own modules
from data import draft_orders
from money import to_money
from order_item import OrderItem
from products import find_product, get_product
from validation import get_integer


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

    # STEP 1: Find the product (ValueError if it does not exist).
    product = get_product(code)

    # STEP 2: Create an OrderItem object.
    # The class checks the quantity and copies the current price.
    order_item = OrderItem(
        code,
        product["name"],
        product["price"],
        quantity
    )

    # STEP 3: Turn the object into a dictionary, ready to save in JSON.
    item = order_item.to_dict()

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
# FORMAT ONE ITEM AS TEXT
# ------------------------------------------------------------

def format_item(item: dict) -> str:
    """
    Return one order item as a line of text.
    Used by the menus and by the order summary file.
    """

    return (
        f"{item['quantity']} x {item['name']} "
        f"@ Rs {item['unit_price']} = Rs {item['line_total']}"
    )


# ------------------------------------------------------------
# FIND A DRAFT ORDER
# ------------------------------------------------------------

def get_draft_order(order_id: str) -> dict:
    """
    Return the draft order with this ID.
    Raise ValueError if it is not found.
    """

    order_id = order_id.strip().upper()

    for order in draft_orders:

        if order["order_id"] == order_id:

            return order

    raise ValueError("Draft order not found.")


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

            print("Added:", format_item(item))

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

            print(" ", format_item(item))

        print(f"Total: Rs {order['total']}")
