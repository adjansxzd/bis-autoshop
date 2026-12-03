# seed/ — demo data

| File | What it is |
|---|---|
| `demo_data.json` | The whole demo catalog: 12 categories, 24 brands, 22 car models, 69 parts (EN/RU names, prices in ₸, opening stock, compatible cars, OEM numbers, specs), 3 suppliers (fictional), demo reviews |

Load it into the database (from `src/backend`):

```bash
python manage.py migrate
python manage.py seed          # safe to run again; keeps what you added
python manage.py seed --reset  # wipes catalog, orders and stock first
```

The `seed` command (`src/backend/catalog/management/commands/seed.py`) reads this file and also:

- posts the opening stock as **stock receipts** from the suppliers, so every balance has a journal entry;
- attaches part photos from `src/backend/catalog/seed_images/` and 3D models from `src/backend/catalog/seed_models/` (credits: `docs/PHOTO_CREDITS.md`);
- creates the **demo accounts** below (local demo only — change or delete them on any real server).

| Login | Role | What it can do |
|---|---|---|
| `customer` | customer | shop, cart, orders, reviews |
| `manager` | manager | admin panel: catalog, orders, warehouse, suppliers, analytics |
| `admin` | admin | everything + users and roles |

The demo password is printed by `python manage.py seed` and written in the README "How to run" section.

## Adding a part

Add an object to `"products"` (use car keys from `"cars"` in `"fits"`, a category `slug`, a brand `name`) and run `python manage.py seed` again.

```json
{
  "sku": "BR-010", "name_en": "Rear brake pads", "name_ru": "Задние тормозные колодки",
  "category": "brakes", "brand": "Brembo", "price": 19900, "opening_stock": 10,
  "fits": ["camry", "rav4"], "oem_numbers": "04466-33200",
  "specs": [{"en": "Axle", "ru": "Ось", "value": "Rear / Задняя"}]
}
```
