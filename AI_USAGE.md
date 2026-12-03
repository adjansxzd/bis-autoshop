# AI usage

The course allows AI tools if we say **what the AI produced, what we checked or changed, and how we tested it**. This file is the honest log. Every member adds their own rows.

## Tools

| Tool | Used by | Used for |
|---|---|---|
| **Claude** (Anthropic, Claude app / Cowork) | 24B031632 | Most of the application code (Django API, Angular pages), tests, documentation drafts, diagrams, debugging |
| **Figma AI** (Figma "First Draft") | 24B031632 | First visual draft of the shop design ("autoshop" Figma file) |
| **ChatGPT (GPT-6.2)** | 24B031667 | Code assistance, debugging, test design and documentation |
| **Ollama / Qwen2.5:3b** | 24B031667 | Local customer support model |
| _other members: add your tools here_ | | |

## Log — 24B031632 (application & development)

| Week | Part | What AI produced | What I checked or changed | How it was tested |
|---|---|---|---|---|
| 10 | Project skeleton (Django + Angular) | Models, first API endpoints, Angular catalog pages, seed data, 10 tests | Chose the "fits my car" idea for our topic. _Add what you changed yourself._ | `python manage.py test`; manual check in the browser and Swagger |
| 11 | Cart, several orders, stock limits | Stock check on quantity change, cancel → restock, cart and order pages, Make/Model/Year selector | _Add what you checked or changed._ | 16 API tests; manual: 2 orders, quantity stops at stock |
| 12 | Admin panel with roles on top of Daulet's warehouse | Role → staff/permissions sync, product and order admin, 12 admin tests | Pulled Daulet's `inventory` PRs first, so the admin works on top of his stock services. _Add more._ | 60 tests; signed in as manager / admin / customer |
| 13 | Customer account | Registration, profile, My cars, token refresh | _Add what you checked or changed._ | 67 tests; register → profile → 2 cars → checkout pre-filled |
| 14 | Catalog and order process | Photos, OEM numbers, specs, price filter, reviews; delivery & payment, order timeline, cancellation, reorder | _Add what you checked or changed._ | 87 tests; manual order → pay → cancel |
| 15 | Redesign from our Figma file | New styles and layout from the Figma draft | **Rejected the first version** (categories in 2–3 places, AI slogans like "the right part for your car", "shop by make") and asked for a simpler one: one place for categories, one car bar, calm cards. Checked the second version again before accepting it | Every page in the browser, light/dark theme |
| 15 | Photos | 12 category photos | **Found that 69 parts had only 12 photos that did not match the parts** → asked for a matching photo per part; AI used free-licensed Wikimedia Commons photos (credits in `docs/PHOTO_CREDITS.md`); 5 parts without an honest match show an icon | Opened the catalog and product pages |
| 15 | Kaspi QR (demo), guest cart, RU server errors, analytics, security, 3D | QR payment step (order number + amount only, no Kaspi branding), guest cart merged after sign-in, Django translations, sales analytics page, login rate limit + token rotation, 3D viewer and models | Asked for these features after reviewing what was still missing for the exam; ran the site and checked each flow | 108 tests; guest → sign in → Kaspi pay → Paid |
| 15 | Sign in with Google | Backend token check (`google-auth`), button, tests with a mocked token | The Google Cloud project and OAuth client were set up in **my** browser on my Google account; **I accepted Google's terms myself**; the client secret is not used and not stored | Real sign-in with my Google account on localhost; 4 tests |
| 15 | End-term structure and documents | Move to `src/` + `seed/`, README, competitor analysis, SWOT, use-case / ER / architecture diagrams (ER generated from our real models) | Gave the team number, lecture time and our earlier class tasks (Week 9 ERD, Lab 4 requirements) to reuse; pulled Aidana's commits first. _Check the competitors and SWOT and edit what you disagree with._ | 116 backend + 20 frontend tests after the move; `seed` on an empty database |

**Limits I know about:** the code works and is tested, but much of it was written by AI, so before the defence I must be able to explain the backend parts I present (`orders/services.py`, `accounts/views.py`, `accounts/google.py`, settings). Payments are demos. Product photos are illustrative.

## Log — other members

| Student ID | Part | What AI produced | What I checked or changed | How it was tested |
|---|---|---|---|---|
| 24B032154 | _fill in_ | | | |
| 24B031667 | Checkout validation, testing and AI assistant | Implementation drafts, test cases, debugging and documentation | Ran and reviewed the implementation, corrected validation, checked catalog results, responsive UI, provider failures and session reset | 28 earlier regression/unit tests, 30 new AI tests, 171 full-suite tests, manual browser checks and production build |
| 24B031630 | _fill in_ | | | |
| 24B031995 | _fill in_ | | | |
