# 3. SWOT analysis — BIS AutoShop

| **Strengths** (inside, helpful) | **Weaknesses** (inside, harmful) |
|---|---|
| • "Fits my car" catalog: every part is linked to compatible car models; the product page says "fits / does not fit" | • Small demo catalog: 69 parts, 22 car models — a real shop needs thousands |
| • Real stock: the cart and checkout never sell more than the warehouse has; every stock change is in a journal | • No VIN search yet (only make → model → year) |
| • Full order process online: delivery choice, Kaspi QR / card (demo), status timeline, cancel → stock back | • Payments are demo only (no real Kaspi Pay / bank integration) |
| • One admin panel with roles (manager / admin) for catalog, orders, warehouse, suppliers, analytics | • Free hosting (PythonAnywhere, SQLite): fine for a demo, not for real traffic |
| • EN/RU interface and server messages; Google sign-in; guest cart; 3D view of parts | • No Kazakh language yet; photos are illustrative (Wikimedia), not the shop's own |
| • 116 backend + 20 frontend automated tests | |

| **Opportunities** (outside, helpful) | **Threats** (outside, harmful) |
|---|---|
| • Kazakhstan's car fleet is old and big → steady demand for parts | • Kaspi Магазин already has VIN search and a huge audience |
| • Small shops still take orders by phone and keep stock in spreadsheets → they need a cheap ready system | • Cheaper sellers on marketplaces and classifieds win on price |
| • Kaspi QR / Kaspi Pay is the payment people trust → real integration is possible later | • Wrong compatibility data (our own mistakes in the catalog) would break trust in "fits my car" |
| • Partnerships with service stations (STO): they could order for their clients | • Customer data and accounts must be protected (passwords, tokens, personal data law) |

## Decision that follows

**We position BIS AutoShop as the "fit guarantee + real stock" shop for one small/medium parts store, not as a marketplace.** We will not compete with Kaspi on choice or with Kolesa on used parts; we compete on *the right part, actually in stock, ordered in 3 clicks*.

Actions, in order:

1. **Before the final (Week 15):** keep the demo stable, fix feedback from the end-term check, add the missing improvements from the plan in the group report (security weak point, documentation).
2. **Next version (if the project continued):** VIN search (decode the VIN to make/model/year with a public VIN decoder, then reuse our compatibility filter) — answers the main threat.
3. **Then:** real Kaspi Pay integration and a paid server with PostgreSQL — turns the weaknesses "demo payments" and "free hosting" into strengths. (The demo is already deployed: https://adjansxzd.pythonanywhere.com.)
4. **Always:** a manager checks compatibility data when adding parts (only managers can edit the catalog), to protect the "fits my car" promise.
