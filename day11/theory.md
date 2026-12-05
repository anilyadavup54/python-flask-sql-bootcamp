# Day 11: Import and Export Product Files

## Today's Topics

1. What are we building today?
2. What is a CSV file?
3. Read CSV files with `DictReader`
4. Write CSV files with `DictWriter`
5. Check column names and report invalid rows
6. Filter lists with list comprehensions
7. Sort records by a chosen field
8. Import product details without changing stock
9. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

Right now, the store operator adds products **one by one** using the menu.
If a supplier sends a list of **100 products**, typing them all is slow and full of mistakes.

Also, the store manager wants a **low-stock report** that they can open in **Excel**.

Today, we will:
1. **Import** product details from a **CSV file**.
2. **Export** a **sorted low-stock report** to a CSV file.
3. Make sure **importing product details never changes stock quantities**.

```
 products_import.csv  ──►  [ our program ]  ──►  low_stock_report.csv
  (from supplier)                                  (for the manager)
```

---

## 2. What Is a CSV File?

**CSV (Comma-Separated Values)** is a simple text file that stores data in **rows and columns**, like a table.

- Each **line** is a **row**.
- Values in a row are separated by **commas** `,`.
- The **first row** usually contains the **column names** (the **header**).

### Example: `products_import.csv`

```
code,name,price,category
PR101,Laptop,56000,Electronics
PR106,Webcam,2500,Accessories
PR107,Headphones,1500,Accessories
```

The same data as a table:

| code | name | price | category |
|---|---|---|---|
| PR101 | Laptop | 56000 | Electronics |
| PR106 | Webcam | 2500 | Accessories |
| PR107 | Headphones | 1500 | Accessories |

> CSV files open in **Excel** and **Google Sheets**, so non-programmers can read and edit them easily.

### CSV vs JSON

| | CSV | JSON |
|---|---|---|
| **Shape** | Flat table: rows and columns | Can be nested (dictionaries inside dictionaries) |
| **Opens in Excel?** | ✅ Yes | ❌ Not easily |
| **Values** | **Everything is text** | Keeps numbers, `true`, `null` |
| **Best for** | Importing and exporting lists, reports | Saving the program's own data |

---

## 3. Read CSV Files with `DictReader`

Python has a built-in **`csv`** module.

**`csv.DictReader`** reads each row as a **dictionary**. The **column names** become the **keys**.

```python
import csv

with open("products_import.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)
```

**Output:**
```
{'code': 'PR101', 'name': 'Laptop', 'price': '56000', 'category': 'Electronics'}
{'code': 'PR106', 'name': 'Webcam', 'price': '2500', 'category': 'Accessories'}
{'code': 'PR107', 'name': 'Headphones', 'price': '1500', 'category': 'Accessories'}
```

### ⚠️ Everything Is Text

Look closely: `'price': '56000'` has **quotes**. In a CSV, **every value is text**.
We must **convert** numbers ourselves:

```python
price = float(row["price"])     # '56000' → 56000.0
```

> Always use **`newline=""`** when opening CSV files. It stops extra blank lines from appearing, especially on Windows.

---

## 4. Write CSV Files with `DictWriter`

**`csv.DictWriter`** writes **dictionaries** as rows.

```python
import csv

rows = [
    {"code": "PR101", "name": "Laptop", "stock": 10},
    {"code": "PR104", "name": "Monitor", "stock": 15},
]

with open("low_stock_report.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["code", "name", "stock"])

    writer.writeheader()      # write the column names (first row)
    writer.writerows(rows)    # write all the rows
```

**`low_stock_report.csv`:**
```
code,name,stock
PR101,Laptop,10
PR104,Monitor,15
```

| Code | What it does |
|---|---|
| `fieldnames=[...]` | The **column names**, in order |
| `writer.writeheader()` | Writes the column names as the first row |
| `writer.writerow(row)` | Writes **one** row |
| `writer.writerows(rows)` | Writes **many** rows |

---

## 5. Check Column Names and Report Invalid Rows

Files made by people often have **mistakes**. We must check before using the data.

### Check Column Names

`reader.fieldnames` gives the **column names** from the header row.

```python
required_columns = ["code", "name", "price", "category"]

for column in required_columns:
    if column not in reader.fieldnames:
        raise ValueError(f"Missing column: {column}")
```

> If a **column** is missing, the **whole file** is wrong. We stop and import **nothing**.

### Report Invalid Rows

If **one row** is wrong, we **skip that row**, **report** it, and import the **good rows**.

```
code,name,price,category
PR106,Webcam,2500,Accessories       ← line 2: valid ✅
PR107,,1500,Accessories             ← line 3: name is empty ❌
PR108,Speaker,abc,Electronics       ← line 4: price is not a number ❌
```

```python
errors = []

for line_number, row in enumerate(reader, start=2):
    try:
        price = float(row["price"])
        # ... more checks ...
    except ValueError as error:
        errors.append(f"Line {line_number}: {error}")
```

> We start counting at **2**, because **line 1** is the header row. This matches the line numbers the user sees when opening the file.

**Report:**
```
Imported 1 product(s).
Skipped 2 invalid row(s):
  Line 3: Product name cannot be empty.
  Line 4: Price must be a number.
```

| Problem | What we do |
|---|---|
| A **column** is missing | **Stop.** Import nothing. |
| A **row** has a bad value | **Skip** that row, **report** it, import the rest. |

---

## 6. Filter Lists with List Comprehensions

A **list comprehension** is a **short way to build a new list** from another list.

### The Long Way (Loop)

```python
low_stock = []

for product in products:
    if product["stock"] <= 15:
        low_stock.append(product)
```

### The Short Way (List Comprehension)

```python
low_stock = [product for product in products if product["stock"] <= 15]
```

### How to Read It

```
[ product   for product in products   if product["stock"] <= 15 ]
    │               │                          │
  keep this     for each product        only if this is True
```

> Read it as: **"Give me each product, from products, if its stock is 15 or less."**

### More Examples

```python
codes = [product["code"] for product in products]           # only the codes
accessories = [p for p in products if p["category"] == "Accessories"]
```

---

## 7. Sort Records by a Chosen Field

**`sorted()`** returns a **new sorted list**.

```python
numbers = [30, 10, 50]
print(sorted(numbers))                  # [10, 30, 50]
print(sorted(numbers, reverse=True))    # [50, 30, 10]
```

### Sort Dictionaries by a Field

Python doesn't know **which field** to sort dictionaries by. We tell it with **`key`**.

```python
def get_stock(product):
    return product["stock"]

sorted_products = sorted(low_stock, key=get_stock)
```

- `key=get_stock` means: **"Sort using the value that `get_stock` returns."**
- We write `get_stock` **without brackets**. We pass the function itself; `sorted()` calls it for each product.

| Code | Result |
|---|---|
| `sorted(products, key=get_stock)` | Lowest stock **first** |
| `sorted(products, key=get_stock, reverse=True)` | Highest stock **first** |

> **Low-stock report:** sort by stock, **lowest first**, so the most urgent products are at the top.

---

## 8. Import Product Details Without Changing Stock

### The Danger

Imagine the import file had a **stock** column, and the supplier's file said `stock = 0`.
Importing it would **reset our real stock to 0**. ❌ The store would think it has nothing to sell.

### The Rule

> **Importing product details** and **adding stock** are **two separate actions**.

| Action | What it changes | How |
|---|---|---|
| **Import product details** | Name, price, category | From the CSV file |
| **Add stock** | Stock quantity **only** | A separate menu option |

### What the Import Does

| Product in the file | What happens |
|---|---|
| **Already exists** | Update **name, price, category**. **Stock stays the same.** ✅ |
| **New product** | Add it with **stock = 0** |

```python
if code in inventory:
    product = inventory[code]
    product["name"] = name
    product["price"] = price
    product["category"] = category
    # stock is NOT touched
else:
    inventory[code] = {"name": name, "price": price, "stock": 0, "category": category}
```

> New products start at **0**. The operator uses **"Add Stock"** when the real goods arrive.

---

## 9. Important Terms

| Term | Simple Meaning |
|---|---|
| **CSV** | A text file that stores a table, with values separated by commas |
| **Row** | One line in a CSV file (one record) |
| **Column** | One field, like `name` or `price` |
| **Header** | The first row: the column names |
| **`csv` module** | Python's built-in module for CSV files |
| **`DictReader`** | Reads each CSV row as a dictionary |
| **`DictWriter`** | Writes dictionaries as CSV rows |
| **`fieldnames`** | The list of column names |
| **`newline=""`** | Stops extra blank lines when reading or writing CSV files |
| **Invalid row** | A row with a missing or wrong value |
| **List comprehension** | A short way to build or filter a list: `[x for x in items if ...]` |
| **`sorted()`** | Returns a new sorted list |
| **`key`** | Tells `sorted()` which value to sort by |
| **`reverse=True`** | Sorts from highest to lowest |
| **Import** | Bring data from a file into the program |
| **Export** | Save data from the program into a file |
| **Low stock** | Stock at or below a set limit, so more should be ordered |

---

## Today's Hands-On

1. **Import** product details from `products_import.csv`:
   - Check the **column names**.
   - **Skip and report** invalid rows.
   - Update existing products **without changing stock**. New products start with **stock 0**.
2. **Add stock** as a **separate** menu action.
3. **Export** a **low-stock report**, sorted with the **lowest stock first**.

Example:
```
Import file: products_import.csv
Imported 3 product(s).
Skipped 2 invalid row(s):
  Line 4: Product name cannot be empty.
  Line 5: Price must be a number.

Low-stock report saved: low_stock_report.csv (3 product(s))
```

## Today's Git Task

Commit and push:
- ✅ The import and export functions
- ✅ The sample files

```bash
git add .
git commit -m "Add CSV import and low-stock report export"
git push
```

---

## Day 11 Summary

- **CSV** stores a table as text: rows on lines, values separated by commas.
- **`DictReader`** reads rows as dictionaries; **`DictWriter`** writes them.
- In CSV, **every value is text**. Convert numbers with `int()` or `float()`.
- **Check column names** first. **Skip and report** invalid rows.
- **List comprehensions** filter lists in one line: `[p for p in products if p["stock"] <= 15]`.
- **`sorted(list, key=...)`** sorts records by a chosen field.
- **Importing details never changes stock.** Adding stock is a **separate** action.
