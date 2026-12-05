# ============================================================
# PRODUCTS: FIND, DISPLAY, ADD, UPDATE, DELETE
# ============================================================

# Import data from our own module.
from data import inventory, order_history

# Import safe input functions from our own module.
from validation import get_integer, get_positive_float, get_positive_integer


# ------------------------------------------------------------
# FIND PRODUCT
# ------------------------------------------------------------

def find_product(product_code: str) -> dict | None:
    """
    Find a product using its product code.
    Return None if the product does not exist.
    """

    # Remove extra spaces and convert code to uppercase.
    product_code = product_code.strip().upper()

    # .get() returns product details or None if not found.
    return inventory.get(product_code)


# ------------------------------------------------------------
# DISPLAY ALL PRODUCTS
# ------------------------------------------------------------

def display_products() -> None:
    """
    Display all products in inventory.
    """

    print("\n========== PRODUCT INVENTORY ==========")

    # Check whether inventory is empty.
    if not inventory:

        print("No products available.")

        return

    # Display products one by one with numbering.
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
# SEARCH PRODUCT
# ------------------------------------------------------------

def search_product_menu() -> None:
    """
    Search for a product using its code.
    """

    print("\n========== SEARCH PRODUCT ==========")

    code = input("Enter Product Code: ").strip()

    # Reuse find_product() to search the inventory.
    product = find_product(code)

    if product is None:

        print("Error: Product not found.")

        return

    # Display details if the product exists.
    print("\nProduct Found!")

    print("Name:", product["name"])

    print("Price:", product["price"])

    print("Stock:", product["stock"])

    print("Category:", product["category"])


# ------------------------------------------------------------
# ADD NEW PRODUCT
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

    # Product code cannot be empty.
    if not code:

        raise ValueError("Product code cannot be empty.")

    # Product name cannot be empty.
    if not name.strip():

        raise ValueError("Product name cannot be empty.")

    # Prevent duplicate product codes.
    if code in inventory:

        raise ValueError("Product code already exists.")

    # Price must be greater than zero.
    if price <= 0:

        raise ValueError("Price must be greater than zero.")

    # Stock cannot be negative.
    if stock < 0:

        raise ValueError("Stock cannot be negative.")

    # Add the new product to the inventory dictionary.
    inventory[code] = {

        "name": name.strip(),

        "price": price,

        "stock": stock,

        # Use General if the user leaves category empty.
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

        # Reuse safe input functions for numeric values.
        price = get_positive_float("Product Price: ")

        stock = get_integer("Initial Stock: ")

        category = input("Category: ").strip()

        # Call add_product() to validate and save the product.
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

        # Catch validation errors raised by add_product().
        print("Error:", error)


# ------------------------------------------------------------
# UPDATE PRODUCT DETAILS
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

    # Find the existing product.
    product = find_product(code)

    # Raise KeyError if product does not exist.
    if product is None:

        raise KeyError("Product does not exist.")

    # Validate the new product name.
    if not name.strip():

        raise ValueError("Product name cannot be empty.")

    # Validate the new price.
    if price <= 0:

        raise ValueError("Price must be greater than zero.")

    # Update existing product details.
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

        # Call the update function.
        update_product(
            code,
            name,
            price,
            category
        )

        print("Product updated successfully!")

    except (ValueError, KeyError) as error:

        # Catch invalid values and missing product errors.
        print("Error:", error)

# ------------------------------------------------------------
# DELETE PRODUCT
# ------------------------------------------------------------

def delete_product(code: str) -> bool:
    """
    Delete a product if it has no outstanding orders.
    """

    code = code.strip().upper()

    # Check whether the product exists.
    if code not in inventory:

        raise KeyError("Product not found.")

    # Check whether the product has an active order.
    for order in order_history:

        if (
            order["product_code"] == code
            and order["status"] == "Completed"
        ):

            raise ValueError(
                "Cannot delete a product with active orders."
            )

    # Delete the product from inventory.
    del inventory[code]

    return True


def delete_product_menu() -> None:
    """
    Collect product code and delete product.
    """

    print("\n========== DELETE PRODUCT ==========")

    try:

        code = input("Enter Product Code: ").strip()

        # Ask for confirmation before deleting.
        confirmation = input(
            "Are you sure you want to delete? (yes/no): "
        ).strip().lower()

        if confirmation != "yes":

            print("Deletion cancelled.")

            return

        # Call delete_product() to validate and delete.
        delete_product(code)

        print("Product deleted successfully!")

    except (ValueError, KeyError) as error:

        print("Error:", error)


# ------------------------------------------------------------
# ADD STOCK
# ------------------------------------------------------------

# Adding stock is a SEPARATE action from importing product details,
# so an import file can never change stock by mistake.

def add_stock(code: str, quantity: int) -> int:
    """
    Add new stock to an existing product.
    Return the new stock.
    """

    product = find_product(code)

    if product is None:

        raise KeyError("Product not found.")

    # Quantity must be greater than zero.
    if quantity <= 0:

        raise ValueError("Quantity must be greater than zero.")

    product["stock"] += quantity

    return product["stock"]


def add_stock_menu() -> None:
    """
    Collect product code and quantity, then add stock.
    """

    print("\n========== ADD STOCK ==========")

    try:

        code = input("Product Code: ").strip()

        quantity = get_positive_integer("Quantity Received: ")

        new_stock = add_stock(code, quantity)

        print("Stock added successfully!")

        print("New Stock:", new_stock)

    except (ValueError, KeyError) as error:

        print("Error:", error)


# ------------------------------------------------------------
# RUN THIS FILE DIRECTLY TO TEST IT
# ------------------------------------------------------------

# This runs only with: python products.py
# It does NOT run when main.py imports this file.

if __name__ == "__main__":

    display_products()
