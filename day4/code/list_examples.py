# Create a list of product names
products = ["Notebook", "Pen", "Pencil"]
print("Products:", products)
print("Number of products:", len(products))

# Read items by position
print("First product:", products[0])
print("Last product:", products[-1])

# Add an item to the end
products.append("Eraser")
print("After adding:", products)

# Update the item at position 1
products[1] = "Blue Pen"
print("After updating:", products)

# Remove an item by its value
products.remove("Pencil")
print("After removing:", products)

# Find the position of an item
print("Position of Eraser:", products.index("Eraser"))

# Slices
print("First two products:", products[0:2])

# Membership check
if "Notebook" in products:
    print("Notebook is in the list.")

if "Stapler" not in products:
    print("Stapler is not in the list.")

# ----- Sharing the same list -----
shared = products              # NOT a copy
shared.append("Stapler")
print("\nShared list:", shared)
print("Original list:", products)     # original also changed!

# ----- Making a real copy -----
copied = products.copy()       # a new, separate list
copied.append("Marker")
print("\nCopied list:", copied)
print("Original list:", products)     # original NOT changed
