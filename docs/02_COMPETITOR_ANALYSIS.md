# 2. Competitor analysis — BIS AutoShop

We compared three real services where people in Kazakhstan buy car parts online. The criteria are the ones that matter for our problem ("will this part fit my car, is it in stock, can I order it now").

## Competitors

| Competitor | What it is | What they do well | Weak points (for our user) | How we are different |
|---|---|---|---|---|
| **Kaspi Магазин → Автотовары → Автозапчасти** (kaspi.kz) | Marketplace of many sellers inside the Kaspi.kz app | Huge choice; since Oct 2025 search by **VIN or part number** and "add my car from the state database"; Kaspi payment and installments everyone already uses | Many sellers: the same part has different prices, delivery terms and card quality per seller; a small shop is only one of many sellers there and pays commission | One shop, one stock: what you see is what the shop has; the shop keeps its own catalog, warehouse and order history in its own admin panel |
| **Kolesa.kz → Запчасти** | Classified ads (new and used parts) | Biggest choice of used and rare parts; filters by make, model, generation and city | No cart or online checkout: the buyer calls or messages the seller; many ads say availability must be checked with the manager; no order tracking | Stock is real and limited in the cart; checkout, payment (demo) and order status tracking online; the customer can cancel and stock returns automatically |
| **Armtek** (armtek.kz) | Large B2B parts distributor (warehouses in Almaty, Shymkent, Astana, Uralsk) with an online platform for partners | Real-time stock for partners, 1–2 day delivery, very wide range | Built for service stations and shops, not for a driver who wants one part for their own car | Made for the driver: pick the car once, see only parts that fit, simple checkout; the shop side (receipts from suppliers) is inside the same system |

## Comparison on named criteria

| Criterion | Kaspi Магазин | Kolesa.kz | Armtek | **BIS AutoShop** |
|---|:-:|:-:|:-:|:-:|
| Fits-my-car filter | ✓ (VIN / part number) | partly (make/model filters on ads) | partners only | ✓ (make → model → year) |
| Real stock shown and enforced in the cart | per seller | ✗ (call the seller) | ✓ (B2B) | ✓ |
| Online checkout and payment | ✓ | ✗ | ✓ (B2B) | ✓ (Kaspi QR / card **demo**) |
| Order status tracking + cancellation | ✓ | ✗ | ✓ (B2B) | ✓ (timeline, history, cancel → stock back) |
| Shop's own warehouse + supplier receipts | ✗ (seller's own systems) | ✗ | ✓ | ✓ |
| Interface languages | KZ / RU | KZ / RU | not checked | EN / RU (KZ planned) |
| 3D view of a part | ✗ | ✗ | ✗ | ✓ (5 parts) |

## What we learned

- The big players already solve **scale** (Kaspi, Kolesa) or **B2B** (Armtek). The gap for a small shop is a **single system** that gives drivers a fit guarantee and real stock, and gives staff catalog + warehouse + orders in one place.
- VIN search is the strongest competitor feature we do not have yet → it is the first item in our improvement plan (see `03_SWOT.md`).

**Sources:** [Kaspi Гид — choosing parts by car / VIN](https://guide.kaspi.kz/client/ru/shop/choice/q17919) · [Bizmedia.kz, 21 Oct 2025 — VIN search in Kaspi Магазин](https://bizmedia.kz/2025-10-21-v-kaspi-magazine-poyavilsya-poisk-avtozapchastej-po-vin-kodu/) · [Kolesa.kz — Запчасти](https://kolesa.kz/zapchasti) · [Nur.kz — ARMTEK in Kazakhstan (partner article)](https://www.nur.kz/society/2184912-kak-innovacionnye-resheniya-armtek-pomogayut-razvivatsya-ee-partneram-na-kazahstanskom-rynke-avtozapchastey/). Checked 3 Dec 2026.
