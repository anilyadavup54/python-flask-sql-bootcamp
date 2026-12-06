# ============================================================
# ORDERS: PLACE, VIEW, CANCEL, RETURN
# ============================================================

# Import a built-in Python module to record the order date.
from datetime import date

# Import data and functions from our own modules.
from data import order_history
from products import find_product
from validation import check_quantity, get_discount, get_positive_integer


# ------------------------------------------------------------
# CALCULATE ORDER TOTAL
# ------------------------------------------------------------

def calculate_total(
    price: float,
    quantity: int,
    discount: float = 0
) -> float:
    """
    Calculate the final order amount.
    """

    # Calculate original amount.
    subtotal = price * quantity

    # Calculate discount amount.
    discount_amount = subtotal * discount / 100

    # Subtract discount from subtotal.
    total = subtotal - discount_amount

    return total


# ------------------------------------------------------------
# PLACE CUSTOMER ORDER
# ------------------------------------------------------------

def place_order(
    code: str,
    quantity: int,
    discount: float = 0
) -> dict:
    """
    Validate and place a customer order.

    Stock changes only after all validations pass.
    """

    code = code.strip().upper()

    # STEP 1: Find the product.

    product = find_product(code)

    if product is None:

        # KeyError means the requested product does not exist.
        raise KeyError("Product not found.")

    # STEP 2: Check whether enough stock is available.

    check_quantity(product, quantity)

    # STEP 3: Validate the discount.

    if discount < 0 or discount > 100:

        raise ValueError(
            "Discount must be between 0 and 100."
        )

    # STEP 4: Calculate the final order amount.

    total = calculate_total(
        price=product["price"],
        quantity=quantity,
        discount=discount
    )

    # STEP 5: Create a new order ID.
    # Orders are never removed from the history (cancelled orders stay),
    # so the next ID is 1001 + the number of orders.
    # This keeps working after the program restarts.

    order_id = 1001 + len(order_history)

    # STEP 6: Create an order dictionary.

    order = {

        "order_id": order_id,

        # Today's date from the built-in datetime module.
        "order_date": str(date.today()),

        "product_code": code,

        "product_name": product["name"],

        "quantity": quantity,

        "returned_quantity": 0,

        "unit_price": product["price"],

        "discount": discount,

        "total": total,

        "status": "Completed"

    }

    # STEP 7: Reduce stock after all validations pass.

    product["stock"] -= quantity

    # STEP 8: Save order in the order history list.

    order_history.append(order)

    # Return order details to the calling function.
    return order


def order_menu() -> None:
    """
    Collect customer order information.
    """

    print("\n========== PLACE CUSTOMER ORDER ==========")

    try:

        code = input("Product Code: ").strip()

        # Get a valid positive quantity.
        quantity = get_positive_integer(
            "Order Quantity: "
        )

        # Get a valid discount between 0 and 100.
        discount = get_discount(
            "Discount Percentage: "
        )

        # Call place_order() to process the order.
        order = place_order(
            code,
            quantity,
            discount
        )

        # Display receipt using the returned order dictionary.
        print("\n========== ORDER RECEIPT ==========")

        print("Order ID:", order["order_id"])

        print("Date:", order["order_date"])

        print("Product:", order["product_name"])

        print("Quantity:", order["quantity"])

        print("Discount:", order["discount"], "%")

        print("Total: Rs", order["total"])

        print("\nOrder placed successfully!")

    except (ValueError, KeyError) as error:

        # Display the reason if the order fails.
        print("\nOrder Failed:", error)


# ------------------------------------------------------------
# VIEW ORDER HISTORY
# ------------------------------------------------------------

def order_history_menu() -> None:
    """
    Display all customer orders.
    """

    print("\n========== ORDER HISTORY ==========")

    # Check whether any orders exist.
    if not order_history:

        print("No orders available.")

        return

    # Display each order with numbering.
    for number, order in enumerate(
        order_history, start=1
    ):

        print(f"\nOrder Number: {number}")

        print("Order ID:", order["order_id"])

        print("Date:", order["order_date"])

        print("Product:", order["product_name"])

        print("Quantity:", order["quantity"])

        print("Returned:", order["returned_quantity"])

        print("Total: Rs", order["total"])

        print("Status:", order["status"])


# ------------------------------------------------------------
# CANCEL CUSTOMER ORDER
# ------------------------------------------------------------

def cancel_order(order_id: int) -> bool:
    """
    Cancel an order and restore its remaining quantity.
    """

    # Search for the order using its ID.
    for order in order_history:

        if order["order_id"] == order_id:

            # Only completed orders can be cancelled.
            if order["status"] != "Completed":

                raise ValueError(
                    "Only completed orders can be cancelled."
                )

            # Find the product related to this order.
            product = find_product(
                order["product_code"]
            )

            if product is None:

                raise KeyError("Product no longer exists.")

            # Calculate quantity not already returned.
            remaining_quantity = (
                order["quantity"] -
                order["returned_quantity"]
            )

            # Restore only the remaining quantity to stock.
            product["stock"] += remaining_quantity

            # Change order status.
            order["status"] = "Cancelled"

            return True

    # Raise KeyError if no matching order is found.
    raise KeyError("Order ID not found.")


def cancel_order_menu() -> None:
    """
    Collect order ID and cancel the order.
    """

    print("\n========== CANCEL ORDER ==========")

    try:

        order_id = get_positive_integer(
            "Enter Order ID: "
        )

        # Call cancel_order() to cancel and restore stock.
        cancel_order(order_id)

        print("Order cancelled successfully!")

        print("Remaining product quantity restored.")

    except (ValueError, KeyError) as error:

        print("Error:", error)


# ------------------------------------------------------------
# RETURN ORDERED PRODUCT
# ------------------------------------------------------------

def return_product(
    order_id: int,
    quantity: int
) -> int:
    """
    Return products from a completed order.

    Restore stock only after successful validation.

    Return the remaining returnable quantity.
    """

    # Return quantity must be positive.
    if quantity <= 0:

        raise ValueError(
            "Return quantity must be greater than zero."
        )

    # Search for the order using its ID.
    for order in order_history:

        if order["order_id"] == order_id:

            # Cancelled orders cannot be returned.
            if order["status"] != "Completed":

                raise ValueError(
                    "Cancelled orders cannot be returned."
                )

            # Calculate how many units can still be returned.
            remaining = (
                order["quantity"] -
                order["returned_quantity"]
            )

            # Prevent returning more than the ordered quantity.
            if quantity > remaining:

                raise ValueError(
                    f"Only {remaining} units can be returned."
                )

            # Find the product in inventory.
            product = find_product(
                order["product_code"]
            )

            if product is None:

                raise KeyError("Product not found.")

            # Update stock after all checks pass.
            product["stock"] += quantity

            # Keep track of the total returned quantity.
            order["returned_quantity"] += quantity

            # Mark order as Returned if all units are returned.
            if order["returned_quantity"] == order["quantity"]:

                order["status"] = "Returned"

            # Return the remaining returnable quantity.
            return (
                order["quantity"] -
                order["returned_quantity"]
            )

    raise KeyError("Order ID not found.")


def return_product_menu() -> None:
    """
    Collect return information.
    """

    print("\n========== RETURN ORDERED PRODUCT ==========")

    try:

        order_id = get_positive_integer(
            "Enter Order ID: "
        )

        quantity = get_positive_integer(
            "Enter Return Quantity: "
        )

        # Process the return and get remaining quantity.
        remaining = return_product(
            order_id,
            quantity
        )

        print("\nProduct returned successfully!")

        print("Remaining Returnable Quantity:", remaining)

    except (ValueError, KeyError) as error:

        print("\nReturn Failed:", error)
