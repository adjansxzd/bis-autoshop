# BIS AutoShop — online shop for car parts

| | |
|---|---|
| **Lecture** | Friday 13:00–16:00 |
| **Live demo** | https://adjansxzd.pythonanywhere.com (PythonAnywhere) |
| **Group number and name** | 12 · Online Shop |
| **Team number** | 12 |
| **Project name** | BIS AutoShop (topic #11 "Online Shop": product catalogue, cart and order processing) |
| **Course** | Basics of Information Systems (INFT3107), KBTU |

## Team

| Student ID | GitHub | My contribution |
|---|---|---|
| 24B031632 | [adjansxzd](https://github.com/adjansxzd) | Application & development: Django REST API (accounts, JWT, Google sign-in, catalog, search, cart, checkout, order process, Kaspi QR demo payment), roles in the admin panel, connecting the Angular frontend to the API, security settings; AI-assisted, see [AI_USAGE.md](AI_USAGE.md) |
| 24B032154 | [dkonakbayev](https://github.com/dkonakbayev) | Data & database: `inventory` app — warehouses, stock balances, stock receipts, stock journal, suppliers table, checkout integration and warehouse tests (PRs #1–#3) |
| 24B031667 | [Aidanagit666](https://github.com/Aidanagit666) | Systems analysis & testing: checkout validation, 20 frontend unit tests, 8 last-item regression tests, test reports, mobile verification, AI Support Assistant with Ollama, 20 backend and 10 frontend AI tests |
| 24B031630 | [Altynbekoova](https://github.com/Altynbekoova) | Testing & analytics: server-side check of the price range in the catalog filter, cancelling outdated requests in the order search, 5 regression tests for filters and purchase history ([PR #5](https://github.com/adjansxzd/bis-autoshop/pull/5)) |
| 24B031995 | [Salauatov](https://github.com/Salauatov) | Architecture & security: _to be filled in by the student_ |

## What the system does

A driver picks their car once (make → model → year) and the shop shows **only parts that fit it**, with real stock. The driver adds parts to the cart (also as a guest), checks out with courier or pickup and pays with **Kaspi QR / card (demo)** or on delivery, then follows the order on a status timeline and can cancel it while it is new or paid. Shop staff work in one **admin panel with roles**: catalog CRUD, orders, warehouse receipts from suppliers, sales analytics.

**Aim:** a driver finds and orders a compatible, in-stock part in no more than 3 clicks, while the shop manages catalog, stock and orders in one role-based admin panel. Objectives, competitors, SWOT and diagrams: [`docs/`](docs/README.md).

## Status of the 4 demo components

| Component | Status | What is done | Code |
|---|---|---|---|
| **5+ functions** | ✅ Works | 1) car-first catalog with filters & sorting · 2) cart limited by stock (guest cart too) · 3) checkout: delivery + payment, Kaspi QR / card demo · 4) order page: status timeline, history, cancel → stock returns, order again · 5) registration, JWT sign-in, **Sign in with Google**, account & "My cars" · 6) reviews & ratings (buyers only) · 7) warehouse: stock receipts from suppliers, stock journal · 8) sales analytics · 9) 3D view of parts | [`orders/services.py`](src/backend/orders/services.py) · [`accounts/`](src/backend/accounts/) · [`inventory/`](src/backend/inventory/) · [`pages/`](src/frontend/src/app/pages/) |
| **Multi-language** | ✅ Works | English / Russian switch in the header, whole UI **and server error messages** (Django translations + `Accept-Language`), choice is remembered | [`i18n.service.ts`](src/frontend/src/app/core/i18n.service.ts) · [`locale/ru`](src/backend/locale/ru/LC_MESSAGES/django.po) |
| **Search** | ✅ Works | One search box over **3 entity types**: parts (name, SKU, OEM number), categories, car models; results page with groups | [`catalog/views.py` → `global_search`](src/backend/catalog/views.py) · [`pages/search`](src/frontend/src/app/pages/search/) |
| **Admin panel** | ✅ Works | Django admin with **roles** customer / manager / admin: CRUD for products, categories, brands, cars; orders ("Mark as shipped", cancel); warehouse & suppliers; review moderation; sales analytics; users & roles only for admin | [`accounts/models.py`](src/backend/accounts/models.py) · [`catalog/admin.py`](src/backend/catalog/admin.py) · [`orders/admin.py`](src/backend/orders/admin.py) · [`analytics/`](src/backend/analytics/) |

## How to run

**Tools:** Python 3.11+ (tested on 3.13), Node.js 20+ (npm 10), Git. Angular CLI comes with `npm install`.

### Windows (quick)

1. `setup_backend.bat` — first time only: creates `src/backend/.venv`, installs packages, creates the database, loads demo data from [`seed/`](seed/).
2. `start_backend.bat` → API http://127.0.0.1:8000/api/ (Swagger: `/api/docs/`, admin panel: `/admin/`).
3. `start_frontend.bat` → shop http://localhost:4200.

### Any OS (manual)

```bash
git clone https://github.com/adjansxzd/bis-autoshop.git && cd bis-autoshop
cp .env.example .env            # optional: local settings (works without it)

# backend
cd src/backend
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed           # demo data from seed/demo_data.json + demo accounts
python manage.py runserver

# frontend (second terminal)
cd src/frontend
npm install
npm start
```

**Demo accounts** (created by `seed`, local demo only — never use them on a real server):

| Login | Password | Role |
|---|---|---|
| `customer` | `demo12345` | customer (shop, cart, orders) |
| `manager` | `demo12345` | manager (admin panel without users) |
| `admin` | `demo12345` | admin (everything) |

**After `git pull`:** run `setup_backend.bat` again (or `pip install -r requirements.txt && python manage.py migrate`) and `npm install` in `src/frontend`.

### Deploy (public server)

Step-by-step for PythonAnywhere (free): [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md). `build_frontend.bat` builds the Angular site; Django then serves the shop, the API and the admin panel from one address.

### Tests

```bash
cd src/backend && python manage.py test        # 141 tests
cd src/frontend && npx ng test --watch=false   # 30 tests
```

## Repository structure

```
bis-autoshop/
├── src/
│   ├── backend/        Django 5.2 + DRF: accounts, catalog, orders, inventory, analytics
│   └── frontend/       Angular 20 (standalone components, signals)
├── seed/               demo data (demo_data.json) + how to load it
├── docs/               aim & objectives, competitors, SWOT, use-case / ER / architecture diagrams, API, security, tests
├── testing/            test reports, results and screenshots
├── .env.example        all settings with safe defaults (copy to .env; .env is git-ignored)
├── AI_USAGE.md         which AI tools we used, for what, and what we checked or changed
└── *.bat               Windows setup / start / build scripts
```

No passwords or API keys are stored in the repository. The Google OAuth **client ID** in `settings.py` is public by design (it is sent to every browser); there is no client secret.

## More

| Document | |
|---|---|
| [docs/01_AIM_AND_OBJECTIVES.md](docs/01_AIM_AND_OBJECTIVES.md) | problem, aim, 5 checkable objectives |
| [docs/02_COMPETITOR_ANALYSIS.md](docs/02_COMPETITOR_ANALYSIS.md) | Kaspi Магазин, Kolesa.kz, Armtek compared on named criteria |
| [docs/03_SWOT.md](docs/03_SWOT.md) | SWOT + the decision that follows |
| [docs/04_DIAGRAMS.md](docs/04_DIAGRAMS.md) | use-case, ER and architecture diagrams |
| [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) | how to put the project on PythonAnywhere |
| [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md) · [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) · [docs/SECURITY.md](docs/SECURITY.md) · [docs/TEST_PLAN.md](docs/TEST_PLAN.md) · [docs/API.md](docs/API.md) | requirements, architecture, security, test plan, API reference |

## AI Support Assistant

The shop includes an AI-powered customer support assistant
using Ollama and Qwen2.5:3b.

Features include product recommendations, budget filtering,
catalog compatibility, product comparisons, bilingual support,
responsive chat and manager contact guidance.

The AI model runs locally. Public LLM deployment is not configured.

Final verification: 141 backend tests and 30 frontend tests passed.
Production build passed.

See [AI Support Assistant documentation](docs/AI_SUPPORT_ASSISTANT.md).
