# 4. Diagrams — BIS AutoShop

All pictures are generated from sources in [`diagrams/source/`](diagrams/source/) (the ER diagram is read from the real Django models, so it always matches the code).

## Use-case diagram

5 actors (Guest, Customer, Manager, Administrator, Google) · 19 use cases. A Customer can do everything a Guest can; an Administrator everything a Manager can.

![Use-case diagram](diagrams/use_case.png)

File: [`diagrams/use_case.png`](diagrams/use_case.png) · vector: [`diagrams/use_case.svg`](diagrams/use_case.svg)

## ER diagram

19 main tables in 4 groups (colors): **accounts** (blue), **catalog** (green), **orders** (orange), **inventory** (purple). Every table has a primary key `id` (PK); foreign keys (FK) are marked with the table they point to; crow's foot = "many", bar = "one", circle = "optional".

![ER diagram](diagrams/er_diagram.png)

File: [`diagrams/er_diagram.png`](diagrams/er_diagram.png) · vector: [`diagrams/er_diagram.svg`](diagrams/er_diagram.svg)

Key relationships:

| Relationship | Type | Meaning |
|---|---|---|
| Category → Product, Brand → Product | 1 : M | each part has one category and one brand |
| Product ↔ CarModel (`catalog_product_compatible_cars`) | M : N | "fits my car" compatibility |
| User → Order → OrderItem ← Product | 1 : M, M : 1 | an order has lines; each line keeps the price at the moment of purchase |
| Order → OrderEvent | 1 : M | status history (who changed what and when) |
| Warehouse + Product → WarehouseStock | M : N with quantity | stock balance (source of truth; `Product.stock` is a cache) |
| Supplier → StockReceipt → StockReceiptItem | 1 : M | goods received from suppliers |
| StockMovement | journal | every receipt, sale and return, linked to the order / receipt / user |

How it grew: our first design in Week 9 had 6 tables (CUSTOMERS, CATEGORIES, PRODUCTS, CART_ITEMS, ORDERS, ORDER_ITEMS) — [`diagrams/er_week9_first_design.png`](diagrams/er_week9_first_design.png). The current model adds car compatibility, brands, reviews, order history, warehouse and suppliers.

## Architecture

![Architecture](diagrams/architecture.png)

File: [`diagrams/architecture.png`](diagrams/architecture.png). Details: [ARCHITECTURE.md](ARCHITECTURE.md).
