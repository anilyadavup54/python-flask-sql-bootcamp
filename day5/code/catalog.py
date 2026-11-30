# Product catalog
catalog = {
    "NB-001": {"name": "Notebook", "price": 50, "stock": 25},
    "PN-001": {"name": "Pen", "price": 10, "stock": 100},
    "PC-001": {"name": "Pencil", "price": 5, "stock": 0},
}

minimum_order_quantity = 5

# Ask for product code
code = input("Enter product code: ").strip().upper()

# Find product
product = catalog.get(code)

if product is None:
    print("Product not found.")

else:
    print(f"\nProduct: {product['name']}")
    print(f"Price: Rs {product['price']}")
    print(f"Available stock: {product['stock']}")

    if product["stock"] == 0:
        print("Product is out of stock.")

    else:
        try:
            # Ask customer for purchase quantity
            quantity = int(input("How many units do you want to buy? "))

            if quantity <= 0:
                print("Quantity must be greater than 0.")

            elif quantity < minimum_order_quantity:
                print(f"Minimum purchase quantity is {minimum_order_quantity}.")

            elif quantity > product["stock"]:
                print(f"Sorry! Only {product['stock']} units are available.")

            else:
                # Calculate total price
                total_price = quantity * product["price"]

                # Deduct purchased quantity
                product["stock"] -= quantity

                print("\nPurchase successful!")
                print(f"Product: {product['name']}")
                print(f"Quantity purchased: {quantity}")
                print(f"Total amount: Rs {total_price}")
                print(f"Remaining stock: {product['stock']}")

        except ValueError:
            print("Please enter a valid whole number.")
