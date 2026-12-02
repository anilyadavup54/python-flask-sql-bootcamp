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

# Dictionary containing all products.
# Product code is the key; product details are stored inside.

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


# List to store all customer orders.
order_history = []

# Starting order ID. It increases after every successful order.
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

    # Remove extra spaces and convert code to uppercase.
    product_code = product_code.strip().upper()

    # .get() returns the product if found, otherwise None.
    return inventory.get(product_code)


# ------------------------------------------------------------
# 3. DISPLAY ALL PRODUCTS
# ------------------------------------------------------------

def display_products() -> None:
    """
    Display all products with their details.
    """

    print("\n========== PRODUCT INVENTORY ==========")

    # Check whether the inventory dictionary is empty.
    if not inventory:

        print("No products available.")

        return  # Stop the function if no products exist.

    # Display column headings.
    # < means left alignment.
    # Numbers represent the total width of each column.

    print(
        f"{'No.':<5}"
        f"{'Code':<10}"
        f"{'Product':<18}"
        f"{'Price':<12}"
        f"{'Stock':<10}"
        f"{'Category':<15}"
    )

    # Print a separator line containing 70 hyphens.
    print("-" * 70)

    # .items() gives both product code and product details.
    # enumerate() adds numbering, starting from 1.

    for number, (code, product) in enumerate(
        inventory.items(), start=1
    ):

        # Display product information in aligned columns.
        # Same formatting as the headings above.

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

    # Reuse find_product() instead of searching the dictionary again.
    product = find_product(code)

    # None means the product was not found.
    if product is None:

        print("Product not found.")

        return

    # Display product details if found.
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

    # Original amount before discount.
    subtotal = price * quantity

    # Calculate discount amount.
    discount_amount = subtotal * discount / 100

    # Subtract discount from subtotal.
    final_total = subtotal - discount_amount

    # Return the calculated amount to the calling function.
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

    # Prevent duplicate product codes.
    if product_code in inventory:

        return False

    # Add new product details to the inventory dictionary.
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

    # Reuse find_product() to get existing product details.
    product = find_product(product_code)

    if product is None:

        return False

    # Update existing dictionary values.
    # Stock remains unchanged.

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

    # Quantity must be greater than zero.
    if quantity <= 0:

        return False

    # Customer cannot order more than available stock.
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

    # global allows us to modify the variable outside this function.
    global next_order_id

    # Find the requested product.
    product = find_product(product_code)

    if product is None:

        return None

    # Check whether enough stock is available.
    # Reuse check_quantity() instead of repeating its logic.

    if not check_quantity(product, quantity):

        return None

    # Discount must be between 0 and 100.
    if discount < 0 or discount > 100:

        return None

    # Calculate order amount.
    # Keyword arguments specify which value goes to which parameter.

    total = calculate_total(
        price=product["price"],
        quantity=quantity,
        discount=discount
    )

    # Create a dictionary containing order information.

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

    # Reduce available stock after successful order.
    product["stock"] -= quantity

    # Add the order dictionary to the order history list.
    order_history.append(order)

    # Increase order ID for the next order.
    next_order_id += 1

    # Return the complete order dictionary.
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

    # Search through all previously placed orders.
    for order in order_history:

        # Find the order matching the given ID.
        if order["order_id"] == order_id:

            # Prevent cancelling the same order twice.
            if order["status"] == "Cancelled":

                return False

            # Find the product associated with this order.
            product = find_product(
                order["product_code"]
            )

            # Restore the previously ordered quantity.
            if product is not None:

                product["stock"] += order["quantity"]

            # Change order status to Cancelled.
            order["status"] = "Cancelled"

            return True

    # No matching order ID was found.
    return False


# ------------------------------------------------------------
# 11. GET ORDER HISTORY
# ------------------------------------------------------------

def get_order_history() -> list:
    """
    Return all customer orders.
    """

    # Return the complete order history list.
    return order_history


# ------------------------------------------------------------
# 12. MENU: ADD NEW PRODUCT
# ------------------------------------------------------------

def add_product_menu() -> None:
    """
    Collect product information and add a product.
    """

    print("\n========== ADD NEW PRODUCT ==========")

    # Collect information from the user.
    code = input("Product Code: ").strip()

    name = input("Product Name: ").strip()

    price = float(input("Product Price: "))

    stock = int(input("Initial Stock: "))

    category = input("Category: ").strip()

    # Positional arguments:
    # Values are passed according to parameter order.

    result = add_product(
        code,
        name,
        price,
        stock,
        category
    )

    # True means product was added successfully.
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

    # Keyword arguments:
    # Parameter names are explicitly mentioned.
    # Order of arguments does not matter.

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

    # Call place_order() to handle all order processing.
    # The returned dictionary is stored in order.

    order = place_order(
        product_code=code,
        quantity=quantity,
        discount=discount
    )

    # None means the order could not be placed.
    if order is None:

        print("\nUnable to place order.")

        print("Check product, stock and discount.")

        return

    # Display receipt using the returned order dictionary.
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

    # Get order history from the function.
    orders = get_order_history()

    if not orders:

        print("No orders available.")

        return

    # enumerate() adds order numbering starting from 1.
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

    # Call cancel_order() and store its True/False result.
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

    # Infinite loop keeps showing the menu until the user exits.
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

        # Call the corresponding function based on user choice.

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

            break  # Exit the while loop.

        else:

            print("\nInvalid menu choice.")


# ------------------------------------------------------------
# 18. START APPLICATION
# ------------------------------------------------------------

# This condition checks whether this file is being run directly.
# If yes, start the application by calling main().

if __name__ == "__main__":

    main()

