"""
Demo catalog for `python manage.py seed`, read from seed/demo_data.json at the repository root
(or from the folder in the SEED_DIR environment variable).

To add a product: add an object to "products" in seed/demo_data.json (car keys from "cars" in "fits")
and run `python manage.py seed` again. The names below keep the row layout the seed command and the
inventory tests use.
"""
import json
import os
from pathlib import Path

# src/backend/catalog/management/commands/seed_data.py -> repository root is 5 levels up
SEED_DIR = Path(os.environ.get("SEED_DIR") or Path(__file__).resolve().parents[5] / "seed")
_DATA = json.loads((SEED_DIR / "demo_data.json").read_text(encoding="utf-8"))

# slug, name EN, name RU, icon (frontend icon name)
CATEGORIES = [(c["slug"], c["name_en"], c["name_ru"], c["icon"]) for c in _DATA["categories"]]

# name, country
BRANDS = [(b["name"], b["country"]) for b in _DATA["brands"]]

# key: make, model, year from, year to
CARS = {k: (c["make"], c["model"], c["year_from"], c["year_to"]) for k, c in _DATA["cars"].items()}

# category slug: (description EN, description RU) with {name} and {brand} placeholders
DESCRIPTIONS = {k: (d["en"], d["ru"]) for k, d in _DATA["descriptions"].items()}

# sku, name EN, name RU, category slug, brand, price (KZT), opening stock, car keys, OEM numbers, specs
PRODUCTS = [
    (p["sku"], p["name_en"], p["name_ru"], p["category"], p["brand"], p["price"], p["opening_stock"],
     p["fits"], p["oem_numbers"], p["specs"])
    for p in _DATA["products"]
]

# Permanent suppliers (fictional): key, name, contact person, e-mail, prefix of opening receipt numbers
SUPPLIERS = [(s["key"], s["name"], s["contact_person"], s["email"], s["receipt_prefix"]) for s in _DATA["suppliers"]]

# Which supplier brings the opening stock of each category (every category slug must be here)
CATEGORY_SUPPLIER = dict(_DATA["category_supplier"])

# Demo reviewers (username, first name, last name) and reviews (sku, reviewer, stars, text)
DEMO_REVIEWERS = [(r["username"], r["first_name"], r["last_name"]) for r in _DATA["demo_reviewers"]]
DEMO_REVIEWS = [(r["sku"], r["reviewer"], r["stars"], r["text"]) for r in _DATA["demo_reviews"]]
