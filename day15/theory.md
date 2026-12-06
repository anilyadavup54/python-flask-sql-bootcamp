# Day 15: Finish the Python Version

## Today's Topics

1. What are we building today?
2. Connect the product catalog, draft orders, and file storage
3. Keep menu code separate from calculations and data checks
4. Improve unclear names and remove repeated code
5. Review changes with `git status` and `git diff`
6. Propose a change with a branch and a pull request
7. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

In 14 days, we built many parts: products, orders, files, CSV, draft orders, a class, and tests.
Today is the **last Python day**. We **finish** the Python version, so it is **clean**, **connected**, and **ready to use**.

Today, we will:
1. Run the **complete workflow**: **load products** → **prepare an order** → **save its summary**.
2. **Clean up** the code: clear names, no repeated code, menus separate from calculations.
3. Review our changes with **`git status`** and **`git diff`**.
4. Make **one small improvement** using a **branch** and a **pull request**.

> From **Day 16**, we start storing data in a **database** (SQL). A clean Python version makes that step much easier.

---

## 2. Connect the Product Catalog, Draft Orders, and File Storage

### The Complete Workflow

```
 1. LOAD          2. PREPARE              3. SAVE
 products.json ──► draft order ──────────► order summary file
 (storage.py)      (draft_orders.py)        (data/summaries/D1001.txt)
                   uses: products.py,
                         order_item.py,
                         money.py
```

| Step | What happens | Module |
|---|---|---|
| **1. Load** | Products, orders, and drafts are loaded from JSON files | `storage.py` |
| **2. Prepare** | Create a draft order and add products | `draft_orders.py`, `order_item.py` |
| **3. Save** | Save the order to JSON **and** write a readable **summary** file | `storage.py`, `draft_orders.py` |

### How Our Modules Connect

```
                     main.py  (menu: the only file we run)
                        │
   ┌──────────┬─────────┼──────────┬────────────┬───────────┐
   ▼          ▼         ▼          ▼            ▼           ▼
products   orders   draft_orders  reports   csv_files   storage
   │          │         │                                   │
   └──────────┴────┬────┴──── order_item ── money            │
                   ▼                                        ▼
              validation                              data/*.json
                   ▲
                   └── data.py (shared inventory, orders, drafts)
```

> Each module has **one job**. `main.py` only **connects** them through the menu.

### An Order Summary File

A **summary** is a **readable text file** about one order, for example to print or send to a customer.

**`data/summaries/D1001.txt`**
```
ORDER SUMMARY
Order ID: D1001
Created: 2026-12-07 10:30:45
Status: Draft

2 x Mouse @ Rs 500.00 = Rs 1000.00
3 x USB Cable @ Rs 200.00 = Rs 600.00

Total: Rs 1600.00
```

> JSON is for **the program**. A summary text file is for **people**.

---

## 3. Keep Menu Code Separate from Calculations and Data Checks

Our code has **two kinds** of functions:

| Kind | What it does | Uses `input()` / `print()`? | Example |
|---|---|---|---|
| **Menu function** | Talks to the user | ✅ Yes | `add_stock_menu()` |
| **Logic function** | Calculates, checks, and changes data | ❌ No | `add_stock(code, quantity)` |

### Mixed (Hard to Test and Reuse) ❌

```python
def add_stock_menu():
    code = input("Product Code: ")
    quantity = int(input("Quantity: "))
    product = inventory.get(code)
    if quantity <= 0:
        print("Error!")
    else:
        product["stock"] += quantity
        print("Done")
```

### Separate (Easy to Test and Reuse) ✅

```python
def add_stock(code: str, quantity: int) -> int:
    """Logic: check and change data. No input, no print."""
    product = get_product(code)
    check_order_quantity(quantity)
    product["stock"] += quantity
    return product["stock"]


def add_stock_menu() -> None:
    """Menu: ask the user, call the logic, show the result."""
    try:
        code = input("Product Code: ")
        quantity = get_positive_integer("Quantity Received: ")
        new_stock = add_stock(code, quantity)
        print("New Stock:", new_stock)
    except ValueError as error:
        print("Error:", error)
```

### Why Separate?

| Reason | Explanation |
|---|---|
| **Testing** | A test can call `add_stock("PR102", 5)` directly. It cannot type into `input()`. |
| **Reuse** | On **Day 23**, our **Flask** website will call the **same** `add_stock()`, with a web form instead of `input()`. |
| **Easy to read** | Each function does **one** job. |

> **Rule:** `input()` and `print()` belong **only** in menu functions.

---

## 4. Improve Unclear Names and Remove Repeated Code

### Unclear Names

Code is read **many more times** than it is written. A good name **explains itself**.

| Unclear ❌ | Clear ✅ | Why |
|---|---|---|
| `d` | `draft_order` | Says what it holds |
| `x` | `quantity` | Says what it means |
| `calc()` | `calculate_order_total()` | Says what it does |
| `check_quantity()` | `check_stock()` | We have **two** checks; the name should say this one checks **stock** |

> In our project, `check_quantity()` (is there enough **stock**?) and `check_order_quantity()` (is the quantity **positive**?) sound almost the same.
> Renaming `check_quantity()` to **`check_stock()`** removes the confusion.

### Repeated Code

If the **same code** appears in **many places**, a bug must be fixed **many times**. ❌

**Before:** this appears in `place_order`, `update_product`, `add_stock`, and `add_item_to_draft`:

```python
product = find_product(code)

if product is None:
    raise KeyError("Product not found.")
```

**After:** write it **once**, as a function:

```python
def get_product(code: str) -> dict:
    """Return the product for a code. Raise ValueError if it is not found."""
    product = find_product(code)

    if product is None:
        raise ValueError("Product not found.")

    return product
```

Now each place uses **one line**:

```python
product = get_product(code)
```

> This rule is called **DRY: Don't Repeat Yourself**.

### Refactoring

Improving the code **without changing what it does** is called **refactoring**.

> **How do we know nothing broke?** We run our **tests** from Day 14! ✅
> ```bash
> pytest -v
> ```

---

## 5. Review Changes with `git status` and `git diff`

Before every commit, **check what you changed**.

### `git status`: Which Files Changed?

```bash
git status
```

```
On branch main
Changes not staged for commit:
        modified:   products.py
        modified:   validation.py

Untracked files:
        summaries.py
```

| Word | Meaning |
|---|---|
| **modified** | An existing file was changed |
| **Untracked** | A **new** file that Git is not tracking yet |
| **Changes to be committed** | Files added with `git add`, ready to commit |

### `git diff`: What Exactly Changed?

```bash
git diff
```

```diff
-def check_quantity(product: dict, quantity: int) -> None:
+def check_stock(product: dict, quantity: int) -> None:
```

| Symbol | Meaning |
|---|---|
| `-` (red) | Line **removed** |
| `+` (green) | Line **added** |

| Command | Shows |
|---|---|
| `git status` | **Which** files changed |
| `git diff` | **What** changed (not yet added) |
| `git diff --staged` | What changed in files **already added** with `git add` |
| `git log --oneline` | A short list of past commits |

> Press **`q`** to exit a long `git diff` or `git log`.

---

## 6. Propose a Change with a Branch and a Pull Request

### What Is a Branch?

A **branch** is a **separate copy of your code** where you can try a change **without touching** the main code.

```
 main:      ●────●────●─────────────────●   (merged)
                       \               /
 branch:                ●────●────────●
                     (try a small improvement)
```

> **Think of a branch like a rough notebook:** try your idea there. If it works, copy it into the final notebook (`main`).

### What Is a Pull Request?

A **pull request (PR)** is a **request on GitHub** to **merge** a branch into `main`.
Others can **review** the change, **comment**, and **approve** it before it is merged.

### Step by Step

**1. Create a new branch and switch to it**
```bash
git switch -c show-stock-status
```

**2. Make the change, check it, and commit**
```bash
git status
git diff
pytest -v
git add .
git commit -m "Show stock status in the product list"
```

**3. Push the branch to GitHub**
```bash
git push -u origin show-stock-status
```

**4. Open a pull request on GitHub**
- Open your repository on GitHub.
- Click **"Compare & pull request"**.
- Write a short **title** and **description** of the change.
- Click **"Create pull request"**.

**5. Review and merge**
- Check the **"Files changed"** tab.
- Click **"Merge pull request"** → **"Confirm merge"**.

**6. Update your local `main`**
```bash
git switch main
git pull
```

| Command | What it does |
|---|---|
| `git branch` | List branches (`*` shows the current one) |
| `git switch -c <name>` | **Create** a new branch and switch to it |
| `git switch <name>` | Switch to an existing branch |
| `git push -u origin <name>` | Upload a branch to GitHub |
| `git pull` | Download the latest changes |

> Branch names use **lowercase words joined with `-`**, and describe the change: `show-stock-status`, `fix-total-bug`.

---

## 7. Important Terms

| Term | Simple Meaning |
|---|---|
| **Workflow** | The steps from start to finish: load → prepare → save |
| **Order summary** | A readable text file about one order |
| **Menu function** | A function that talks to the user with `input()` and `print()` |
| **Logic function** | A function that calculates, checks, or changes data; no `input()` or `print()` |
| **DRY** | Don't Repeat Yourself: write code once, reuse it |
| **Refactoring** | Improving code without changing what it does |
| **`git status`** | Shows which files changed |
| **`git diff`** | Shows exactly which lines changed |
| **Branch** | A separate copy of the code to try a change safely |
| **`main`** | The main branch, with the working code |
| **Pull request (PR)** | A request on GitHub to review and merge a branch into `main` |
| **Merge** | Combine a branch's changes into another branch |

---

## Today's Hands-On

1. Run the **complete workflow**:
   - **Load** products (start the program)
   - **Prepare** a draft order with several products
   - **Save** its **summary** file
2. **Clean up** the code:
   - Rename `check_quantity()` to **`check_stock()`**
   - Replace repeated "find or error" code with **`get_product()`**
   - Run **`pytest -v`** to check nothing broke
3. Review changes with **`git status`** and **`git diff`**.
4. Make **one small improvement** on a **branch**, and merge it with a **pull request**.

## Today's Git Task

Commit and push:
- ✅ The working Python application
- ✅ The updated instructions (README)

```bash
git status
git diff
git add .
git commit -m "Finish the Python version: clean code and order summaries"
git push
```

---

## Day 15 Summary

- The **complete workflow**: **load** products → **prepare** an order → **save** its summary.
- Keep **menu functions** (`input`, `print`) **separate** from **logic functions** (calculations and checks).
- Use **clear names** and **don't repeat yourself**. Improving code safely is **refactoring**; tests prove nothing broke.
- **`git status`** shows **which** files changed; **`git diff`** shows **what** changed.
- A **branch** lets you try a change safely; a **pull request** proposes merging it into `main`.
