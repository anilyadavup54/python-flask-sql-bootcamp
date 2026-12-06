# Day 14: Test Your Python Code

## Today's Topics

1. What are we building today?
2. What is testing? Why do we test?
3. Write simple tests with `pytest`
4. Assertions: compare expected and actual results
5. Test normal inputs, invalid inputs, and limit values
6. Fixtures: provided test setup helpers
7. Temporary files: test file loading safely
8. Find and fix a bug with tests
9. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

Until now, we checked our code by **running the program and looking** at the output.
Our project now has **many files and many features**. Checking everything by hand after every change is **slow**, and it is easy to **miss something**.

Today, we will:
1. Write **automatic tests** for:
   - **quantity checks**
   - **price conversion** (`to_money`)
   - **order totals**
   - **catalog loading** (JSON files)
2. **Find and fix a sample bug**, then run the tests again.
3. Add **instructions for running tests** to the README.

---

## 2. What Is Testing?

A **test** is a small piece of code that **checks if other code gives the right answer**.

```
 Test:  "to_money(500) should give 500.00"
           │
           ▼
   Run to_money(500)  ──►  500.00  ──►  ✅ PASS
                      ──►  500.0   ──►  ❌ FAIL
```

### Why Test?

| Without tests | With tests |
|---|---|
| Run the program and check by eye | One command checks **everything** |
| Takes many minutes | Takes **a second** |
| Easy to miss a broken feature | A broken feature shows **FAILED** |
| Afraid to change code | Change code **with confidence** |

> **Think of tests like a checklist** a pilot uses before every flight: same checks, every time, nothing forgotten.

---

## 3. Write Simple Tests with `pytest`

**`pytest`** is a popular package for testing Python code.
We already added it to **`requirements.txt`** on Day 9.

```bash
pip install -r requirements.txt
```

### Rules for `pytest`

| Rule | Example |
|---|---|
| Put tests in a **`tests`** folder | `tests/` |
| Test file names start with **`test_`** | `tests/test_money.py` |
| Test function names start with **`test_`** | `def test_to_money_whole_number():` |

### Let Tests Find Our Files: `pytest.ini`

Our test files are inside the `tests` folder, but our code (`money.py`, `validation.py`...) is in the **project folder**.
A small settings file in the **project folder** tells pytest where to look:

**`pytest.ini`**
```ini
[pytest]
pythonpath = .
testpaths = tests
```

| Setting | Meaning |
|---|---|
| `pythonpath = .` | Tests can import our files from the project folder (`.` means "this folder") |
| `testpaths = tests` | Look for tests in the `tests` folder |

### Your First Test

**`tests/test_money.py`**
```python
from decimal import Decimal

from money import to_money


def test_to_money_whole_number():
    assert to_money(500) == Decimal("500.00")
```

### Run the Tests

Run this in the **project folder**:

```bash
pytest
```

**Output:**
```
tests/test_money.py .                                 [100%]
======================= 1 passed in 0.02s =======================
```

| Command | What it does |
|---|---|
| `pytest` | Run all tests |
| `pytest -v` | Run all tests and show **each test name** (`-v` means verbose) |
| `pytest tests/test_money.py` | Run the tests in **one file** |

| Symbol | Meaning |
|---|---|
| `.` or `PASSED` | ✅ The test passed |
| `F` or `FAILED` | ❌ The test failed |

---

## 4. Assertions: Compare Expected and Actual Results

**`assert`** checks that something is **True**.

```python
assert actual == expected
```

- If it is **True** → nothing happens, the test **passes** ✅
- If it is **False** → the test **fails** ❌ and pytest shows both values

```python
def test_line_total():
    item = OrderItem("PR102", "Mouse", 500, 2)

    actual = item.line_total()
    expected = Decimal("1000.00")

    assert actual == expected
```

### When a Test Fails

```
    def test_line_total():
        item = OrderItem("PR102", "Mouse", 500, 2)
>       assert item.line_total() == Decimal("1200.00")
E       AssertionError: assert Decimal('1000.00') == Decimal('1200.00')
```

> pytest shows the **actual** value (`1000.00`) and the **expected** value (`1200.00`), and the **line** that failed.

### A Good Test Follows 3 Steps

| Step | Meaning | Example |
|---|---|---|
| **1. Arrange** | Prepare the data | `item = OrderItem("PR102", "Mouse", 500, 2)` |
| **2. Act** | Run the code being tested | `actual = item.line_total()` |
| **3. Assert** | Check the result | `assert actual == Decimal("1000.00")` |

---

## 5. Test Normal Inputs, Invalid Inputs, and Limit Values

Good tests check **three kinds** of input:

| Kind | Meaning | Example for quantity |
|---|---|---|
| **Normal** | Usual, correct values | `3` |
| **Invalid** | Wrong values that must be **rejected** | `-2`, `abc` |
| **Limit** | Values **at the edge** of what is allowed | `1` (smallest allowed), `0` (just outside) |

> **Bugs love limits!** Mistakes like `<` instead of `<=` only show up **at the edge**.

### Test a Normal Input

```python
def test_quantity_normal():
    check_order_quantity(3)        # no error means the test passes
```

### Test an Invalid Input: `pytest.raises`

When code **should raise an error**, use **`pytest.raises`**:

```python
import pytest


def test_quantity_negative_is_rejected():
    with pytest.raises(ValueError):
        check_order_quantity(-2)
```

> Read it as: **"I expect a `ValueError` inside this block."**
> If the error **happens** → ✅ pass. If **no error** happens → ❌ fail.

### Test the Limits

```python
def test_quantity_one_is_allowed():
    check_order_quantity(1)          # smallest allowed value


def test_quantity_zero_is_rejected():
    with pytest.raises(ValueError):
        check_order_quantity(0)      # just outside the allowed values
```

```
          ❌      ❌      ✅      ✅
  ...    -1       0       1       2     ...
                  ▲       ▲
           just outside   smallest allowed
                 (limits: test both!)
```

---

## 6. Fixtures: Provided Test Setup Helpers

Many tests need the **same starting data**, like a sample product. Writing it again in every test is repetitive.

A **fixture** is a function that **prepares data for tests**.

```python
import pytest


@pytest.fixture
def sample_product():
    """A sample product for tests."""
    return {"name": "Mouse", "price": 500, "stock": 50, "category": "Accessories"}


def test_product_price(sample_product):
    assert to_money(sample_product["price"]) == Decimal("500.00")
```

| Part | Meaning |
|---|---|
| `@pytest.fixture` | Marks the function as a fixture (this line is called a **decorator**) |
| `def sample_product():` | The fixture: returns the starting data |
| `def test_product_price(sample_product):` | Write the fixture's **name as a parameter**; pytest passes in the data |

> Each test gets a **fresh copy** of the fixture data. Changing it in one test does **not** affect other tests.

### Where to Put Shared Fixtures: `conftest.py`

Fixtures in **`tests/conftest.py`** can be used by **every test file**, with **no import needed**.
pytest finds this file automatically.

---

## 7. Temporary Files: Test File Loading Safely

Testing file loading with our **real** `data/products.json` is risky: a test could **change or delete real data**.

pytest gives a built-in fixture called **`tmp_path`**: a **new, empty, temporary folder** for each test. It is cleaned up automatically.

```python
import json


def test_load_good_file(tmp_path):
    # Arrange: create a temporary JSON file
    path = tmp_path / "products.json"
    path.write_text(json.dumps({"PR101": {"name": "Laptop"}}), encoding="utf-8")

    # Act
    products = read_json_file(path, {})

    # Assert
    assert products["PR101"]["name"] == "Laptop"
```

| Code | Meaning |
|---|---|
| `tmp_path` | A temporary folder (a `Path`, like on Day 10) |
| `tmp_path / "products.json"` | A file path inside the temporary folder |
| `path.write_text(...)` | Write text into the file (a short way, without `with open`) |

### Test Missing and Damaged Files

```python
def test_missing_file_gives_empty_data(tmp_path):
    products = read_json_file(tmp_path / "missing.json", {})
    assert products == {}


def test_damaged_file_is_rejected(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{ not valid json", encoding="utf-8")

    with pytest.raises(ValueError):
        read_json_file(path, {})
```

> Our real `data` folder is **never touched**. ✅

---

## 8. Find and Fix a Bug with Tests

### The Sample Bug

Someone changed `check_order_quantity`, and made a small mistake:

```python
def check_order_quantity(quantity: int) -> None:
    if quantity < 0:                       # ❌ bug: should be <= 0
        raise ValueError("Quantity must be a positive whole number.")
```

The program still **runs**. Nobody notices, until an order with **0 units** is saved.

### The Test Finds It

```
$ pytest
...
FAILED tests/test_validation.py::test_quantity_zero_is_rejected - Failed: DID NOT RAISE <class 'ValueError'>
=================== 1 failed, 14 passed in 0.05s ===================
```

The **limit test** for `0` failed. `DID NOT RAISE` means: **"I expected an error, but none happened."**

### Fix It and Run the Tests Again

```python
    if quantity <= 0:                      # ✅ fixed
```

```
$ pytest
=================== 15 passed in 0.04s ===================
```

### The Testing Cycle

```
 Write tests ──► Run pytest ──► FAILED? ──► Fix the code ──► Run pytest again
                     │                                            │
                     └──────────── All PASSED ✅ ◄─────────────────┘
```

> **Always run the tests again after a fix**, to make sure the fix works **and** nothing else broke.

### Instructions for Running Tests (README)

````markdown
## Run Tests

```bash
pip install -r requirements.txt
pytest -v
```
````

---

## 9. Important Terms

| Term | Simple Meaning |
|---|---|
| **Test** | Code that checks if other code gives the right answer |
| **`pytest`** | A package for writing and running tests |
| **Test file** | A file starting with `test_`, inside the `tests` folder |
| **`assert`** | Checks that something is True; if not, the test fails |
| **Expected result** | The answer the code **should** give |
| **Actual result** | The answer the code **really** gives |
| **Pass / Fail** | The test's result: correct ✅ or wrong ❌ |
| **`pytest.raises`** | Checks that the code raises a specific error |
| **Normal input** | A usual, correct value |
| **Invalid input** | A wrong value that must be rejected |
| **Limit value** | A value at the edge of what is allowed, like `0` and `1` |
| **Fixture** | A helper that prepares data for tests (`@pytest.fixture`) |
| **`conftest.py`** | A file for fixtures shared by all test files |
| **`tmp_path`** | A built-in fixture: a temporary folder for each test |
| **Bug** | A mistake in the code that gives a wrong result |

---

## Today's Hands-On

1. Write tests for:
   - **Quantity checks**: normal, invalid, and limit values
   - **Price conversion**: `to_money()`
   - **Order totals**: `OrderItem.line_total()` and the draft order total
   - **Catalog loading**: good, missing, and damaged files (using `tmp_path`)
2. **Fix the sample bug** found by the tests, and **run the tests again**.
3. Add **instructions for running tests** to the README.

```bash
pytest -v
```

## Today's Git Task

Commit and push:
- ✅ The tests
- ✅ The fixes
- ✅ The instructions for running tests

```bash
git add .
git commit -m "Add pytest tests, fix quantity bug, and add test instructions"
git push
```

---

## Day 14 Summary

- A **test** checks automatically that code gives the right answer.
- **pytest** finds files and functions starting with **`test_`** and runs them with one command: `pytest`.
- **`assert actual == expected`** compares results. **`pytest.raises`** checks that errors happen.
- Test **normal**, **invalid**, and **limit** values. Bugs often hide at the **limits**.
- **Fixtures** prepare shared test data. **`tmp_path`** gives a safe temporary folder for file tests.
- **Fix a bug, then run the tests again.**
