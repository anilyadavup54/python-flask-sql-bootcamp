# Product catalog: product code (SKU) -> product details
catalog = {
    "NB-001": {"name": "Notebook", "price": 50, "stock": 25},
    "PN-001": {"name": "Pen", "price": 10, "stock": 100},
    "PC-001": {"name": "Pencil", "price": 5, "stock": 0},
}

# Start the total at 0
total_stock = 0

# Add the stock of each product to the total
for product in catalog.values():
    total_stock = total_stock + product["stock"]

print("Total units in stock:", total_stock)

# Show only products that are in stock
print("\nProducts in stock:")
for code, product in catalog.items():
    if product["stock"] == 0:
        continue    # skip products with no stock
    print(f"{code}: {product['name']}")
