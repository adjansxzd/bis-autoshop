# BIS AutoShop — Testing Results

## Overview

- Project: BIS AutoShop
- Module: INFT3107
- Testing date: 2 December 2026

## Automated Testing Results

| Test suite | Total | Passed | Failed | Pass rate |
|---|---:|---:|---:|---:|
| Frontend unit tests | 20 | 20 | 0 | 100% |
| New backend regression tests | 8 | 8 | 0 | 100% |
| Existing backend tests | 108 | 108 | 0 | 100% |
| Total | 136 | 136 | 0 | 100% |

The individual testing contribution consists
of 28 new automated tests.

## Detailed Reports

- [Frontend Testing Report](FRONTEND_TEST_REPORT.md)
- [Backend Testing Report](BACKEND_TEST_REPORT.md)

## Automated Test Source Files

| File | New tests |
|---|---:|
| [Cart Page](../frontend/src/app/pages/cart/cart.spec.ts) | 10 |
| [Cart Service](../frontend/src/app/core/cart.service.spec.ts) | 6 |
| [Quantity Stepper](../frontend/src/app/shared/qty-stepper.spec.ts) | 4 |
| [Last Item Regression](../backend/orders/test_last_item.py) | 8 |
| Total | 28 |

## Frontend Code Coverage

Confirmed coverage from the final successful run:

| Metric | Coverage |
|---|---:|
| Statements | 31.09% |
| Branches | 18.66% |
| Functions | 21.25% |
| Lines | 32.31% |

## Manual Checkout Testing

| ID | Scenario | Result |
|---|---|---|
| MT-01 | Short phone number | PASS |
| MT-02 | Valid +7 phone number | PASS |
| MT-03 | Valid phone number beginning with 8 | PASS |
| MT-04 | Formatted phone number | PASS |
| MT-05 | Phone number containing letters | PASS |
| MT-06 | Empty phone number | PASS |
| MT-07 | Empty courier address | PASS |
| MT-08 | Pickup without address | PASS |

Manual checkout testing verified validation
and checkout button availability, not actual
order completion.

## Mobile Checkout Testing

The checkout interface was visually inspected
using Chrome mobile device emulation.

The following elements were inspected:

- Shopping cart layout.
- Delivery method selection.
- Phone and address input fields.
- Validation error messages.
- Payment method selection.
- Order total and checkout button.

Physical mobile device testing was not performed.

## Testing Evidence

- [Frontend test log](frontend_test_results.txt)
- [Backend regression test log](backend_last_item_results.txt)
- [Full backend test log](backend_full_results.txt)
- [Production build log](frontend_build_results.txt)
- [Screenshots](screenshots/)
- [Weekly reports](weekly_reports/)

## Remaining Verification

- Concurrent checkout requests.


## Conclusion

All 136 automated tests passed in the recorded
backend and frontend test runs.

The new testing contribution includes 28 automated
tests covering checkout validation, shopping cart
operations, quantity restrictions and last-item
inventory behavior.



## Final Production Build

- Build status: SUCCESS
- Build time: 5.894 seconds
- Initial bundle size: 587.13 kB
- Estimated transfer size: 142.48 kB

## Historical Weekly Reports

- [Week 11 - Testing Report](weekly_reports/Week_11_Testing_Report.pdf)
- [Week 12 - Admin and Mobile](weekly_reports/Week_12_Admin_and_Mobile_Report.pdf)
- [Week 13 - Testing and Bug Fix](weekly_reports/Week_13_Testing_and_Bug_Fix_Report.pdf)

These reports document earlier versions of the project.
Their results and implementation details may differ
from the current version.


## Screenshot Evidence

- [01 invalid short phone](screenshots/01_invalid_short_phone.png)
- [02 valid phone](screenshots/02_valid_phone.png)
- [03 valid phone prefix 8](screenshots/03_valid_phone_prefix_8.png)
- [04 formatted phone](screenshots/04_formatted_phone.png)
- [05 invalid phone letters](screenshots/05_invalid_phone_letters.png)
- [06 empty phone](screenshots/06_empty_phone.png)
- [07 empty delivery address](screenshots/07_empty_delivery_address.png)
- [08 pickup without address](screenshots/08_pickup_without_address.png)
- [09 mobile cart](screenshots/09_mobile_cart.png)
- [10 mobile checkout](screenshots/10_mobile_checkout.png)
- [11 mobile validation](screenshots/11_mobile_validation.png)
