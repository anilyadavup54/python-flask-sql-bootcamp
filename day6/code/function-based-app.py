# ============================================================
# DAY 6: INVENTORY MANAGEMENT SYSTEM
#
# TOPICS:
# 1. for loop
# 2. while loop
# 3. range()
# 4. enumerate()
# 5. dictionary iteration
# 6. break
# 7. continue
# 8. Accumulator / Total calculation
# ============================================================


# ------------------------------------------------------------
# 1. PRODUCT DATABASE
# ------------------------------------------------------------

inventory = {

    "PR101": {
        "name": "Laptop",
        "price": 55000,
        "stock": 10,
        "category": "Electronics"
    },

    "PR102": {
        "name": "Mouse",
        "price": 500,
        "stock": 50,
        "category": "Accessories"
    },

    "PR103": {
        "name": "Keyboard",
        "price": 1200,
        "stock": 30,
        "category": "Accessories"
    },

    "PR104": {
        "name": "Monitor",
        "price": 12000,
        "stock": 15,
        "category": "Electronics"
    },

    "PR105": {
        "name": "USB Cable",
        "price": 200,
        "stock": 0,
        "category": "Accessories"
    },

    "PR106": {
        "name": "Printer",
        "price": 15000,
        "stock": 5,
        "category": "Electronics"
    },

    "PR107": {
        "name": "Headphones",
        "price": 2500,
        "stock": 20,
        "category": "Accessories"
    }

}


# ------------------------------------------------------------
# 2. DISPLAY ALL PRODUCTS
# ------------------------------------------------------------

def display_products():

    print("\n========== PRODUCT INVENTORY ==========")

    print(
        f"{'No.':<5}"
        f"{'Code':<10}"
        f"{'Product':<18}"
        f"{'Price':<12}"
        f"{'Stock':<10}"
        f"{'Category':<15}"
    )

    print("-" * 70)

    # enumerate() provides position and product together.

    for number, (code, product) in enumerate(
        inventory.items(), start=1
    ):

        print(
            f"{number:<5}"
            f"{code:<10}"
            f"{product['name']:<18}"
            f"{product['price']:<12}"
            f"{product['stock']:<10}"
            f"{product['category']:<15}"
        )

    print("-" * 70)


# ------------------------------------------------------------
# 3. SEARCH FOR A PRODUCT
# ------------------------------------------------------------

def search_product():

    search_code = input(
        "\nEnter Product Code: "
    ).strip().upper()

    found = False

    # Iterate through dictionary key-value pairs.

    for code, product in inventory.items():

        if code == search_code:

            print("\nProduct Found!")

            print("Code:", code)

            print("Name:", product["name"])

            print("Price:", product["price"])

            print("Stock:", product["stock"])

            print("Category:", product["category"])

            found = True

            break

    if not found:

        print("Product not found.")


# ------------------------------------------------------------
# 4. DISPLAY AVAILABLE PRODUCTS
# ------------------------------------------------------------

def display_available_products():

    print("\n========== AVAILABLE PRODUCTS ==========")

    found = False

    for code, product in inventory.items():

        # Skip products with zero stock.

        if product["stock"] == 0:

            continue

        print(
            f"{code} | {product['name']} | "
            f"Rs {product['price']} | "
            f"Stock: {product['stock']}"
        )

        found = True

    if not found:

        print("No products available.")


# ------------------------------------------------------------
# 5. CALCULATE TOTAL STOCK
# ------------------------------------------------------------

def calculate_total_stock():

    total_stock = 0

    # values() provides only product details.

    for product in inventory.values():

        total_stock = total_stock + product["stock"]

    print("\nTotal Units in Stock:", total_stock)


# ------------------------------------------------------------
# 6. CALCULATE TOTAL INVENTORY VALUE
# ------------------------------------------------------------

def calculate_inventory_value():

    total_value = 0

    for product in inventory.values():

        product_value = (
            product["price"] * product["stock"]
        )

        total_value = total_value + product_value

    print("\nTotal Inventory Value: Rs", total_value)


# ------------------------------------------------------------
# 7. DISPLAY LOW STOCK PRODUCTS
# ------------------------------------------------------------

def display_low_stock_products():

    print("\n========== LOW STOCK PRODUCTS ==========")

    found = False

    for code, product in inventory.items():

        # Skip products having 10 or more units.

        if product["stock"] >= 10:

            continue

        print(
            f"{code} | {product['name']} | "
            f"Stock: {product['stock']}"
        )

        found = True

    if not found:

        print("No low-stock products found.")


# ------------------------------------------------------------
# 8. MAIN MENU
# ------------------------------------------------------------

while True:

    print("\n====================================")

    print("       INVENTORY MANAGEMENT")

    print("====================================")

    print("1. Display All Products")

    print("2. Search Product")

    print("3. Display Available Products")

    print("4. Calculate Total Stock")

    print("5. Calculate Inventory Value")

    print("6. Display Low Stock Products")

    print("7. Exit")

    print("====================================")

    choice = input("Enter your choice: ").strip()

    if choice == "1":

        display_products()

    elif choice == "2":

        search_product()

    elif choice == "3":

        display_available_products()

    elif choice == "4":

        calculate_total_stock()

    elif choice == "5":

        calculate_inventory_value()

    elif choice == "6":

        display_low_stock_products()

    elif choice == "7":

        print("\nInventory system closed.")

        break

    else:

        print("Invalid choice. Try again.")

