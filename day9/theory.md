# Day 9: Organize the Project Files

## Today's Topics

1. What are we building today?
2. Modules: split code into files
3. Import functions from your own files
4. Import Python's built-in modules
5. `if __name__ == "__main__"`: control how the program starts
6. Virtual environment: keep project packages separate
7. Install packages with `pip` and record them in `requirements.txt`
8. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

Our `menu.py` file is getting **long**. It has the catalog, the functions, and the menu, all in **one file**.
We also **copied** the same functions into different files. If we fix a bug in one, we must fix it everywhere.

Today, we will:
1. **Move** the catalog, order, and input-checking functions into **separate files**.
2. Run the whole application from **one starting file**: `main.py`.
3. Create a **virtual environment** and a **dependency file**.
4. Add **setup instructions** to the README.

---

## 2. Modules: Split Code into Files

A **module** is simply a **Python file** (`.py`) that contains **related functions**.

> **Think of modules like folders in a cupboard:** clothes in one, books in another. It is easy to find things.

### Our Project After Today

```
store-inventory-system/
├── catalog.py         # product data and product functions
├── orders.py          # order functions (total, sell)
├── validation.py      # input-checking functions
├── main.py            # the starting file: runs the menu
├── requirements.txt   # list of packages
├── README.md          # project description + setup instructions
└── .gitignore
```

| File | What goes inside |
|---|---|
| `catalog.py` | The catalog, `find_product`, `list_products` |
| `orders.py` | `calculate_total`, `sell_product` |
| `validation.py` | `read_quantity`, `check_quantity` |
| `main.py` | The menu. **This is the file we run.** |

> **Rule:** each file has **one job**. Related functions live together.

---

## 3. Import Functions from Your Own Files

**`import`** lets one file **use functions from another file**.

### Way 1: `from ... import ...`

```python
from catalog import find_product, list_products

product = find_product("NB-001")
```

- `catalog` is the **file name without `.py`**.
- Now we can use `find_product` directly.

### Way 2: `import ...`

```python
import catalog

product = catalog.find_product("NB-001")
```

- We write the **file name + dot + function name**.

| Way | Code | How to use |
|---|---|---|
| Import one function | `from catalog import find_product` | `find_product("NB-001")` |
| Import the whole file | `import catalog` | `catalog.find_product("NB-001")` |

> All files must be in the **same folder** for this simple import to work.

---

## 4. Import Python's Built-in Modules

Python comes with **many ready-made modules**. We just import them. No installation needed.

| Module | What it does | Example |
|---|---|---|
| `math` | Maths functions | `math.ceil(4.2)` → `5` (round up) |
| `random` | Random numbers | `random.randint(1, 10)` |
| `datetime` | Dates and times | `date.today()` → today's date |

```python
from datetime import date

print("Today:", date.today())      # Today: 2026-11-30
```

> We will learn more about dates on **Day 12**.

---

## 5. `if __name__ == "__main__"`

### The Problem

When you **import** a file, Python **runs all the code** in it.
If `catalog.py` had a menu or `print` lines at the bottom, they would run **every time** another file imports it. ❌

### The Solution

```python
def main():
    print("Store menu starts here")

if __name__ == "__main__":
    main()
```

| How the file is used | `__name__` is | Does `main()` run? |
|---|---|---|
| **Run directly**: `python main.py` | `"__main__"` | ✅ Yes |
| **Imported** by another file | The file name, like `"main"` | ❌ No |

> **In simple words:** "Run `main()` **only** if this file was started directly, not when it is imported."

> `__name__` has **two underscores** on each side.

---

## 6. Virtual Environment

### What Is a Package?

A **package** is code **written by other people** that we can download and use. For example, `pytest` (for testing) and `flask` (for web apps).

### The Problem

If all projects share **one** place for packages, they can **clash**.
Project A may need version 1 of a package, and project B may need version 2.

### The Solution: a Virtual Environment

A **virtual environment** is a **private folder of packages** for **one project**.

```
 Project A  ──►  .venv (its own packages)
 Project B  ──►  .venv (its own packages)
```

### Create and Activate It

Run these in the **project folder**:

```bash
python -m venv .venv               # create the virtual environment
```

```bash
.venv\Scripts\activate             # activate it (Windows)
source .venv/bin/activate          # activate it (Mac/Linux)
```

When it is active, you will see **`(.venv)`** at the start of the terminal line:

```
(.venv) C:\store-inventory-system>
```

```bash
deactivate                         # turn it off when you are done
```

> **VS Code:** press **Ctrl + Shift + P** → **Python: Select Interpreter** → choose the one with **`.venv`**.

> ⚠️ Never push `.venv` to GitHub. Add it to **`.gitignore`**.

---

## 7. Install Packages with `pip` and Record Them

### Install a Package

**`pip`** is Python's tool to **install packages**.

```bash
pip install pytest
```

> We will use `pytest` to test our code on **Day 14**.

### Record Packages in `requirements.txt`

A **dependency file** (`requirements.txt`) lists **all packages the project needs**.

```
pytest
```

Anyone can install all of them with **one command**:

```bash
pip install -r requirements.txt
```

| Command | What it does |
|---|---|
| `pip install pytest` | Install one package |
| `pip list` | Show installed packages |
| `pip install -r requirements.txt` | Install all packages in the file |

### Setup Instructions in the README

Add a **Setup** section to `README.md`, so anyone can run the project:

````markdown
## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux
pip install -r requirements.txt
```

## Run

```bash
python main.py
```
````

---

## 8. Important Terms

| Term | Simple Meaning |
|---|---|
| **Module** | A Python file with related functions |
| **`import`** | Use code from another file or module |
| **`from ... import ...`** | Import only specific functions |
| **Built-in module** | A module that comes with Python, like `math` or `datetime` |
| **Starting file** | The file you run to start the app (`main.py`) |
| **`__name__`** | A special variable: `"__main__"` when the file is run directly |
| **`if __name__ == "__main__"`** | Run this code only when the file is started directly |
| **Package** | Code written by others that you can install and use |
| **`pip`** | Python's tool to install packages |
| **Virtual environment (`.venv`)** | A private folder of packages for one project |
| **Activate** | Turn on the virtual environment |
| **Dependency file (`requirements.txt`)** | A list of packages the project needs |

---

## Today's Hands-On

1. Move functions into separate files:
   - **`catalog.py`**: catalog functions
   - **`orders.py`**: order functions
   - **`validation.py`**: input-checking functions
2. Run the application from **one starting file**: `main.py`.
3. Create a **virtual environment** and a **`requirements.txt`**.

```bash
python main.py
```

## Today's Git Task

Commit and push:
- ✅ The organized code
- ✅ The setup instructions (README)

```bash
git add .
git commit -m "Organize code into modules and add setup instructions"
git push
```

---

## Day 9 Summary

- A **module** is a Python file with **related functions**. Each file has **one job**.
- Use **`import`** to use functions from your own files and Python's built-in modules.
- **`if __name__ == "__main__"`** runs code **only** when the file is started directly.
- A **virtual environment** keeps each project's packages **separate**.
- Install packages with **`pip`** and record them in **`requirements.txt`**.
