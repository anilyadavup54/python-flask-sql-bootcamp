# ==========================================
# MINI STORE INVENTORY MANAGEMENT SYSTEM
# ==========================================

# 1. Product names stored in a list
products = ["Notebook", "Pen", "Pencil", "Eraser", "Scale"]

# 2. Fixed product details stored in tuples
product_details = [
    ("NB-001", "Classmate", 50),
    ("PN-001", "Cello", 10),
    ("PC-001", "Apsara", 5),
    ("ER-001", "Natraj", 5),
    ("SC-001", "Camlin", 20)
]

# 3. Stock information
stock = [25, 100, 50, 0, 30]

# Minimum purchase quantity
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
    print("5. Update a product name")
    print("6. Remove a product")
    print("7. Exit")

    choice = input("\nEnter your choice: ").strip()


    # ======================================
    # 1. DISPLAY ALL PRODUCTS
    # ======================================

    if choice == "1":

        print("\n--- PRODUCT LIST ---")

        for i in range(len(products)):

            print(
                i,
                products[i],
                "| Code:", product_details[i][0],
                "| Brand:", product_details[i][1],
                "| Price: Rs", product_details[i][2],
                "| Stock:", stock[i]
            )


    # ======================================
    # 2. SEARCH FOR A PRODUCT
    # ======================================

    elif choice == "2":

        name = input("Enter product name: ").strip().title()

        if name in products:

            position = products.index(name)

            print("\nProduct found!")
            print("Position:", position)
            print("Product:", products[position])
            print("Price: Rs", product_details[position][2])
            print("Available stock:", stock[position])

        else:
            print("Product not found.")


    # ======================================
    # 3. PURCHASE A PRODUCT
    # ======================================

    elif choice == "3":

        name = input("Enter product name: ").strip().title()

        if name not in products:

            print("Product not found.")

        else:

            position = products.index(name)

            print("Product:", products[position])
            print("Available stock:", stock[position])

            try:

                quantity = int(input("How many units do you want to buy? "))

                if quantity <= 0:

                    print("Quantity must be greater than 0.")

                elif quantity < minimum_quantity:

                    print("Minimum purchase quantity is", minimum_quantity)

                elif quantity > stock[position]:

                    print("Not enough stock available.")

                else:

                    total = quantity * product_details[position][2]

                    stock[position] -= quantity

                    print("\nPurchase successful!")
                    print("Product:", name)
                    print("Quantity:", quantity)
                    print("Total amount: Rs", total)
                    print("Remaining stock:", stock[position])

            except ValueError:

                print("Please enter a valid whole number.")


    # ======================================
    # 4. ADD A NEW PRODUCT
    # ======================================

    elif choice == "4":

        name = input("Enter new product name: ").strip().title()

        if not name:

            print("Product name cannot be empty.")

        elif name in products:

            print("Product already exists.")

        else:

            code = input("Enter product code: ").strip().upper()

            if any(details[0] == code for details in product_details):

                print("Product code already exists.")

            elif not code:

                print("Product code cannot be empty.")

            else:

                brand = input("Enter brand name: ").strip().title()

                try:

                    price = float(input("Enter product price: "))
                    quantity = int(input("Enter opening stock: "))

                    if price <= 0 or quantity < 0:

                        print("Invalid price or stock quantity.")

                    else:

                        products.append(name)
                        product_details.append((code, brand, price))
                        stock.append(quantity)

                        print("Product added successfully!")

                except ValueError:

                    print("Please enter valid numeric values.")


    # ======================================
    # 5. UPDATE PRODUCT NAME
    # ======================================

    elif choice == "5":

        old_name = input("Enter existing product name: ").strip().title()

        if old_name in products:

            position = products.index(old_name)

            new_name = input("Enter new product name: ").strip().title()

            if not new_name:

                print("Product name cannot be empty.")

            elif new_name in products:

                print("This product name already exists.")

            else:

                products[position] = new_name

                print("Product name updated successfully!")

        else:

            print("Product not found.")


    # ======================================
    # 6. REMOVE PRODUCT
    # ======================================

    elif choice == "6":

        name = input("Enter product name to remove: ").strip().title()

        if name in products:

            position = products.index(name)

            products.remove(name)
            product_details.pop(position)
            stock.pop(position)

            print("Product removed successfully!")

        else:

            print("Product not found.")


    # ======================================
    # 7. EXIT
    # ======================================

    elif choice == "7":

        print("Thank you for using our store!")
        break


    else:

        print("Invalid choice. Please select 1-7.")

