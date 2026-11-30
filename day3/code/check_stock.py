# Product details
product_name = "Notebook"
product_code = "NB-001"
stock = 25
low_stock_limit = 5

# Get product code
code = input("Enter product code: ").strip().upper()

# Get order quantity
quantity = int(input("Enter quantity: "))

print(f"\nProduct code: {code}")

# Check order conditions
if code != product_code:
    print("Product not found.")

elif quantity <= 0:
    print("Quantity must be more than 0.")

elif quantity < low_stock_limit:
    print(f"Order rejected. Minimum order quantity is {low_stock_limit}.")

elif quantity > stock:
    print(f"Order rejected. Only {stock} units available.")

else:
    stock = stock - quantity
    print(f"Order accepted! {quantity} units of {product_name} ordered.")
    print(f"Remaining stock: {stock} units.")

# Display stock status
if stock == 0:
    print("Stock status: Empty")

elif stock <= low_stock_limit:
    print(f"Stock status: Low ({stock} units)")

else:
    print(f"Stock status: Available ({stock} units)")
