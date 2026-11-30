# Product catalog: product code (SKU) -> product details
catalog = {
    "NB-001": {"name": "Notebook", "price": 50, "stock": 25},
    "PN-001": {"name": "Pen", "price": 10, "stock": 100},
    "PC-001": {"name": "Pencil", "price": 5, "stock": 0},
}


def find_product(code: str) -> dict:
    """Return the product for a code. Raise ValueError if it is not found."""
    product = catalog.get(code.strip().upper())
    if product is None:
        raise ValueError("Product not found.")
    return product


def read_quantity(text: str) -> int:
    """Convert text to a whole number. Raise ValueError if it is not a number."""
    try:
        return int(text)
    except ValueError:
        raise ValueError("Please enter a whole number.")


def check_quantity(quantity: int, stock: int) -> None:
    """Raise ValueError if the quantity is not valid."""
    if quantity <= 0:
        raise ValueError("Quantity must be more than 0.")
    if quantity > stock:
        raise ValueError(f"Only {stock} units available.")


def sell_product(product: dict, quantity: int) -> None:
    """Check the quantity first, then reduce the stock."""
    check_quantity(quantity, product["stock"])          # 1. check
    product["stock"] = product["stock"] - quantity      # 2. change (only if the check passed)


# Keep selling until the user types "exit"
while True:
    code = input("\nEnter product code (or 'exit'): ")
    if code.strip().lower() == "exit":
        break

    try:
        product = find_product(code)
        quantity = read_quantity(input("Enter quantity: "))
        sell_product(product, quantity)
        print(f"Sold {quantity} x {product['name']}.")
    except ValueError as error:
        print("Error:", error)

    # Show the stock of every product, to check that rejected input did not change it
    for item in catalog.values():
        print(f"Stock of {item['name']}: {item['stock']}")
