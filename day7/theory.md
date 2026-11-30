# Day 7: Reuse Code with Functions

## Today's Topics

1. What are we building today?
2. What is a function?
3. Parameters and returned results
4. Pass arguments by position or by name
5. Default values
6. Local variables
7. `return` vs `print`
8. Function descriptions (docstrings) and type hints
9. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

Our menu is growing. Some code is **repeated** in many places, like finding a product or calculating a total.
If we need to change it, we must change it **everywhere**.

Today, we will:
1. Create **functions** to **find a product**, **check a quantity**, and **calculate a total**.
2. **Try** each function with different inputs.
3. **Update the menu** to use these functions.

---

## 2. What Is a Function?

A **function** is a **named block of code** that does **one job**. We write it **once** and **use it many times**.

> **Think of a function as a machine:** you put something **in** (input), it does a job, and gives something **out** (output).

```
   price, quantity  ──►  [ calculate_total ]  ──►  total
       (input)              (the job)            (output)
```

We already used functions made by Python: `print()`, `input()`, `len()`, `int()`.
Today, we **make our own**.

### Create and Use a Function

```python
def say_welcome():
    print("Welcome to our store!")

say_welcome()      # call (use) the function
say_welcome()      # use it again
```

| Part | Meaning |
|---|---|
| `def` | "**Define**": I am creating a function |
| `say_welcome` | The function's **name** |
| `()` | Brackets for inputs (empty here) |
| `:` and indent | The code **inside** the function |
| `say_welcome()` | **Calling** the function: run its code now |

> Defining a function does **not** run it. It runs only when you **call** it.

---

## 3. Parameters and Returned Results

### Parameters: Inputs to a Function

**Parameters** are the **names for the inputs**, written inside the brackets.

```python
def show_product(name, stock):
    print(f"{name}: {stock} units")

show_product("Notebook", 25)    # Notebook: 25 units
show_product("Pen", 100)        # Pen: 100 units
```

- `name` and `stock` are **parameters** (the names in the definition).
- `"Notebook"` and `25` are **arguments** (the actual values we pass in).

### `return`: Give Back a Result

`return` **sends a result back** to where the function was called.

```python
def calculate_total(price, quantity):
    return price * quantity

total = calculate_total(50, 3)   # total = 150
print(total)                     # 150
```

> After `return`, the function **stops**. Any code below it inside the function does not run.

---

## 4. Pass Arguments by Position or by Name

### By Position

Values are matched **in order**.

```python
calculate_total(50, 3)     # price = 50, quantity = 3
```

### By Name

Values are matched **by parameter name**. The order does not matter.

```python
calculate_total(quantity=3, price=50)    # same result: 150
```

> Passing by name makes code **easier to read**: you can see what each value means.

---

## 5. Default Values

A **default value** is used when **no value is given** for that parameter.

```python
def calculate_total(price, quantity=1):
    return price * quantity

print(calculate_total(50))       # 50   (quantity uses default 1)
print(calculate_total(50, 3))    # 150  (quantity = 3)
```

> Parameters **with** default values must come **after** parameters **without** them.

---

## 6. Local Variables

A variable created **inside** a function is a **local variable**. It exists **only inside** that function.

```python
def calculate_total(price, quantity):
    total = price * quantity    # 'total' is local
    return total

calculate_total(50, 3)
print(total)     # ❌ Error: name 'total' is not defined
```

To use the result outside, **store the returned value**:

```python
total = calculate_total(50, 3)
print(total)     # 150 ✅
```

> **Think of it like a room:** what happens inside the function **stays inside**, unless you `return` it.

---

## 7. `return` vs `print`

| | `print` | `return` |
|---|---|---|
| **What it does** | **Shows** a value on the screen | **Gives back** a value to the code |
| **Can we use the value later?** | ❌ No | ✅ Yes |

```python
def total_with_print(price, quantity):
    print(price * quantity)

def total_with_return(price, quantity):
    return price * quantity

a = total_with_print(50, 3)    # shows 150, but a = None ❌
b = total_with_return(50, 3)   # b = 150 ✅

print(b + 10)                  # 160 ✅ we can use it
```

> A function without `return` gives back **`None`**.
> **Rule:** use `return` when you need the result **later** (to save, compare, or calculate).

---

## 8. Function Descriptions and Type Hints

### Docstring: A Short Description

A **docstring** is a short description written as the **first line inside** a function, in **triple quotes** `"""..."""`.

```python
def calculate_total(price, quantity):
    """Return the total price for a quantity of a product."""
    return price * quantity
```

### Type Hints: Expected Inputs and Outputs

**Type hints** show **what type** each input should be, and what type the function **returns**.

```python
def calculate_total(price: float, quantity: int) -> float:
    """Return the total price for a quantity of a product."""
    return price * quantity
```

| Part | Meaning |
|---|---|
| `price: float` | `price` should be a decimal number |
| `quantity: int` | `quantity` should be a whole number |
| `-> float` | The function returns a decimal number |

> Type hints are only **notes for people**. Python does **not** stop you if you pass a different type.

---

## 9. Important Terms

| Term | Simple Meaning |
|---|---|
| **Function** | A named block of code that does one job |
| **`def`** | The keyword to create (define) a function |
| **Call** | Run a function, like `calculate_total(50, 3)` |
| **Parameter** | The name of an input in the function definition |
| **Argument** | The actual value passed to a function |
| **`return`** | Sends a result back from the function |
| **Positional argument** | Matched by order: `calculate_total(50, 3)` |
| **Keyword argument** | Matched by name: `calculate_total(price=50, quantity=3)` |
| **Default value** | Used when no value is given: `quantity=1` |
| **Local variable** | A variable that exists only inside a function |
| **Docstring** | A short description of a function, in `"""..."""` |
| **Type hint** | A note showing the expected type: `price: float` |

---

## Today's Hands-On

1. Create these functions:
   - `find_product`: find a product by its code
   - `check_quantity`: check if enough stock is available
   - `calculate_total`: calculate the total price
2. **Try each function** with several inputs.
3. **Update the menu** to use the functions.

## Today's Git Task

Commit and push:
- ✅ The functions
- ✅ The updated menu

```bash
git add .
git commit -m "Add functions and update menu"
git push
```

---

## Day 7 Summary

- A **function** is a named block of code: write once, use many times.
- Create it with **`def`**, and run it by **calling** it.
- **Parameters** are inputs; **`return`** gives back a result.
- Pass arguments **by position** or **by name**; use **default values** for optional inputs.
- Variables inside a function are **local**.
- **`print`** shows a value; **`return`** gives it back so we can use it.
- Add a **docstring** and **type hints** to explain the function.
