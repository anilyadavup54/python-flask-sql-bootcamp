# Product catalog: product code (SKU) -> product details
catalog = {
    "NB-001": {"name": "Notebook", "price": 50, "stock": 25},
    "PN-001": {"name": "Pen", "price": 10, "stock": 100},
    "PC-001": {"name": "Pencil", "price": 5, "stock": 0},
}

# Keep showing the menu until the user chooses Exit
while True:
    print("\n--- Store Menu ---")
    print("1. List products")
    print("2. Find a product")
    print("3. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        # List all products with a number
        for number, code in enumerate(catalog, start=1):
            product = catalog[code]
            print(f"{number}. {code} | {product['name']} | Rs {product['price']} | Stock: {product['stock']}")

    elif choice == "2":
        # Find a product by its code
        code = input("Enter product code: ").strip().upper()
        product = catalog.get(code)

        if product is None:
            print("Product not found.")
        else:
            print(f"{product['name']} | Rs {product['price']} | Stock: {product['stock']}")

    elif choice == "3":
        print("Goodbye!")
        break    # stop the loop

    else:
        print("Invalid choice. Please choose 1, 2, or 3.")
