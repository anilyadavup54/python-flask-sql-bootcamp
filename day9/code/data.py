# ============================================================
# DATA: PRODUCTS AND ORDERS
#
# This module only stores data.
# Other modules import inventory and order_history from here.
# ============================================================

# ------------------------------------------------------------
# PRODUCT DATABASE
# ------------------------------------------------------------

# Store all products in a dictionary.
# Product code is the key, and product details are the value.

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
        "stock": 20,
        "category": "Accessories"
    }

}


# ------------------------------------------------------------
# ORDER DATABASE
# ------------------------------------------------------------

# Store all customer orders in a list.
order_history = []
