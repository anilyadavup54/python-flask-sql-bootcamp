# ==========================================
# STORE INVENTORY MANAGEMENT SYSTEM
# DAY 5 - DICTIONARIES AND SETS
# ==========================================

# Product catalog using nested dictionaries

catalog = {
    "NB-001": {
        "name": "Notebook",
        "brand": "Classmate",
        "price": 50,
        "stock": 25
    },

    "PN-001": {
        "name": "Pen",
        "brand": "Cello",
        "price": 10,
        "stock": 100
    },

    "PC-001": {
        "name": "Pencil",
        "brand": "Apsara",
        "price": 5,
        "stock": 50
    },

    "ER-001": {
        "name": "Eraser",
        "brand": "Natraj",
        "price": 5,
        "stock": 0
    }
}

minimum_quantity = 5


# ==========================================
# MAIN MENU
# ==========================================

while True:

    print("\n========== STORE MANAGEMENT ==========")
    print("1. Display all products")
    print("2. Search for a product")
    print("3. Purchase a product")
    print("4. Add a new product")
    print("5. Update product details")
    print("6. Remove a product")
    print("7. Check duplicate product codes")
    print("8. Exit")

    choice = input("\nEnter your choice: ").strip()


    # ======================================
    # 1. DISPLAY ALL PRODUCTS
    # ======================================

    if choice == "1":

        print("\n--- PRODUCT CATALOG ---")

        for code, details in catalog.items():

            print(
                "Code:", code,
                "| Name:", details["name"],
                "| Brand:", details.get("brand", "Unknown"),
                "| Price: Rs", details["price"],
                "| Stock:", details["stock"]
            )

        print("\nTotal products:", len(catalog))


    # ======================================
    # 2. SEARCH FOR A PRODUCT
    # ======================================

    elif choice == "2":

        code = input("Enter product code: ").strip().upper()

        product = catalog.get(code)

        if product is None:

            print("Product not found.")

        else:

            print("\nProduct found!")
            print("Name:", product["name"])
            print("Brand:", product.get("brand", "Unknown"))
            print("Price: Rs", product["price"])
            print("Available stock:", product["stock"])


    # ======================================
    # 3. PURCHASE A PRODUCT
    # ======================================

    elif choice == "3":

        code = input("Enter product code: ").strip().upper()

        product = catalog.get(code)

        if product is None:

            print("Product not found.")

        elif product["stock"] == 0:

            print("Product is out of stock.")

        else:

            print("Product:", product["name"])
            print("Price: Rs", product["price"])
            print("Available stock:", product["stock"])

            try:

                quantity = int(input("How many units do you want to buy? "))

                if quantity <= 0:

                    print("Quantity must be greater than 0.")

                elif quantity < minimum_quantity:

                    print("Minimum purchase quantity is", minimum_quantity)

                elif quantity > product["stock"]:

                    print("Not enough stock available.")

                else:

                    total = quantity * product["price"]

                    product["stock"] -= quantity

                    print("\nPurchase successful!")
                    print("Product:", product["name"])
                    print("Quantity purchased:", quantity)
                    print("Total amount: Rs", total)
                    print("Remaining stock:", product["stock"])


            except ValueError:

                print("Please enter a valid whole number.")


    # ======================================
    # 4. ADD A NEW PRODUCT
    # ======================================

    elif choice == "4":

        code = input("Enter new product code: ").strip().upper()

        if not code:

            print("Product code cannot be empty.")

        elif code in catalog:

            print("Product code already exists.")

        else:

            name = input("Enter product name: ").strip().title()
            brand = input("Enter brand name: ").strip().title()

            try:

                price = float(input("Enter product price: "))
                stock = int(input("Enter opening stock: "))

                if not name or not brand:

                    print("Product name and brand cannot be empty.")

                elif price <= 0 or stock < 0:

                    print("Invalid price or stock quantity.")

                else:

                    catalog[code] = {
                        "name": name,
                        "brand": brand,
                        "price": price,
                        "stock": stock
                    }

                    print("Product added successfully!")


            except ValueError:

                print("Please enter valid numeric values.")


    # ======================================
    # 5. UPDATE PRODUCT DETAILS
    # ======================================

    elif choice == "5":

        code = input("Enter product code: ").strip().upper()

        product = catalog.get(code)

        if product is None:

            print("Product not found.")

        else:

            print("\n1. Update product name")
            print("2. Update brand")
            print("3. Update price")
            print("4. Update stock")

            update_choice = input("Choose what to update: ").strip()

            if update_choice == "1":

                new_name = input("Enter new name: ").strip().title()

                if new_name:

                    product["name"] = new_name
                    print("Product name updated.")

                else:

                    print("Name cannot be empty.")

            elif update_choice == "2":

                new_brand = input("Enter new brand: ").strip().title()

                if new_brand:

                    product["brand"] = new_brand
                    print("Brand updated.")

                else:

                    print("Brand cannot be empty.")

            elif update_choice == "3":

                try:

                    new_price = float(input("Enter new price: "))

                    if new_price > 0:

                        product["price"] = new_price
                        print("Price updated.")

                    else:

                        print("Price must be greater than 0.")

                except ValueError:

                    print("Invalid price.")

            elif update_choice == "4":

                try:

                    new_stock = int(input("Enter new stock: "))

                    if new_stock >= 0:

                        product["stock"] = new_stock
                        print("Stock updated.")

                    else:

                        print("Stock cannot be negative.")

                except ValueError:

                    print("Invalid stock quantity.")

            else:

                print("Invalid update choice.")


    # ======================================
    # 6. REMOVE A PRODUCT
    # ======================================

    elif choice == "6":

        code = input("Enter product code to remove: ").strip().upper()

        if code in catalog:

            del catalog[code]

            print("Product removed successfully.")

        else:

            print("Product not found.")


    # ======================================
    # 7. CHECK DUPLICATE PRODUCT CODES
    # ======================================

    elif choice == "7":

        # Get product codes from catalog
        codes = list(catalog.keys())

        # Convert codes into a set
        unique_codes = set(codes)

        print("\nTotal product codes:", len(codes))
        print("Unique product codes:", len(unique_codes))

        if len(codes) != len(unique_codes):

            print("Duplicate product codes found!")

        else:

            print("All product codes are unique.")

        print("Unique codes:", unique_codes)


    # ======================================
    # 8. EXIT
    # ======================================

    elif choice == "8":

        print("Thank you for using our store!")
        break


    else:

        print("Invalid choice. Please select 1-8.")

