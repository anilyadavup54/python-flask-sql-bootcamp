# Day 10: Save and Load Product Data

## Today's Topics

1. What are we building today?
2. What is JSON?
3. Work with file paths using `pathlib`
4. Read and write files using `with`
5. Save and load JSON in Python
6. Handle missing or damaged files without overwriting good data
7. Important terms

---

## 1. What Are We Building Today?

**Project:** Inventory and Order Management System for a small store.

Right now, our catalog lives **only in memory**. When we sell 3 notebooks, the stock goes from 25 to 22.
But when we **close the program**, everything is **lost**. Next time, the stock is back to 25. ❌

Today, we will:
1. **Save** the catalog to a **JSON file**.
2. **Load** it again when the program **restarts**.
3. Handle a **missing file** and a file with **invalid data** safely.

```
 Program runs ──► sell 3 notebooks ──► SAVE to products.json
 Program restarts ──► LOAD from products.json ──► stock is still 22 ✅
```

---

## 2. What Is JSON?

**JSON (JavaScript Object Notation)** is a **text format for storing structured data**.

- It looks almost the **same as a Python dictionary**.
- It is plain text, so **humans can read it** and **any program can use it**.

### Python Dictionary vs JSON

**Python:**
```python
{"NB-001": {"name": "Notebook", "price": 50, "stock": 25, "active": True, "brand": None}}
```

**JSON file (`products.json`):**
```json
{
  "NB-001": {
    "name": "Notebook",
    "price": 50,
    "stock": 25,
    "active": true,
    "brand": null
  }
}
```

| Python | JSON |
|---|---|
| `dict` `{ }` | object `{ }` |
| `list` `[ ]` | array `[ ]` |
| `"text"` or `'text'` | `"text"` (**double quotes only**) |
| `True` / `False` | `true` / `false` (lowercase) |
| `None` | `null` |

> ⚠️ JSON is **strict**: only **double quotes**, and **no comma after the last item**. One small mistake makes the whole file **invalid**.

---

## 3. Work with File Paths Using `pathlib`

A **file path** is the **address of a file** on your computer.

```
Windows:   C:\Users\Ravi\store-inventory-system\data\products.json
Mac/Linux: /Users/ravi/store-inventory-system/data/products.json
```

Windows uses `\` and Mac/Linux use `/`. **`pathlib`** handles this for us, so our code works on **every computer**.

```python
from pathlib import Path

data_file = Path("data") / "products.json"     # data/products.json
print(data_file)
```

> The **`/`** joins folder and file names. It is **not** division here.

### Useful `Path` Features

| Code | What it gives | Example result |
|---|---|---|
| `Path(__file__).parent` | The folder where **this Python file** is saved | `.../store-inventory-system` |
| `path.exists()` | `True` if the file exists | `True` |
| `path.name` | The file name | `products.json` |
| `path.parent` | The folder containing the file | `data` |
| `path.parent.mkdir(exist_ok=True)` | Create the folder (no error if it already exists) | |

> We use `Path(__file__).parent` so the program always finds the `data` folder, **no matter where** it is started from.

---

## 4. Read and Write Files Using `with`

### Open a File

```python
with open(path, "r", encoding="utf-8") as file:
    text = file.read()
```

| Part | Meaning |
|---|---|
| `open(path, "r")` | Open the file |
| `"r"` | **Mode**: what we want to do with the file |
| `encoding="utf-8"` | Read and write all characters correctly (like ₹) |
| `as file` | Give the open file the name `file` |
| `with` | **Close the file automatically** when the block ends |

### File Modes

| Mode | Meaning | If the file exists | If the file is missing |
|---|---|---|---|
| `"r"` | **Read** | Reads it | ❌ Error |
| `"w"` | **Write** | ⚠️ **Deletes old content**, then writes | Creates a new file |
| `"a"` | **Append** (add to the end) | Adds to the end | Creates a new file |

### Why `with`?

An open file must be **closed** when we are done. Otherwise, data may not be saved correctly.

`with` **closes the file automatically**, even if an error happens. ✅

> **Think of `with` like a door that closes by itself** after you walk through.

---

## 5. Save and Load JSON in Python

Python has a built-in **`json`** module.

| Function | What it does |
|---|---|
| `json.dump(data, file)` | **Save**: Python data → JSON file |
| `json.load(file)` | **Load**: JSON file → Python data |

### Save

```python
import json

with open("products.json", "w", encoding="utf-8") as file:
    json.dump(catalog, file, indent=2)
```

> `indent=2` adds spaces so the file is **easy to read**.

### Load

```python
with open("products.json", "r", encoding="utf-8") as file:
    catalog = json.load(file)

print(catalog["NB-001"]["stock"])    # 25
```

---

## 6. Handle Missing or Damaged Files

Two things can go wrong when loading:

| Problem | Example | Error |
|---|---|---|
| **Missing file** | First time running, or file deleted | `FileNotFoundError` |
| **Damaged file** | Someone typed a wrong comma in the file | `json.JSONDecodeError` |

### Missing File: Start Empty

```python
if not path.exists():
    print("File not found. Starting with an empty catalog.")
    return {}
```

### Damaged File: Stop, Don't Overwrite

```python
try:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
except json.JSONDecodeError:
    raise ValueError("The file contains invalid data. Please fix or restore it.")
```

> ⚠️ **Why stop?** If the program started with an empty catalog and then **saved**, it would **overwrite** the file.
> All the products in the file would be **lost forever**. A damaged file can often be **fixed by hand**, so we **stop** and keep it safe.

### Save Safely

If the computer shuts down **while** saving, the file could be **half-written** and damaged.

**Safe saving in two steps:**
1. Write to a **temporary file** first (`products.tmp`).
2. When writing is **finished**, **replace** the real file with it.

```python
temp_path = path.with_suffix(".tmp")                 # products.tmp
with open(temp_path, "w", encoding="utf-8") as file:
    json.dump(catalog, file, indent=2)
temp_path.replace(path)                              # products.tmp → products.json
```

> If something goes wrong in step 1, the real file is **not touched**. ✅

### Summary of the Rules

| Situation | What our program does |
|---|---|
| File is **fine** | Load it ✅ |
| File is **missing** | Start with an **empty** catalog |
| File is **damaged** | **Stop** and show a message. **Never overwrite it.** |
| **Saving** | Write a temporary file first, then replace |

---

## 7. Important Terms

| Term | Simple Meaning |
|---|---|
| **JSON** | A text format for storing structured data; looks like a Python dictionary |
| **File path** | The address of a file on the computer |
| **`pathlib` / `Path`** | A built-in module for working with file paths on any computer |
| **`open()`** | Opens a file to read or write |
| **Mode (`"r"`, `"w"`, `"a"`)** | Read, write (replaces content), or append |
| **`with`** | Closes the file automatically when finished |
| **`encoding="utf-8"`** | Reads and writes all characters correctly |
| **`json.dump()`** | Saves Python data into a JSON file |
| **`json.load()`** | Loads data from a JSON file into Python |
| **`FileNotFoundError`** | The error when a file does not exist |
| **`json.JSONDecodeError`** | The error when a JSON file has invalid data |
| **Temporary file** | A short-term file used while saving safely |
| **Practice data** | Sample data used for learning, not real store data |

---

## Today's Hands-On

1. **Save** the catalog to `data/products.json`.
2. Sell a product, **close** the program, and **start it again**. Check that the stock is still updated.
3. Try a **missing file**: the program starts with an empty catalog.
4. Try a file with **invalid data**: the program stops and does **not** overwrite the file.

Example:
```
Choose an option: 3
Enter product code: NB-001
Enter quantity: 3
Sold 3 x Notebook. Total: Rs 150.00
Stock left: 22 (saved)

(restart the program)

Choose an option: 1
1. NB-001 | Notebook | Rs 50 | Stock: 22    ← still 22 ✅
```

## Today's Git Task

Commit and push:
- ✅ The file-handling functions (`storage.py`)
- ✅ The practice data (`data/products.json`)

```bash
git add .
git commit -m "Save and load catalog with JSON"
git push
```

---

## Day 10 Summary

- **JSON** is a text format that looks like a Python dictionary. It uses **double quotes**, `true`, `false`, and `null`.
- **`pathlib`** builds file paths that work on **every computer**.
- **`with open(...)`** opens a file and **closes it automatically**.
- **`json.dump()`** saves data; **`json.load()`** loads data.
- **Missing file** → start empty. **Damaged file** → stop, and **never overwrite** good data.
- **Save safely**: write a temporary file first, then replace the real file.
