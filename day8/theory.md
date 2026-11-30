# Day 8: Check Input and Fix Errors

## Today's Topics

1. What are we building today?
2. Read an error message and find the line that caused it
3. Handle expected errors with `try` and `except`
4. Reject an invalid value with `ValueError`
5. Pause a program with a breakpoint to inspect its variables
6. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

Right now, if the user types `abc` as a quantity, our program **crashes**:

```
Enter quantity: abc
ValueError: invalid literal for int() with base 10: 'abc'
```

A real store program must **never crash** because of a typing mistake.

Today, we will:
1. Handle **invalid quantities** and **missing products** without crashing.
2. **Find and fix a bug** in a wrong total calculation.
3. Make sure **rejected input does not change the stock**.

---

## 2. Read an Error Message

When Python finds a problem, it stops and shows an **error message** (also called a **traceback**).

### Example

```python
price = 50
quantity = int("abc")
```

**Error message:**
```
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    quantity = int("abc")
ValueError: invalid literal for int() with base 10: 'abc'
```

### How to Read It

| Part | Meaning |
|---|---|
| `File "main.py"` | **Which file** has the problem |
| `line 2` | **Which line** caused the error |
| `quantity = int("abc")` | The **code** on that line |
| `ValueError` | The **type** of error |
| `invalid literal for int()...` | **What** went wrong |

> **Tip:** read the error message from the **bottom up**. The last line tells you **what** went wrong; the lines above tell you **where**.

### Common Errors

| Error | When it happens | Example |
|---|---|---|
| `ValueError` | The value is the wrong kind | `int("abc")` |
| `KeyError` | A dictionary key does not exist | `catalog["XY-999"]` |
| `NameError` | A variable name does not exist (often a typo) | `print(totl)` |
| `TypeError` | Using the wrong type together | `"5" + 3` |
| `SyntaxError` | The code is written wrongly | Missing `:` after `if` |
| `IndentationError` | The spaces at the start of a line are wrong | Code inside `if` not indented |

---

## 3. Handle Expected Errors with `try` and `except`

Some errors are **expected**. For example, users **will** type wrong values sometimes.
We can **catch** these errors and show a friendly message instead of crashing.

```python
try:
    quantity = int(input("Enter quantity: "))
    print(f"You entered {quantity}")
except ValueError:
    print("Please enter a whole number.")
```

| Keyword | Meaning |
|---|---|
| `try` | **Try** to run this code |
| `except ValueError` | **If** a `ValueError` happens, run this code **instead of crashing** |

**Output:**
```
Enter quantity: abc
Please enter a whole number.
```

### How It Works

```
 try:  run the code
   │
   ├── No error?  ──► skip the except part, continue ✅
   │
   └── Error?     ──► jump to except, show a message, continue ✅
```

> Always write the **error type** after `except` (like `except ValueError`).
> Catch only the errors you **expect**, so real bugs are not hidden.

### Ask Again Until the Input Is Valid

```python
while True:
    try:
        quantity = int(input("Enter quantity: "))
        break                         # valid → stop asking
    except ValueError:
        print("Please enter a whole number.")
```

---

## 4. Reject an Invalid Value with `ValueError`

Sometimes the value **is** a number, but it is still **wrong**. For example, `-5` or `0` units.
Python will not see this as an error, so **we** must check it.

We use **`raise`** to **create** an error ourselves, with a **clear message**:

```python
def check_quantity(quantity: int, stock: int) -> None:
    """Raise ValueError if the quantity is not valid."""
    if quantity <= 0:
        raise ValueError("Quantity must be more than 0.")
    if quantity > stock:
        raise ValueError(f"Only {stock} units available.")
```

Then we **catch** it with `try` and `except`:

```python
try:
    check_quantity(-5, 25)
except ValueError as error:
    print("Error:", error)      # Error: Quantity must be more than 0.
```

| Code | Meaning |
|---|---|
| `raise ValueError("message")` | **Create** an error with a clear message |
| `except ValueError as error:` | **Catch** the error and store it in `error` |
| `print(error)` | Show the message |

### Check First, Change Later

> ⚠️ **Rule:** do **all checks first**. Change the stock **only after** every check passes.

```python
def sell_product(product: dict, quantity: int) -> None:
    check_quantity(quantity, product["stock"])          # 1. check (may raise an error)
    product["stock"] = product["stock"] - quantity      # 2. change (only if the check passed)
```

If `check_quantity` raises an error, the function **stops**, and the stock line **never runs**.
So **rejected input never changes the stock**. ✅

---

## 5. Pause a Program with a Breakpoint

Some bugs do **not** show an error. The program runs, but gives a **wrong answer**.
To find these bugs, we **pause** the program and **look at the variables**.

A **breakpoint** is a mark on a line where the program will **pause**.

### Use a Breakpoint in VS Code

1. Click to the **left of a line number**. A **red dot** appears. This is the breakpoint.
2. Press **F5** (or **Run → Start Debugging**) and choose **Python File**.
3. The program **pauses** at the red dot.
4. Look at the **Variables** panel on the left to see the value of each variable.
5. Use the buttons at the top:

| Button | Key | What it does |
|---|---|---|
| **Continue** | F5 | Run until the next breakpoint |
| **Step Over** | F10 | Run **one line** and pause again |
| **Stop** | Shift + F5 | Stop debugging |

### Example: Find the Bug

This function should calculate an order total, but the answer is **wrong**:

```python
def calculate_order_total(items):
    for item in items:
        total = 0                                      # ❌ bug is here
        total = total + item["price"] * item["quantity"]
    return total

items = [
    {"price": 50, "quantity": 2},    # 100
    {"price": 10, "quantity": 3},    # 30
]
print(calculate_order_total(items))  # Expected 130, but shows 30!
```

Put a breakpoint on the `total = total + ...` line and press **F10** a few times. In the Variables panel you will see:

| Round | `total` before adding | Should be |
|---|---|---|
| 1 | 0 | 0 |
| 2 | **0** ❌ | 100 |

`total` goes back to **0** in every round, because `total = 0` is **inside** the loop.

**Fix:** move `total = 0` **before** the loop.

```python
def calculate_order_total(items):
    total = 0                                          # ✅ start once
    for item in items:
        total = total + item["price"] * item["quantity"]
    return total
```

---

## 6. Important Terms

| Term | Simple Meaning |
|---|---|
| **Error** | A problem that stops the program |
| **Error message (traceback)** | Shows the file, line, and type of error |
| **Bug** | A mistake in the code that causes an error or a wrong result |
| **Crash** | When a program stops suddenly because of an error |
| **`ValueError`** | An error for a value of the wrong kind or an invalid value |
| **`KeyError`** | An error for a dictionary key that does not exist |
| **`try` / `except`** | Try some code; if an expected error happens, handle it instead of crashing |
| **`raise`** | Create an error yourself, with a clear message |
| **Validation** | Checking that input is correct before using it |
| **Breakpoint** | A mark where the program pauses so you can inspect it |
| **Debugging** | Finding and fixing bugs |
| **Step Over** | Run one line at a time while debugging |

---

## Today's Hands-On

1. Handle **invalid quantities** (like `abc`, `0`, `-5`, or more than the stock) without crashing.
2. Handle **missing products** without crashing.
3. **Fix** the incorrect-total example using a breakpoint.
4. Check that **rejected input does not change the stock**.

Example output:
```
Enter product code (or 'exit'): NB-001
Enter quantity: abc
Error: Please enter a whole number.
Stock of Notebook: 25
Stock of Pen: 100
Stock of Pencil: 0

Enter product code (or 'exit'): NB-001
Enter quantity: 3
Sold 3 x Notebook.
Stock of Notebook: 22
Stock of Pen: 100
Stock of Pencil: 0
```

## Today's Git Task

Commit and push:
- ✅ The input checks
- ✅ The bug fixes

```bash
git add .
git commit -m "Add input checks and fix total bug"
git push
```

---

## Day 8 Summary

- Read an error message from the **bottom up**: **what** went wrong, then **where**.
- Use **`try` and `except`** to handle expected errors without crashing.
- Use **`raise ValueError("message")`** to reject an invalid value with a clear message.
- **Check first, change later**: rejected input must never change the stock.
- Use a **breakpoint** to pause the program and inspect variables to find bugs.
