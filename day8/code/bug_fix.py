# ----- Incorrect total (has a bug) -----
def calculate_order_total_wrong(items: list) -> float:
    """Return the total price of all items in an order."""
    for item in items:
        total = 0                                         # BUG: total is reset in every round
        total = total + item["price"] * item["quantity"]
    return total


# ----- Fixed total -----
def calculate_order_total(items: list) -> float:
    """Return the total price of all items in an order."""
    total = 0                                             # FIX: start the total once, before the loop
    for item in items:
        total = total + item["price"] * item["quantity"]
    return total


items = [
    {"price": 50, "quantity": 2},    # 100
    {"price": 10, "quantity": 3},    # 30
]

print("Wrong total:", calculate_order_total_wrong(items))   # 30
print("Fixed total:", calculate_order_total(items))         # 130 (expected)
