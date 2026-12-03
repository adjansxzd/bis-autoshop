# AI Support Assistant

## Author

- Student ID: 24B031667
- GitHub: Aidanagit666
- Feature commit: 46cfc79

## Objective

Implement an intelligent customer support assistant
that helps customers discover automotive products,
compare prices, check catalog compatibility and
request human support.

## Technology Stack

- Django 5.2 and Django REST Framework
- Angular 20
- Ollama
- Qwen2.5:3b local language model
- SQLite product catalog

## Features

- AI-powered customer conversations
- Product search and budget filtering
- Selected-car compatibility filtering
- Product comparison tables
- Product cards with catalog prices and stock
- Direct navigation to product pages
- English and Russian support
- Light and dark themes
- Responsive mobile interface
- Conversation context
- New conversation, copy and feedback controls
- Manager contact option
- Delivery and order guidance
- Conversation reset on authentication changes

## Architecture

Angular Support Chat
    -> Support Service
    -> Django REST API
    -> Catalog Search and Validation
    -> Local Ollama LLM
    -> Validated Response
    -> Angular Chat Interface

API endpoint: POST /api/support/chat/

The backend retrieves relevant catalog products
before requesting an AI-generated response.
Returned product IDs are checked against the
server-selected candidates.

Delivery, order guidance and manager requests
also have deterministic response paths.

## Local Setup

Install and start Ollama using its official application.

Download the model:

    ollama pull qwen2.5:3b

Default configuration:

    OLLAMA_URL=http://127.0.0.1:11434
    OLLAMA_MODEL=qwen2.5:3b

Start the Django backend and Angular frontend
using the repository README instructions.

No external AI API key is required.

## Privacy and Reliability

- Request validation and rate limiting
- Limited conversation history
- Product ID validation
- Provider failure handling
- No AI-driven order modifications
- Conversation reset on sign-in and sign-out
- Cancellation of pending frontend subscriptions
- Instructions against requesting sensitive information

## Automated Testing

Final results after integration with origin/main:

| Test suite | Passed | Total |
|---|---:|---:|
| AI backend | 20 | 20 |
| AI frontend | 10 | 10 |
| Full backend | 141 | 141 |
| Full frontend | 30 | 30 |
| Combined full suites | 171 | 171 |

Backend execution time: 25.600 seconds.

Frontend coverage:

- Statements: 40.23%
- Branches: 20.00%
- Functions: 29.11%
- Lines: 42.77%

Production build: PASS.
Build time: 3.965 seconds.
Initial bundle: 614.79 kB.
Estimated transfer size: 147.47 kB.

Automated AI tests use mocked provider responses.
Live Ollama responses were checked separately.

## Manual Testing Evidence

- [Budget search](../testing/screenshots/AI_01_Budget_Search.png)
- [Product comparison](../testing/screenshots/AI_02_Comparison.png)
- [Dark mode](../testing/screenshots/AI_03_Dark_Mode.png)
- [Desktop comparison](../testing/screenshots/AI_05_Desktop_Comparison.png)
- [Manager support](../testing/screenshots/AI_06_Manager_Support.png)
- [Session privacy](../testing/screenshots/AI_07_Session_Privacy.png)

The first three screenshots were captured in mobile mode.
Conversation reset after logout was manually verified.

## Limitations

- Ollama must be running locally for generated responses.
- Public deployment of the LLM is not configured.
- AI responses may be incomplete or inaccurate.
- One budget-search response omitted a matching product.
- Catalog compatibility is not a guarantee of exact fit.
- Manager contact information is demonstration data.
- Product photos may be illustrative.
- Automated tests do not establish complete security
  or complete source-code coverage.
- Feedback controls are local to the chat session.
- Conversation history is not persisted by the chat UI.
- Frontend request cancellation does not guarantee
  cancellation of server-side model generation.

## Source Code

- src/backend/support/
- src/frontend/src/app/components/support-chat/
- src/frontend/src/app/core/support.service.ts

## Test Evidence

- testing/backend_ai_test_results.txt
- testing/frontend_ai_test_results.txt
- testing/backend_final_test_results.txt
- testing/frontend_final_test_results.txt
- testing/frontend_final_build_results.txt
