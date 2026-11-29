# Day 5: Store Product Details with Dictionaries

## Today's Topics

1. What are we building today?
2. What is a dictionary? Keys and values
3. Read values safely with `get`
4. Update product details
5. Organize a product catalog by product code
6. Sets: find unique values and spot duplicate product codes
7. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

A product has **many details**: name, price, and stock.
With a list, it is hard to remember **which position means what**:

```python
product = ["Notebook", 50, 25]   # ❓ Is 50 the price or the stock?
```

Today, we will:
1. Store product details with **labels** using a **dictionary**.
2. Build a small **product catalog**.
3. **Find** a product by its code and **update** its stock.
4. Use **sets** to spot **duplicate product codes**.

---

## 2. What Is a Dictionary?

A **dictionary** stores data as **key: value** pairs.

- **Key:** the label (name of the detail)
- **Value:** the data
- Use **curly brackets** `{ }`.

```python
product = {
    "name": "Notebook",
    "price": 50,
    "stock": 25
}
```

| Key | Value |
|---|---|
| `"name"` | `"Notebook"` |
| `"price"` | `50` |
| `"stock"` | `25` |

> **Think of a dictionary like a real dictionary:** you look up a **word (key)** to find its **meaning (value)**.

### Read a Value by Key

```python
print(product["name"])    # Notebook
print(product["price"])   # 50
```

> Keys must be **unique**. A dictionary cannot have two `"name"` keys.

---

## 3. Read Values Safely with `get`

If a key **does not exist**, `[ ]` gives an **error**:

```python
print(product["brand"])        # ❌ KeyError: 'brand'
```

`.get()` gives **`None`** instead of an error:

```python
print(product.get("brand"))             # None
print(product.get("brand", "Unknown"))  # Unknown (default value)
print(product.get("name"))              # Notebook
```

| Method | Key exists | Key missing |
|---|---|---|
| `product["brand"]` | Returns the value | ❌ **Error** |
| `product.get("brand")` | Returns the value | `None` |
| `product.get("brand", "Unknown")` | Returns the value | `"Unknown"` |

> Use `.get()` when you are **not sure** a key exists.

To check if `.get()` found nothing, use **`is None`**:

```python
brand = product.get("brand")

if brand is None:
    print("No brand saved")
```

---

## 4. Update Product Details

### Change a Value

```python
product["price"] = 55      # update the price
print(product)             # {'name': 'Notebook', 'price': 55, 'stock': 25}
```

### Add a New Key

```python
product["brand"] = "Classmate"   # key doesn't exist → it is added
```

### Update Stock

```python
product["stock"] = product["stock"] - 3   # customer bought 3
print(product["stock"])                   # 22
```

### Remove a Key

```python
del product["brand"]
```

| Action | Code |
|---|---|
| **Read** | `product["price"]` or `product.get("price")` |
| **Update** | `product["price"] = 55` |
| **Add** | `product["brand"] = "Classmate"` |
| **Remove** | `del product["brand"]` |
| **Check if key exists** | `"price" in product` |

---

## 5. Organize a Product Catalog by Product Code

A **catalog** is a list of all products a store sells.

We use the **product code (SKU)** as the key, because it is **unique**.
The value is **another dictionary** with the product details.

```python
catalog = {
    "NB-001": {"name": "Notebook", "price": 50, "stock": 25},
    "PN-001": {"name": "Pen", "price": 10, "stock": 100},
    "PC-001": {"name": "Pencil", "price": 5, "stock": 0},
}
```

```
 catalog
 ├── "NB-001" → name: Notebook, price: 50, stock: 25
 ├── "PN-001" → name: Pen,      price: 10, stock: 100
 └── "PC-001" → name: Pencil,   price: 5,  stock: 0
```

### Find a Product by Its Code

```python
product = catalog.get("PN-001")
print(product)           # {'name': 'Pen', 'price': 10, 'stock': 100}
print(product["name"])   # Pen
```

### Update Its Stock

```python
catalog["PN-001"]["stock"] = 90
print(catalog["PN-001"]["stock"])   # 90
```

> Read `catalog["PN-001"]["stock"]` as: **in the catalog → find PN-001 → get its stock**.

### Check If a Product Exists

```python
code = "XY-999"

if code in catalog:
    print("Product found")
else:
    print("Product not found")
```

---

## 6. Sets: Unique Values and Duplicate Product Codes

A **set** stores **only unique values**. It **removes duplicates automatically**.

- Use **curly brackets** `{ }` (with values only, no keys), or `set()`.

```python
codes = ["NB-001", "PN-001", "NB-001", "PC-001"]
unique_codes = set(codes)
print(unique_codes)     # {'NB-001', 'PN-001', 'PC-001'}
```

> A set has **no fixed order**, so the order you see may be different.

### Spot Duplicate Product Codes

If the list and the set have a **different number of items**, there are **duplicates**.

```python
codes = ["NB-001", "PN-001", "NB-001", "PC-001"]

if len(codes) != len(set(codes)):
    print("Duplicate product codes found!")
else:
    print("All product codes are unique.")
```

| | Count |
|---|---|
| `len(codes)` | 4 |
| `len(set(codes))` | 3 |
| **Result** | 4 ≠ 3 → **duplicates found** |

> **Why does this matter?** Two products with the **same SKU** would get mixed up.

### List vs Tuple vs Dictionary vs Set

| | List | Tuple | Dictionary | Set |
|---|---|---|---|---|
| **Brackets** | `[ ]` | `( )` | `{key: value}` | `{ }` |
| **Can change?** | ✅ Yes | ❌ No | ✅ Yes | ✅ Yes |
| **Duplicates?** | ✅ Allowed | ✅ Allowed | ❌ Keys must be unique | ❌ Not allowed |
| **Find by** | Position | Position | Key | `in` |
| **Store example** | Product names | Fixed product details | Product details, catalog | Unique product codes |

---

## 7. Important Terms

| Term | Simple Meaning |
|---|---|
| **Dictionary** | Stores data as `key: value` pairs. Uses `{ }` |
| **Key** | The label, like `"price"`. Must be unique |
| **Value** | The data for a key, like `50` |
| **`.get()`** | Reads a value safely; gives `None` (or a default) if the key is missing |
| **`KeyError`** | The error you get when a key does not exist |
| **`del`** | Removes a key from a dictionary |
| **Catalog** | A collection of all products, organized by product code |
| **Nested dictionary** | A dictionary inside another dictionary |
| **Set** | Stores only unique values; removes duplicates |
| **Duplicate** | A value that appears more than once |

---

## Today's Hands-On

1. Create a small **product catalog** using product codes as keys.
2. **Find** a product by its code.
3. **Update** its stock.
4. Use a **set** to check for **duplicate product codes**.

Example output:
```
Enter product code: pn-001
Found: Pen | Price: Rs 10 | Stock: 100
Enter quantity sold: 10
Updated stock: 90
```

## Today's Git Task

Commit and push:
- ✅ The catalog
- ✅ The duplicate-code checks

```bash
git add .
git commit -m "Add product catalog and duplicate-code checks"
git push
```

---

## Day 5 Summary

- A **dictionary** stores **key: value** pairs, like `{"name": "Notebook", "price": 50}`.
- Use `.get()` to read values **safely** without errors.
- Update a value with `product["stock"] = 90`.
- A **catalog** uses the **product code** as the key and a **dictionary** of details as the value.
- A **set** keeps only **unique** values. Compare `len(list)` and `len(set(list))` to spot **duplicates**.
