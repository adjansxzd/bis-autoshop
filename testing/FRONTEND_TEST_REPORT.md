# BIS AutoShop — Frontend Testing Report

## 1. Project Information

- Project: BIS AutoShop
- Module: INFT3107
- Testing date: 2 December 2026
- Framework: Angular 20
- Testing tools: Jasmine, Karma, Chrome
- Testing type: Automated unit testing

## 2. Testing Objectives

The purpose of frontend testing is to verify:

- Phone number validation.
- Delivery address validation.
- Delivery cost calculation.
- Shopping cart operations.
- Product stock restrictions.
- Quantity input restrictions.

## 3. Test Summary

| Metric | Result |
|---|---:|
| Total tests | 20 |
| Passed | 20 |
| Failed | 0 |
| Pass rate | 100% |
| Test files | 3 |

## 4. Cart Page Tests

Source: [cart.spec.ts](../frontend/src/app/pages/cart/cart.spec.ts)

| ID | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| FT-01 | Valid phone number | Phone is accepted | Accepted | PASS |
| FT-02 | Formatted phone number | Phone is accepted | Accepted | PASS |
| FT-03 | Short phone number | Phone is rejected | Rejected | PASS |
| FT-04 | Phone containing letters | Phone is rejected | Rejected | PASS |
| FT-05 | Empty phone number | Phone is rejected | Rejected | PASS |
| FT-06 | Empty courier address | Address is rejected | Rejected | PASS |
| FT-07 | Complete delivery address | Address is accepted | Accepted | PASS |
| FT-08 | Pickup without address | Empty address is allowed | Allowed | PASS |
| FT-09 | Standard courier delivery | Delivery costs 1500 KZT | 1500 KZT | PASS |
| FT-10 | Order total of 50000 KZT | Free delivery | 0 KZT | PASS |

## 5. Cart Service Tests

Source: [cart.service.spec.ts](../frontend/src/app/core/cart.service.spec.ts)

| ID | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| FT-11 | Add product to guest cart | Product quantity equals 1 | Quantity equals 1 | PASS |
| FT-12 | Add two products costing 5000 KZT each | Total equals 10000 KZT | 10000 KZT | PASS |
| FT-13 | Remove product | Cart becomes empty | Cart is empty | PASS |
| FT-14 | Add last available item | One item is added | One item added | PASS |
| FT-15 | Exceed available stock | Error returned; quantity remains 1 | Error returned; quantity remains 1 | PASS |
| FT-16 | Add out-of-stock product | Error returned; cart remains empty | Error returned; cart remains empty | PASS |

## 6. Quantity Stepper Tests

Source: [qty-stepper.spec.ts](../frontend/src/app/shared/qty-stepper.spec.ts)

| ID | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| FT-17 | Enter valid quantity of 3 | Emit quantity 3 | 3 | PASS |
| FT-18 | Enter quantity of 0 | Clamp quantity to 1 | 1 | PASS |
| FT-19 | Enter quantity of 10 with stock limit 5 | Clamp quantity to 5 | 5 | PASS |
| FT-20 | Enter fractional quantity of 3.8 | Convert quantity to integer 3 | 3 | PASS |

## 7. Code Coverage

Results from the final coverage run on 2 December 2026:

| Coverage metric | Percentage | Covered / Total |
|---|---:|---:|
| Statements | 31.09% | 102 / 328 |
| Branches | 18.66% | 28 / 150 |
| Functions | 21.25% | 27 / 127 |
| Lines | 32.31% | 85 / 263 |

The test pass rate is 100%, but this does not mean
that the entire application has 100% code coverage.

## 8. Test Methodology

Angular TestBed was used to initialize components
and services in an isolated testing environment.

Mock services were used for authentication,
cart state, garage information and routing.

Guest cart tests isolated localStorage and restored
its previous state after each test.

Jasmine spies were used to verify error callbacks
and quantity change events.

## 9. How to Run the Tests

From the project root:

```bash
cd frontend
npm ci
npm test -- --watch=false --browsers=ChromeHeadless --code-coverage
```

Chrome must be installed on the testing machine.

## 10. Limitations

- Tests focus on checkout validation, guest cart
  operations and quantity restrictions.
- Mocked frontend tests do not verify live backend
  communication or actual order completion.
- Concurrent purchases are outside the scope
  of this frontend test suite.
- Full application coverage has not been achieved.
- Coverage figures were confirmed in the final test run.

## 11. Conclusion

All 20 automated frontend tests passed in the
recorded test run.

The tested validation rules, delivery calculations,
guest cart operations and quantity restrictions
behaved as expected.

