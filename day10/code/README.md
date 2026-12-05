# Inventory and Order Management System

A program that helps a small store keep track of its products, stock, and customer orders.

## Project Files

| File | What it contains |
|---|---|
| `main.py` | The starting file: shows the main menu |
| `data.py` | Shared inventory and order history (filled from the JSON files) |
| `validation.py` | Safe input functions and quantity checks |
| `products.py` | Display, search, add, update, and delete products |
| `orders.py` | Place, view, cancel, and return orders |
| `reports.py` | Sales report |
| `storage.py` | Save and load products and orders (JSON files) |
| `data/products.json` | Practice product data |
| `data/orders.json` | Saved orders (starts empty) |
| `data/broken_products.json` | A damaged file, for practice |
| `file_practice.py` | Tries a good, a missing, and a damaged file |
| `requirements.txt` | Packages the project needs |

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
