# ============================================================
# DAY 7: INVENTORY AND ORDER MANAGEMENT SYSTEM
#
# TOPICS:
# 1. Creating functions
# 2. Parameters and arguments
# 3. Return values
# 4. Positional arguments
# 5. Keyword arguments
# 6. Default arguments
# 7. Local variables
# 8. Print vs return
# 9. Docstrings
# 10. Type hints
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


# Store customer orders.

order_history = []

# Generate unique order numbers.

next_order_id = 1001


# ------------------------------------------------------------
# 2. FIND PRODUCT FUNCTION
# ------------------------------------------------------------

def find_product(product_code: str) -> dict | None:
    """
    Find a product using its product code.

    Return product details if found.
    Otherwise return None.
    """

    product_code = product_code.strip().upper()

    return inventory.get(product_code)


# ------------------------------------------------------------
# 3. DISPLAY ALL PRODUCTS
# ------------------------------------------------------------

def display_products() -> None:
    """
    Display all products with their details.
    """

    print("\n========== PRODUCT INVENTORY ==========")

    if not inventory:

        print("No products available.")

        return

    print(
        f"{'No.':<5}"
        f"{'Code':<10}"
        f"{'Product':<18}"
        f"{'Price':<12}"
        f"{'Stock':<10}"
        f"{'Category':<15}"
    )

    print("-" * 70)

    for number, (code, product) in enumerate(
        inventory.items(), start=1
    ):

        print(
            f"{number:<5}"
            f"{code:<10}"
            f"{product['name']:<18}"
            f"{product['price']:<12}"
            f"{product['stock']:<10}"
            f"{product['category']:<15}"
        )


# ------------------------------------------------------------
# 4. SEARCH PRODUCT
# ------------------------------------------------------------

def search_product() -> None:
    """
    Search for a product using its product code.
    """

    code = input("\nEnter Product Code: ").strip()

    product = find_product(code)

    if product is None:

        print("Product not found.")

        return

    print("\n========== PRODUCT DETAILS ==========")

    print("Product Name:", product["name"])

    print("Product Price:", product["price"])

    print("Available Stock:", product["stock"])

    print("Category:", product["category"])


# ------------------------------------------------------------
# 5. CALCULATE ORDER TOTAL
# ------------------------------------------------------------

def calculate_total(
    price: float,
    quantity: int,
    discount: float = 0
) -> float:
    """
    Calculate the final order amount.

    Discount is optional and defaults to zero.
    """

    subtotal = price * quantity

    discount_amount = subtotal * discount / 100

    final_total = subtotal - discount_amount

    return final_total


# ------------------------------------------------------------
# 6. ADD NEW PRODUCT
# ------------------------------------------------------------

def add_product(
    product_code: str,
    name: str,
    price: float,
    stock: int,
    category: str = "General"
) -> bool:
    """
    Add a new product to inventory.

    Return True if added successfully.
    Return False if product code already exists.
    """

    product_code = product_code.strip().upper()

    if product_code in inventory:

        return False

    inventory[product_code] = {

        "name": name,

        "price": price,

        "stock": stock,

        "category": category

    }

    return True


# ------------------------------------------------------------
# 7. UPDATE PRODUCT DETAILS
# ------------------------------------------------------------

def update_product(
    product_code: str,
    name: str,
    price: float,
    category: str
) -> bool:
    """
    Update the name, price and category of a product.

    Return True if updated.
    Return False if product does not exist.
    """

    product = find_product(product_code)

    if product is None:

        return False

    product["name"] = name

    product["price"] = price

    product["category"] = category

    return True


# ------------------------------------------------------------
# 8. CHECK ORDER QUANTITY
# ------------------------------------------------------------

def check_quantity(
    product: dict,
    quantity: int
) -> bool:
    """
    Check whether sufficient stock is available.

    Return True if quantity is available.
    Otherwise return False.
    """

    if quantity <= 0:

        return False

    if quantity > product["stock"]:

        return False

    return True


# ------------------------------------------------------------
# 9. PLACE CUSTOMER ORDER
# ------------------------------------------------------------

def place_order(
    product_code: str,
    quantity: int,
    discount: float = 0
) -> dict | None:
    """
    Place a customer order.

    Find product.
    Check quantity.
    Calculate total.
    Update stock.
    Save order information.

    Return order details if successful.
    Otherwise return None.
    """

    global next_order_id

    product = find_product(product_code)

    if product is None:

        return None

    if not check_quantity(product, quantity):

        return None

    if discount < 0 or discount > 100:

        return None

    # Calculate order amount.

    total = calculate_total(
        price=product["price"],
        quantity=quantity,
        discount=discount
    )

    # Create order information.

    order = {

        "order_id": next_order_id,

        "product_code": product_code.strip().upper(),

        "product_name": product["name"],

        "quantity": quantity,

        "unit_price": product["price"],

        "discount": discount,

        "total": total,

        "status": "Completed"

    }

    # Reduce stock.

    product["stock"] -= quantity

    # Save order.

    order_history.append(order)

    next_order_id += 1

    return order


# ------------------------------------------------------------
# 10. CANCEL CUSTOMER ORDER
# ------------------------------------------------------------

def cancel_order(order_id: int) -> bool:
    """
    Cancel a completed order.

    Restore the ordered quantity to inventory.

    Return True if cancelled.
    Return False if order is unavailable.
    """

    for order in order_history:

        if order["order_id"] == order_id:

            if order["status"] == "Cancelled":

                return False

            product = find_product(
                order["product_code"]
            )

            if product is not None:

                product["stock"] += order["quantity"]

            order["status"] = "Cancelled"

            return True

    return False


# ------------------------------------------------------------
# 11. GET ORDER HISTORY
# ------------------------------------------------------------

def get_order_history() -> list:
    """
    Return all customer orders.
    """

    return order_history


# ------------------------------------------------------------
# 12. MENU: ADD NEW PRODUCT
# ------------------------------------------------------------

def add_product_menu() -> None:
    """
    Collect product information and add a product.
    """

    print("\n========== ADD NEW PRODUCT ==========")

    code = input("Product Code: ").strip()

    name = input("Product Name: ").strip()

    price = float(input("Product Price: "))

    stock = int(input("Initial Stock: "))

    category = input("Category: ").strip()

    # Positional arguments.

    result = add_product(
        code,
        name,
        price,
        stock,
        category
    )

    if result:

        print("\nProduct added successfully!")

    else:

        print("\nProduct code already exists.")


# ------------------------------------------------------------
# 13. MENU: UPDATE PRODUCT
# ------------------------------------------------------------

def update_product_menu() -> None:
    """
    Collect updated product information.
    """

    print("\n========== UPDATE PRODUCT ==========")

    code = input("Product Code: ").strip()

    name = input("New Product Name: ").strip()

    price = float(input("New Price: "))

    category = input("New Category: ").strip()

    # Keyword arguments.

    result = update_product(
        product_code=code,
        name=name,
        price=price,
        category=category
    )

    if result:

        print("\nProduct updated successfully!")

    else:

        print("\nProduct not found.")


# ------------------------------------------------------------
# 14. MENU: PLACE ORDER
# ------------------------------------------------------------

def order_menu() -> None:
    """
    Take customer order information.
    """

    print("\n========== PLACE CUSTOMER ORDER ==========")

    code = input("Product Code: ").strip()

    quantity = int(input("Order Quantity: "))

    discount = float(
        input("Discount Percentage (0 if none): ")
    )

    order = place_order(
        product_code=code,
        quantity=quantity,
        discount=discount
    )

    if order is None:

        print("\nUnable to place order.")

        print("Check product, stock and discount.")

        return

    print("\n========== ORDER RECEIPT ==========")

    print("Order ID:", order["order_id"])

    print("Product:", order["product_name"])

    print("Quantity:", order["quantity"])

    print("Unit Price:", order["unit_price"])

    print("Discount:", order["discount"], "%")

    print("Final Amount: Rs", order["total"])

    print("\nOrder placed successfully!")


# ------------------------------------------------------------
# 15. MENU: VIEW ORDER HISTORY
# ------------------------------------------------------------

def order_history_menu() -> None:
    """
    Display all customer orders.
    """

    print("\n========== CUSTOMER ORDER HISTORY ==========")

    orders = get_order_history()

    if not orders:

        print("No orders available.")

        return

    for number, order in enumerate(orders, start=1):

        print("\nOrder Number:", number)

        print("Order ID:", order["order_id"])

        print("Product:", order["product_name"])

        print("Quantity:", order["quantity"])

        print("Total: Rs", order["total"])

        print("Status:", order["status"])


# ------------------------------------------------------------
# 16. MENU: CANCEL ORDER
# ------------------------------------------------------------

def cancel_order_menu() -> None:
    """
    Take an order ID and cancel that order.
    """

    print("\n========== CANCEL ORDER ==========")

    order_id = int(input("Enter Order ID: "))

    result = cancel_order(order_id)

    if result:

        print("\nOrder cancelled successfully.")

        print("Product stock has been restored.")

    else:

        print("\nUnable to cancel order.")

        print("Order not found or already cancelled.")


# ------------------------------------------------------------
# 17. MAIN MENU
# ------------------------------------------------------------

def main() -> None:
    """
    Run the inventory and order management application.
    """

    while True:

        print("\n====================================")

        print(" INVENTORY AND ORDER MANAGEMENT ")

        print("====================================")

        print("1. Display All Products")

        print("2. Search Product")

        print("3. Add New Product")

        print("4. Update Product Details")

        print("5. Place Customer Order")

        print("6. View Order History")

        print("7. Cancel Order")

        print("8. Exit")

        print("====================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            display_products()

        elif choice == "2":

            search_product()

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

            print("\nThank you for using the system!")

            break

        else:

            print("\nInvalid menu choice.")


# ------------------------------------------------------------
# 18. START APPLICATION
# ------------------------------------------------------------

if __name__ == "__main__":

    main()

