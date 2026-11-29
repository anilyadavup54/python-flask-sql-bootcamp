# Product catalog: product code (SKU) -> product details
catalog = {
    "NB-001": {"name": "Notebook", "price": 50, "stock": 25},
    "PN-001": {"name": "Pen", "price": 10, "stock": 100},
    "PC-001": {"name": "Pencil", "price": 5, "stock": 0},
}

# Ask for a product code and clean it
code = input("Enter product code: ").strip().upper()

# Find the product safely (None if the code is not in the catalog)
product = catalog.get(code)

if product is None:
    print("Product not found.")
else:
    print(f"Found: {product['name']} | Price: Rs {product['price']} | Stock: {product['stock']}")

    # Ask how many units were sold
    quantity = int(input("Enter quantity sold: "))

    if quantity <= product["stock"]:
        # Update the stock in the catalog
        product["stock"] = product["stock"] - quantity
        print(f"Updated stock: {product['stock']}")
    else:
        print(f"Not enough stock. Only {product['stock']} units available.")
