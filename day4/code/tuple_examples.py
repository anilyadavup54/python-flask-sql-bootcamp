# A tuple of fixed product details: code, name, brand
product = ("NB-001", "Notebook", "Classmate")

print("Product details:", product)
print("Code:", product[0])
print("Name:", product[1])
print("Brand:", product[2])
print("Number of details:", len(product))

# Membership check
print("Is Classmate the brand?", "Classmate" in product)

# A tuple cannot be changed.
# Remove the # from the line below to see the error:
# product[1] = "Pen"
