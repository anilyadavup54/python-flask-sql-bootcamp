# ============================================================
# DATA: PRODUCTS AND ORDERS
#
# This module only stores data.
# Other modules import inventory and order_history from here.
#
# The data starts empty. storage.py fills it from the JSON files
# in the data folder when the program starts.
# ============================================================


# ------------------------------------------------------------
# PRODUCT DATABASE
# ------------------------------------------------------------

# Product code is the key, and product details are the value.
# Loaded from data/products.json
inventory = {}


# ------------------------------------------------------------
# ORDER DATABASE
# ------------------------------------------------------------

# Store all customer orders in a list.
# Loaded from data/orders.json
order_history = []


# ------------------------------------------------------------
# DRAFT ORDERS
# ------------------------------------------------------------

# Orders that are not yet confirmed (like a shopping cart).
# Loaded from data/draft_orders.json
draft_orders = []

