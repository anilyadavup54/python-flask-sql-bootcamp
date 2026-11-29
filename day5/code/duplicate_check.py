# A list of product codes (NB-001 appears twice)
codes = ["NB-001", "PN-001", "NB-001", "PC-001"]

# A set keeps only unique values
unique_codes = set(codes)

print("All codes:", codes)
print("Unique codes:", unique_codes)
print("Number of codes:", len(codes))
print("Number of unique codes:", len(unique_codes))

# If the numbers are different, there are duplicates
if len(codes) != len(unique_codes):
    print("Duplicate product codes found!")
else:
    print("All product codes are unique.")
