# ============================================================
# DAY 10: INVENTORY AND ORDER MANAGEMENT SYSTEM
#
# TOPICS:
# 1. JSON: a text format for storing data
# 2. File paths with pathlib
# 3. Reading and writing files with "with"
# 4. Handling missing or damaged files
#
# Products and orders are now saved in the data folder,
# so nothing is lost when the program closes.
#
# This is the STARTING FILE. Run: python main.py
# ============================================================


# ------------------------------------------------------------
# IMPORT FUNCTIONS FROM OUR OWN MODULES
# ------------------------------------------------------------

from products import (
    display_products,
    search_product_menu,
    add_product_menu,
    update_product_menu,
    delete_product_menu
)

from orders import (
    order_menu,
    order_history_menu,
    cancel_order_menu,
    return_product_menu
)

from reports import sales_report_menu

from storage import load_data, save_data


# ------------------------------------------------------------
# MAIN MENU
# ------------------------------------------------------------

def main() -> None:
    """
    Run the inventory and order management system.
    """

    # Load products and orders from the JSON files.
    try:

        load_data()

    except ValueError as error:

        # Stop the program, so the damaged file is not overwritten.
        print("Error:", error)

        print("The program has stopped. Your data file was not changed.")

        return

    # Keep showing the menu until the user chooses Exit.
    while True:

        print("\n==========================================")

        print(" INVENTORY AND ORDER MANAGEMENT SYSTEM ")

        print("==========================================")

        print("1. Display All Products")

        print("2. Search Product")

        print("3. Add New Product")

        print("4. Update Product Details")

        print("5. Place Customer Order")

        print("6. View Order History")

        print("7. Cancel Customer Order")

        print("8. Return Ordered Product")

        print("9. Delete Product")

        print("10. Generate Sales Report")

        print("11. Exit")

        print("==========================================")

        try:

            choice = input(
                "Enter your choice: "
            ).strip()

            # Run the function matching the user's choice.

            if choice == "1":

                display_products()

            elif choice == "2":

                search_product_menu()

            elif choice == "3":

                add_product_menu()

            elif choice == "4":

                update_product_menu()

            elif choice == "5":

                order_menu()

            elif choice == "6":

                order_history_menu()

            elif choice == "7":

                cancel_order_menu()

            elif choice == "8":

                return_product_menu()

            elif choice == "9":

                delete_product_menu()

            elif choice == "10":

                sales_report_menu()

            elif choice == "11":

                print("\nThank you for using the system!")

                break  # Stop the menu loop.

            else:

                print("\nInvalid menu choice.")

            # Save to the files after any option that can change data.
            if choice in ["3", "4", "5", "7", "8", "9"]:

                save_data()

        except Exception as error:

            # Catch unexpected errors so the application
            # does not immediately stop.
            # Useful for debugging unexpected problems.

            print("\nUnexpected application error:", error)


# ------------------------------------------------------------
# START APPLICATION
# ------------------------------------------------------------

# Run main() only when this file is executed directly.

if __name__ == "__main__":

    main()
