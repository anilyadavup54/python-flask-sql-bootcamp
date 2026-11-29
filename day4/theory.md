# Day 4: Store Multiple Values with Lists and Tuples

## Today's Topics

1. What are we building today?
2. What is a list?
3. Add, read, update, and remove items
4. Find items: positions, slices, and membership checks
5. What is a tuple?
6. Copying a list vs sharing the same list
7. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

Until now, we stored **one product** in a variable. But a store has **many products**.

```python
product1 = "Notebook"
product2 = "Pen"
product3 = "Pencil"     # ❌ too many variables!
```

Today, we will:
1. Store **many product names** in **one list**.
2. Store **fixed product details** in a **tuple**.
3. See what happens when we **edit a copied list**.

---

## 2. What Is a List?

A **list** stores **many values in one variable**, in order.

- Use **square brackets** `[ ]`.
- Separate items with **commas** `,`.

```python
products = ["Notebook", "Pen", "Pencil"]
print(products)        # ['Notebook', 'Pen', 'Pencil']
print(len(products))   # 3 (number of items)
```

> **Think of a list as a shopping list:** many items, in order, and you can add or remove items.

---

## 3. Add, Read, Update, and Remove Items

### Read an Item (by Position)

Like strings, list positions start at **0**.

```
 Item:      "Notebook"   "Pen"   "Pencil"
 Position:      0          1        2
```

```python
products = ["Notebook", "Pen", "Pencil"]

print(products[0])    # Notebook (first item)
print(products[-1])   # Pencil   (last item)
```

### Add an Item

```python
products.append("Eraser")     # add to the end
print(products)               # ['Notebook', 'Pen', 'Pencil', 'Eraser']
```

### Update an Item

```python
products[1] = "Blue Pen"      # change the item at position 1
print(products)               # ['Notebook', 'Blue Pen', 'Pencil', 'Eraser']
```

### Remove an Item

```python
products.remove("Pencil")     # remove by value
print(products)               # ['Notebook', 'Blue Pen', 'Eraser']
```

| Action | Code | What it does |
|---|---|---|
| **Read** | `products[0]` | Get the item at position 0 |
| **Add** | `products.append("Eraser")` | Add an item to the end |
| **Update** | `products[1] = "Blue Pen"` | Change the item at position 1 |
| **Remove** | `products.remove("Pencil")` | Remove an item by its value |

---

## 4. Find Items: Positions, Slices, and Membership Checks

### Positions

```python
products = ["Notebook", "Pen", "Pencil", "Eraser"]
print(products.index("Pencil"))    # 2 (position of "Pencil")
```

### Slices

Same as strings: `list[start:end]` → from `start` up to, but **not including**, `end`.

```python
print(products[0:2])   # ['Notebook', 'Pen']
print(products[2:])    # ['Pencil', 'Eraser']
```

### Membership Check: `in`

`in` checks **if an item is in the list**. The answer is `True` or `False`.

```python
print("Pen" in products)       # True
print("Stapler" in products)   # False
print("Stapler" not in products)   # True (not in = opposite of in)
```

> **Store example:** check if a product exists before selling it.

```python
if "Pen" in products:
    print("We sell pens.")
else:
    print("Product not found.")
```

---

## 5. What Is a Tuple?

A **tuple** is like a list, but it **cannot be changed** after it is created.

- Use **round brackets** `( )`.
- Use it for a group of values that **should not change**.

```python
product = ("NB-001", "Notebook", "Classmate")   # code, name, brand
print(product[0])    # NB-001
print(product[1])    # Notebook
```

### Trying to Change a Tuple

```python
product[1] = "Pen"   # ❌ Error: 'tuple' object does not support item assignment
```

> The **product code** and **brand** of a product should never change by mistake. A tuple protects them.

### List vs Tuple

| | List | Tuple |
|---|---|---|
| **Brackets** | `[ ]` | `( )` |
| **Can change?** | ✅ Yes | ❌ No |
| **Use for** | Values that change (product names, stock items) | Fixed values (product code, brand) |
| **Example** | `["Notebook", "Pen"]` | `("NB-001", "Notebook", "Classmate")` |

---

## 6. Copying a List vs Sharing the Same List

### Sharing the Same List (`=`)

```python
products = ["Notebook", "Pen"]
shared = products          # NOT a copy! Both names point to the SAME list

shared.append("Pencil")

print(products)   # ['Notebook', 'Pen', 'Pencil']  ← original also changed!
print(shared)     # ['Notebook', 'Pen', 'Pencil']
```

```
 products ──┐
            ├──► ["Notebook", "Pen", "Pencil"]   (one list)
 shared  ───┘
```

### Making a Real Copy (`.copy()`)

```python
products = ["Notebook", "Pen"]
copied = products.copy()   # a NEW, separate list

copied.append("Pencil")

print(products)   # ['Notebook', 'Pen']            ← original NOT changed ✅
print(copied)     # ['Notebook', 'Pen', 'Pencil']
```

```
 products ──► ["Notebook", "Pen"]             (list 1)
 copied   ──► ["Notebook", "Pen", "Pencil"]   (list 2)
```

| | `shared = products` | `copied = products.copy()` |
|---|---|---|
| **How many lists?** | **One** (two names) | **Two** separate lists |
| **Edit one → other changes?** | ✅ Yes | ❌ No |

> **Remember:** `=` does **not** copy a list. Use **`.copy()`** when you need a separate list.

---

## 7. Important Terms

| Term | Simple Meaning |
|---|---|
| **List** | Many values in one variable, in order; can be changed. Uses `[ ]` |
| **Item** | One value inside a list |
| **Position (index)** | The place number of an item, starting at 0 |
| **`.append()`** | Adds an item to the end of a list |
| **`.remove()`** | Removes an item by its value |
| **`.index()`** | Gives the position of an item |
| **Slice** | A part of a list, like `products[0:2]` |
| **`in`** | Checks if an item is in a list (`True` / `False`) |
| **Tuple** | Like a list, but cannot be changed. Uses `( )` |
| **`.copy()`** | Makes a new, separate copy of a list |
| **Sharing a list** | Two names pointing to the same list (`b = a`) |

---

## Today's Hands-On

1. Create a **list** of product names. Add, read, update, and remove items.
2. Create a **tuple** of fixed product details.
3. **Copy** the list, edit the copy, and check if the original list changed.

## Today's Git Task

Commit and push:
- ✅ The list examples
- ✅ The tuple examples

```bash
git add .
git commit -m "Add list and tuple examples"
git push
```

---

## Day 4 Summary

- A **list** stores many values in order and **can be changed**: `["Notebook", "Pen"]`.
- Use `.append()` to add, `[position]` to read or update, and `.remove()` to remove.
- Use **slices** to get a part of a list, and **`in`** to check if an item exists.
- A **tuple** stores values that **cannot be changed**: `("NB-001", "Notebook", "Classmate")`.
- `b = a` **shares** the same list. `b = a.copy()` makes a **separate** list.
