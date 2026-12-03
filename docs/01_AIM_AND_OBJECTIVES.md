# 1. Aim and objectives — BIS AutoShop

_Topic #11 "Online Shop" (product catalogue, cart and order processing) · Team 12_

## Problem and users

Drivers in Kazakhstan who buy car parts online often get a part that does not fit their car, because the same "brake pads" or "oil filter" exist in dozens of sizes. On classified sites they also have to phone sellers to find out whether a part is in stock. Small auto-parts shops have the opposite problem: orders come by phone and stock is kept in spreadsheets, so they sell parts they no longer have.

**Users:** drivers (guests and registered customers), shop managers, the shop administrator.

## Aim

Build a web shop where a driver picks their car once and finds and orders a compatible, in-stock part **in no more than 3 clicks**, while the shop manages catalog, stock and orders in **one admin panel with role-based access**.

## Objectives (each one can be checked in the demo or in the code)

| # | Objective | How to check it | Status |
|---|---|---|---|
| O1 | Car-first catalog: after choosing make → model → year, the catalog shows **only compatible parts**; ≥ 60 parts in ≥ 10 categories for ≥ 20 car models | Pick Toyota Camry 2020 → every card lists Camry in "Fits"; `seed/demo_data.json` has 69 parts, 12 categories, 22 cars | ✅ Done |
| O2 | Full order process: cart limited by real stock → checkout (courier / pickup, Kaspi QR / card demo / cash) → status timeline New → Paid → Shipped → Delivered, cancellation returns stock | Manual checklist steps 6–10 in `docs/TEST_PLAN.md`; `orders` tests | ✅ Done |
| O3 | Global search over **3 entity types** (parts incl. SKU and OEM number, categories, car models) | Search "camry" and "04465" → `/search` shows parts, categories and cars | ✅ Done |
| O4 | Admin panel with **3 roles** (customer / manager / admin): CRUD for the catalog, order statuses, warehouse receipts, sales analytics; users and roles only for admin | Sign in as `manager` and `admin`, compare menus; `AdminPanelRoleTests` | ✅ Done |
| O5 | Whole interface **and server error messages** in **English and Russian**, switchable without reload | EN/RU switch in the header; `test_error_messages_follow_the_site_language` | ✅ Done |

**Quality goal (applies to all objectives):** ≥ 100 automated tests pass (now 116 backend + 20 frontend), no secrets in the repository, and a new person can run the project with the README steps.

## How the aim is measured ("3 clicks")

1. "Show parts" after picking the car (the car is remembered) → 2. open a part (or "Add to cart" straight from the card) → 3. "Checkout". The product page also shows a green "Fits your Camry 2020" or a red "Does not fit" line, so a wrong part is visible before buying.

Related earlier class work: Lab 4 (stock requirements FR-01…FR-03, NFR-01/02, BR-01 — implemented as the stock limit in the cart) and Task 9 (first database design and the checkout transaction — implemented in `orders/services.py: place_order`).
