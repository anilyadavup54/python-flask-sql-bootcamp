# Product catalog: product code (SKU) -> product details
catalog = {
    "NB-001": {"name": "Notebook", "price": 50, "stock": 25},
    "PN-001": {"name": "Pen", "price": 10, "stock": 100},
    "PC-001": {"name": "Pencil", "price": 5, "stock": 0},
}


def find_product(code: str) -> dict:
    """Return the product for a code, or None if it is not found."""
    clean_code = code.strip().upper()
    return catalog.get(clean_code)


def check_quantity(stock: int, quantity: int) -> bool:
    """Return True if the quantity is more than 0 and not more than the stock."""
    return quantity > 0 and quantity <= stock


def calculate_total(price: float, quantity: int = 1) -> float:
    """Return the total price for a quantity of a product."""
    return price * quantity


def list_products():
    """Print all products with a number."""
    for number, code in enumerate(catalog, start=1):
        product = catalog[code]
        print(f"{number}. {code} | {product['name']} | Rs {product['price']} | Stock: {product['stock']}")


# Keep showing the menu until the user chooses Exit
while True:
    print("\n--- Store Menu ---")
    print("1. List products")
    print("2. Find a product")
    print("3. Calculate order total")
    print("4. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        list_products()

    elif choice == "2":
        product = find_product(input("Enter product code: "))

        if product is None:
            print("Product not found.")
        else:
            print(f"{product['name']} | Rs {product['price']} | Stock: {product['stock']}")

    elif choice == "3":
        product = find_product(input("Enter product code: "))

        if product is None:
            print("Product not found.")
        else:
            quantity = int(input("Enter quantity: "))

            if check_quantity(product["stock"], quantity):
                total = calculate_total(product["price"], quantity)
                print(f"Total: Rs {total:.2f}")
            else:
                print(f"Cannot order {quantity}. Stock available: {product['stock']}")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please choose 1, 2, 3, or 4.")
