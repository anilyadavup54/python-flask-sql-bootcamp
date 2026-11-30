# Day 6: Repeat Tasks with Loops

## Today's Topics

1. What are we building today?
2. What is a loop?
3. `for` loops: visit products in a list or dictionary
4. `range` and `enumerate`: work with numbers and positions
5. `while` loops: keep a menu running
6. `break` and `continue`
7. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

Until now, our program ran **once** and stopped. And to show 3 products, we wrote 3 `print` lines.
A real store has **hundreds of products**, and the operator wants to use the program **again and again**.

Today, we will:
1. Show **all products** using a loop.
2. Build a **menu** that keeps running: **list products**, **find a product**, and **exit**.
3. Calculate the **total number of units in stock**.

---

## 2. What Is a Loop?

A **loop** **repeats** a block of code.

Without a loop:
```python
print("Notebook")
print("Pen")
print("Pencil")      # ❌ one line for every product
```

With a loop:
```python
for product in ["Notebook", "Pen", "Pencil"]:
    print(product)   # ✅ one line for all products
```

| Loop | Use it when... |
|---|---|
| `for` | You want to go through **each item** in a list, dictionary, or range |
| `while` | You want to repeat **as long as a condition is True** |

---

## 3. `for` Loops

### Loop Through a List

```python
products = ["Notebook", "Pen", "Pencil"]

for product in products:
    print(product)
```

**Output:**
```
Notebook
Pen
Pencil
```

- `product` takes **one item at a time**: first `"Notebook"`, then `"Pen"`, then `"Pencil"`.
- Put a **colon `:`** at the end, and **indent** the code inside the loop.

### Loop Through a Dictionary

```python
catalog = {
    "NB-001": {"name": "Notebook", "price": 50, "stock": 25},
    "PN-001": {"name": "Pen", "price": 10, "stock": 100},
    "PC-001": {"name": "Pencil", "price": 5, "stock": 0},
}

for code, product in catalog.items():
    print(f"{code}: {product['name']} - {product['stock']} units")
```

**Output:**
```
NB-001: Notebook - 25 units
PN-001: Pen - 100 units
PC-001: Pencil - 0 units
```

| Code | What you get |
|---|---|
| `for code in catalog:` | Only the **keys** (product codes) |
| `for product in catalog.values():` | Only the **values** (product details) |
| `for code, product in catalog.items():` | **Both** key and value |

### Calculate the Total Units in Stock

```python
total_stock = 0                  # start at 0

for product in catalog.values():
    total_stock = total_stock + product["stock"]   # add each product's stock

print("Total units in stock:", total_stock)   # 125
```

| Step | Product | `total_stock` |
|---|---|---|
| Start | | 0 |
| 1 | Notebook (25) | 25 |
| 2 | Pen (100) | 125 |
| 3 | Pencil (0) | 125 |

---

## 4. `range` and `enumerate`

### `range`: Repeat with Numbers

`range()` gives a **sequence of numbers**.

```python
for number in range(5):
    print(number)      # 0, 1, 2, 3, 4
```

| Code | Numbers |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 (stops **before** 5) |
| `range(1, 6)` | 1, 2, 3, 4, 5 |

### `enumerate`: Get Position and Item Together

`enumerate()` gives the **position number** and the **item** together.

```python
products = ["Notebook", "Pen", "Pencil"]

for number, product in enumerate(products, start=1):
    print(f"{number}. {product}")
```

**Output:**
```
1. Notebook
2. Pen
3. Pencil
```

> `start=1` makes numbering start at **1** instead of 0. Good for showing lists to users.

---

## 5. `while` Loops: Keep a Menu Running

A **`while` loop** repeats **as long as the condition is True**.

```python
stock = 3

while stock > 0:
    print(f"Selling 1 unit. Stock left: {stock - 1}")
    stock = stock - 1

print("Out of stock!")
```

**Output:**
```
Selling 1 unit. Stock left: 2
Selling 1 unit. Stock left: 1
Selling 1 unit. Stock left: 0
Out of stock!
```

> ⚠️ Make sure the condition becomes **False** at some point. Otherwise the loop runs **forever** (an **infinite loop**).
> To stop a stuck program, press **Ctrl + C**.

### A Menu That Keeps Running

`while True` repeats **forever**, until we stop it with `break`.

```python
while True:
    print("1. List products")
    print("2. Exit")
    choice = input("Choose: ")

    if choice == "1":
        print("Showing products...")
    elif choice == "2":
        print("Goodbye!")
        break                    # stop the loop
    else:
        print("Invalid choice.")
```

---

## 6. `break` and `continue`

| Keyword | What it does |
|---|---|
| `break` | **Stops** the loop completely |
| `continue` | **Skips** the rest of this round and goes to the **next item** |

### `break`: Stop When Found

```python
products = ["Notebook", "Pen", "Pencil"]

for product in products:
    if product == "Pen":
        print("Found Pen!")
        break                # no need to check the rest
```

### `continue`: Skip an Item

Show only products that are **in stock**:

```python
for code, product in catalog.items():
    if product["stock"] == 0:
        continue             # skip products with no stock
    print(product["name"])
```

**Output:**
```
Notebook
Pen
```

---

## 7. Important Terms

| Term | Simple Meaning |
|---|---|
| **Loop** | Repeats a block of code |
| **`for` loop** | Goes through each item in a list, dictionary, or range |
| **`while` loop** | Repeats as long as a condition is True |
| **`.items()`** | Gives each key and value of a dictionary |
| **`.values()`** | Gives each value of a dictionary |
| **`range()`** | Gives a sequence of numbers |
| **`enumerate()`** | Gives the position number and the item together |
| **Infinite loop** | A loop that never stops |
| **`break`** | Stops the loop |
| **`continue`** | Skips to the next round of the loop |
| **Menu** | A list of options for the user to choose from |
| **Total** | A running sum, built by adding inside a loop |

---

## Today's Hands-On

1. Build a **menu** that keeps running, with these options:
   - List products
   - Find a product
   - Exit
2. Calculate the **total number of units in stock**.

Example output:
```
--- Store Menu ---
1. List products
2. Find a product
3. Exit
Choose an option: 1
1. NB-001 | Notebook | Rs 50 | Stock: 25
2. PN-001 | Pen | Rs 10 | Stock: 100
3. PC-001 | Pencil | Rs 5 | Stock: 0
```

## Today's Git Task

Commit and push:
- ✅ The working menu
- ✅ The stock calculation

```bash
git add .
git commit -m "Add store menu and stock calculation"
git push
```

---

## Day 6 Summary

- A **loop** repeats code, so we don't write the same line many times.
- **`for`** goes through each item: `for product in products:`.
- Use **`.items()`** to get both the code and details from a dictionary.
- **`range()`** gives numbers; **`enumerate()`** gives the position and item.
- **`while`** repeats while a condition is True. **`while True`** + **`break`** makes a menu.
- **`break`** stops a loop; **`continue`** skips to the next item.
- Calculate a **total** by starting at 0 and adding inside a loop.
