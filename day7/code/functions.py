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


# ----- Try find_product -----
print(find_product("NB-001"))      # found
print(find_product("  pn-001 "))   # found (code is cleaned)
print(find_product("XY-999"))      # None (not found)

# ----- Try check_quantity -----
print(check_quantity(25, 3))       # True  (enough stock)
print(check_quantity(25, 30))      # False (not enough stock)
print(check_quantity(25, 0))       # False (quantity must be more than 0)

# ----- Try calculate_total -----
print(calculate_total(50, 3))                    # 150 (by position)
print(calculate_total(quantity=3, price=50))     # 150 (by name)
print(calculate_total(50))                       # 50  (default quantity = 1)
