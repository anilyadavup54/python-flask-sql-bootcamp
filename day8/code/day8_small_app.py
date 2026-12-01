# ============================================================
# DAY 8: INVENTORY AND ORDER MANAGEMENT SYSTEM
#
# TOPICS:
# 1. Error messages and traceback
# 2. try and except
# 3. ValueError
# 4. KeyError
# 5. raise
# 6. Input validation
# 7. Debugging
# 8. Breakpoints
# ============================================================


# ------------------------------------------------------------
# 1. PRODUCT DATABASE
# ------------------------------------------------------------

inventory = {

    "PR101": {
        "name": "Laptop",
        "price": 55000,
        "stock": 10,
        "category": "Electronics"
    },

    "PR102": {
        "name": "Mouse",
        "price": 500,
        "stock": 50,
        "category": "Accessories"
    },

    "PR103": {
        "name": "Keyboard",
        "price": 1200,
        "stock": 30,
        "category": "Accessories"
    },

    "PR104": {
        "name": "Monitor",
        "price": 12000,
        "stock": 15,
        "category": "Electronics"
    },

    "PR105": {
        "name": "USB Cable",
        "price": 200,
        "stock": 20,
        "category": "Accessories"
    }

}


# ------------------------------------------------------------
# 2. ORDER DATABASE
# ------------------------------------------------------------

order_history = []

next_order_id = 1001


# ------------------------------------------------------------
# 3. SAFE INPUT FUNCTIONS
# ------------------------------------------------------------

def get_integer(message: str) -> int:
    """
    Get a valid whole number from the user.
    Handle ValueError if input is not an integer.
    """

    while True:

        try:

            value = int(input(message))

            return value

        except ValueError:

            print("Error: Please enter a valid whole number.")


def get_positive_integer(message: str) -> int:
    """
    Get a positive integer.
    Reject zero and negative numbers.
    """

    while True:

        try:

            value = get_integer(message)

            if value <= 0:

                raise ValueError(
                    "Value must be greater than zero."
                )

            return value

        except ValueError as error:

            print("Error:", error)


def get_positive_float(message: str) -> float:
    """
    Get a positive decimal or whole number.
    """

    while True:

        try:

            value = float(input(message))

            if value <= 0:

                raise ValueError(
                    "Price must be greater than zero."
                )

            return value

        except ValueError as error:

            print("Error:", error)


def get_discount(message: str) -> float:
    """
    Accept a discount between 0 and 100.
    """

    while True:

        try:

            value = float(input(message))

            if value < 0 or value > 100:

                raise ValueError(
                    "Discount must be between 0 and 100."
                )

            return value

        except ValueError as error:

            print("Error:", error)


# ------------------------------------------------------------
# 4. FIND PRODUCT
# ------------------------------------------------------------

def find_product(product_code: str) -> dict | None:
    """
    Find a product using its product code.
    Return None if the product does not exist.
    """

    product_code = product_code.strip().upper()

    return inventory.get(product_code)


# ------------------------------------------------------------
# 5. DISPLAY ALL PRODUCTS
# ------------------------------------------------------------

def display_products() -> None:
    """
    Display all products in inventory.
    """

    print("\n========== PRODUCT INVENTORY ==========")

    if not inventory:

        print("No products available.")

        return

    for number, (code, product) in enumerate(
        inventory.items(), start=1
    ):

        print(
            f"{number}. {code} | "
            f"{product['name']} | "
            f"Rs {product['price']} | "
            f"Stock: {product['stock']} | "
            f"{product['category']}"
        )


# ------------------------------------------------------------
# 6. SEARCH PRODUCT
# ------------------------------------------------------------

def search_product_menu() -> None:
    """
    Search for a product using its code.
    """

    print("\n========== SEARCH PRODUCT ==========")

    code = input("Enter Product Code: ").strip()

    product = find_product(code)

    if product is None:

        print("Error: Product not found.")

        return

    print("\nProduct Found!")

    print("Name:", product["name"])

    print("Price:", product["price"])

    print("Stock:", product["stock"])

    print("Category:", product["category"])


# ------------------------------------------------------------
# 7. ADD NEW PRODUCT
# ------------------------------------------------------------

def add_product(
    code: str,
    name: str,
    price: float,
    stock: int,
    category: str = "General"
) -> bool:
    """
    Add a new product after validating its information.
    """

    code = code.strip().upper()

    if not code:

        raise ValueError("Product code cannot be empty.")

    if not name.strip():

        raise ValueError("Product name cannot be empty.")

    if code in inventory:

        raise ValueError("Product code already exists.")

    if price <= 0:

        raise ValueError("Price must be greater than zero.")

    if stock < 0:

        raise ValueError("Stock cannot be negative.")

    inventory[code] = {

        "name": name.strip(),

        "price": price,

        "stock": stock,

        "category": category.strip() or "General"

    }

    return True


def add_product_menu() -> None:
    """
    Collect product information and add a new product.
    """

    print("\n========== ADD NEW PRODUCT ==========")

    try:

        code = input("Product Code: ").strip()

        name = input("Product Name: ").strip()

        price = get_positive_float("Product Price: ")

        stock = get_integer("Initial Stock: ")

        category = input("Category: ").strip()

        result = add_product(
            code,
            name,
            price,
            stock,
            category
        )

        if result:

            print("Product added successfully!")

    except ValueError as error:

        print("Error:", error)


# ------------------------------------------------------------
# 8. UPDATE PRODUCT DETAILS
# ------------------------------------------------------------

def update_product(
    code: str,
    name: str,
    price: float,
    category: str
) -> bool:
    """
    Update an existing product.
    """

    product = find_product(code)

    if product is None:

        raise KeyError("Product does not exist.")

    if not name.strip():

        raise ValueError("Product name cannot be empty.")

    if price <= 0:

        raise ValueError("Price must be greater than zero.")

    product["name"] = name.strip()

    product["price"] = price

    product["category"] = category.strip()

    return True


def update_product_menu() -> None:
    """
    Collect updated product information.
    """

    print("\n========== UPDATE PRODUCT ==========")

    try:

        code = input("Product Code: ").strip()

        name = input("New Product Name: ").strip()

        price = get_positive_float("New Price: ")

        category = input("New Category: ").strip()

        update_product(
            code,
            name,
            price,
            category
        )

        print("Product updated successfully!")

    except (ValueError, KeyError) as error:

        print("Error:", error)


# ------------------------------------------------------------
# 9. CHECK ORDER QUANTITY
# ------------------------------------------------------------

def check_quantity(
    product: dict,
    quantity: int
) -> None:
    """
    Validate order quantity.
    Raise ValueError if quantity is invalid.
    """

    if quantity <= 0:

        raise ValueError(
            "Order quantity must be greater than zero."
        )

    if quantity > product["stock"]:

        raise ValueError(
            f"Only {product['stock']} units are available."
        )


# ------------------------------------------------------------
# 10. CALCULATE ORDER TOTAL
# ------------------------------------------------------------

def calculate_total(
    price: float,
    quantity: int,
    discount: float = 0
) -> float:
    """
    Calculate the final order amount.
    """

    subtotal = price * quantity

    discount_amount = subtotal * discount / 100

    total = subtotal - discount_amount

    return total


# ------------------------------------------------------------
# 11. PLACE CUSTOMER ORDER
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

    global next_order_id

    code = code.strip().upper()

    # STEP 1: Check product.

    product = find_product(code)

    if product is None:

        raise KeyError("Product not found.")

    # STEP 2: Validate quantity.

    check_quantity(product, quantity)

    # STEP 3: Validate discount.

    if discount < 0 or discount > 100:

        raise ValueError(
            "Discount must be between 0 and 100."
        )

    # STEP 4: Calculate total.

    total = calculate_total(
        price=product["price"],
        quantity=quantity,
        discount=discount
    )

    # STEP 5: Create order.

    order = {

        "order_id": next_order_id,

        "product_code": code,

        "product_name": product["name"],

        "quantity": quantity,

        "returned_quantity": 0,

        "unit_price": product["price"],

        "discount": discount,

        "total": total,

        "status": "Completed"

    }

    # STEP 6: Update stock only after validation.

    product["stock"] -= quantity

    # STEP 7: Save order.

    order_history.append(order)

    next_order_id += 1

    return order


def order_menu() -> None:
    """
    Collect customer order information.
    """

    print("\n========== PLACE CUSTOMER ORDER ==========")

    try:

        code = input("Product Code: ").strip()

        quantity = get_positive_integer(
            "Order Quantity: "
        )

        discount = get_discount(
            "Discount Percentage: "
        )

        order = place_order(
            code,
            quantity,
            discount
        )

        print("\n========== ORDER RECEIPT ==========")

        print("Order ID:", order["order_id"])

        print("Product:", order["product_name"])

        print("Quantity:", order["quantity"])

        print("Discount:", order["discount"], "%")

        print("Total: Rs", order["total"])

        print("\nOrder placed successfully!")

    except (ValueError, KeyError) as error:

        print("\nOrder Failed:", error)


# ------------------------------------------------------------
# 12. VIEW ORDER HISTORY
# ------------------------------------------------------------

def order_history_menu() -> None:
    """
    Display all customer orders.
    """

    print("\n========== ORDER HISTORY ==========")

    if not order_history:

        print("No orders available.")

        return

    for number, order in enumerate(
        order_history, start=1
    ):

        print(f"\nOrder Number: {number}")

        print("Order ID:", order["order_id"])

        print("Product:", order["product_name"])

        print("Quantity:", order["quantity"])

        print("Returned:", order["returned_quantity"])

        print("Total: Rs", order["total"])

        print("Status:", order["status"])


# ------------------------------------------------------------
# 13. CANCEL CUSTOMER ORDER
# ------------------------------------------------------------

def cancel_order(order_id: int) -> bool:
    """
    Cancel an order and restore its remaining quantity.
    """

    for order in order_history:

        if order["order_id"] == order_id:

            if order["status"] != "Completed":

                raise ValueError(
                    "Only completed orders can be cancelled."
                )

            product = find_product(
                order["product_code"]
            )

            if product is None:

                raise KeyError("Product no longer exists.")

            remaining_quantity = (
                order["quantity"] -
                order["returned_quantity"]
            )

            # Restore only the quantity not already returned.

            product["stock"] += remaining_quantity

            order["status"] = "Cancelled"

            return True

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

        cancel_order(order_id)

        print("Order cancelled successfully!")

        print("Remaining product quantity restored.")

    except (ValueError, KeyError) as error:

        print("Error:", error)


# ------------------------------------------------------------
# 14. RETURN ORDERED PRODUCT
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

    if quantity <= 0:

        raise ValueError(
            "Return quantity must be greater than zero."
        )

    for order in order_history:

        if order["order_id"] == order_id:

            if order["status"] != "Completed":

                raise ValueError(
                    "Cancelled orders cannot be returned."
                )

            remaining = (
                order["quantity"] -
                order["returned_quantity"]
            )

            if quantity > remaining:

                raise ValueError(
                    f"Only {remaining} units can be returned."
                )

            product = find_product(
                order["product_code"]
            )

            if product is None:

                raise KeyError("Product not found.")

            # Update stock after all checks.

            product["stock"] += quantity

            order["returned_quantity"] += quantity

            if order["returned_quantity"] == order["quantity"]:

                order["status"] = "Returned"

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

        remaining = return_product(
            order_id,
            quantity
        )

        print("\nProduct returned successfully!")

        print("Remaining Returnable Quantity:", remaining)

    except (ValueError, KeyError) as error:

        print("\nReturn Failed:", error)


# ------------------------------------------------------------
# 15. DELETE PRODUCT
# ------------------------------------------------------------

def delete_product(code: str) -> bool:
    """
    Delete a product if it has no outstanding orders.
    """

    code = code.strip().upper()

    if code not in inventory:

        raise KeyError("Product not found.")

    # Prevent deletion if an active order still exists.

    for order in order_history:

        if (
            order["product_code"] == code
            and order["status"] == "Completed"
        ):

            raise ValueError(
                "Cannot delete a product with active orders."
            )

    del inventory[code]

    return True


def delete_product_menu() -> None:
    """
    Collect product code and delete product.
    """

    print("\n========== DELETE PRODUCT ==========")

    try:

        code = input("Enter Product Code: ").strip()

        confirmation = input(
            "Are you sure you want to delete? (yes/no): "
        ).strip().lower()

        if confirmation != "yes":

            print("Deletion cancelled.")

            return

        delete_product(code)

        print("Product deleted successfully!")

    except (ValueError, KeyError) as error:

        print("Error:", error)


# ------------------------------------------------------------
# 16. GENERATE SALES REPORT
# ------------------------------------------------------------

def generate_sales_report() -> dict:
    """
    Calculate sales statistics from completed orders.
    """

    completed_orders = 0

    cancelled_orders = 0

    returned_orders = 0

    total_items_sold = 0

    total_revenue = 0

    for order in order_history:

        if order["status"] == "Completed":

            completed_orders += 1

            total_items_sold += (
                order["quantity"] -
                order["returned_quantity"]
            )

            total_revenue += (
                order["total"] *
                (
                    order["quantity"] -
                    order["returned_quantity"]
                ) /
                order["quantity"]
            )

        elif order["status"] == "Cancelled":

            cancelled_orders += 1

        elif order["status"] == "Returned":

            returned_orders += 1

    return {

        "total_orders": len(order_history),

        "completed_orders": completed_orders,

        "cancelled_orders": cancelled_orders,

        "returned_orders": returned_orders,

        "total_items_sold": total_items_sold,

        "total_revenue": total_revenue

    }


def sales_report_menu() -> None:
    """
    Display sales report.
    """

    print("\n========== SALES REPORT ==========")

    report = generate_sales_report()

    print("Total Orders:", report["total_orders"])

    print("Completed Orders:", report["completed_orders"])

    print("Cancelled Orders:", report["cancelled_orders"])

    print("Fully Returned Orders:", report["returned_orders"])

    print("Total Items Sold:", report["total_items_sold"])

    print(
        "Total Revenue: Rs",
        round(report["total_revenue"], 2)
    )


# ------------------------------------------------------------
# 17. MAIN MENU
# ------------------------------------------------------------

def main() -> None:
    """
    Run the inventory and order management system.
    """

    while True:

        print("\n==========================================")

        print(" INVENTORY AND ORDER MANAGEMENT SYSTEM ")

        print("==========================================")

        print("1. Display All Products")

        print("2. Search Product")

        print("3. Add New Product")

        print("4. Update Product Details")

        print("5. Place Customer Order")

        print("6. View Order History")

        print("7. Cancel Customer Order")

        print("8. Return Ordered Product")

        print("9. Delete Product")

        print("10. Generate Sales Report")

        print("11. Exit")

        print("==========================================")

        try:

            choice = input(
                "Enter your choice: "
            ).strip()

            if choice == "1":

                display_products()

            elif choice == "2":

                search_product_menu()

            elif choice == "3":

                add_product_menu()

            elif choice == "4":

                update_product_menu()

            elif choice == "5":

                order_menu()

            elif choice == "6":

                order_history_menu()

            elif choice == "7":

                cancel_order_menu()

            elif choice == "8":

                return_product_menu()

            elif choice == "9":

                delete_product_menu()

            elif choice == "10":

                sales_report_menu()

            elif choice == "11":

                print("\nThank you for using the system!")

                break

            else:

                print("\nInvalid menu choice.")

        except Exception as error:

            # Unexpected errors are displayed rather than
            # silently ignored. Investigate these during debugging.

            print("\nUnexpected application error:", error)


# ------------------------------------------------------------
# 18. START APPLICATION
# ------------------------------------------------------------

if __name__ == "__main__":

    main()

