# BIS AutoShop — Backend Testing Report

## 1. Project Information

- Project: BIS AutoShop
- Module: INFT3107
- Testing date: 2 December 2026
- Framework: Django 5.2
- Testing tools: Django REST Framework APITestCase
- Database: SQLite
- Testing type: Automated API regression testing

## 2. Testing Objectives

The purpose of this test suite is to verify the
correctness of the last-item purchase algorithm,
inventory management and order cancellation.

The main objectives are:

- Prevent purchases exceeding available stock.
- Prevent negative inventory balances.
- Verify stock reduction after successful checkout.
- Preserve the shopping cart after failed checkout.
- Restore inventory after order cancellation.
- Prevent duplicate stock restoration.

## 3. Test Summary

| Metric | Result |
|---|---:|
| New regression tests | 8 |
| Passed | 8 |
| Failed | 0 |
| Pass rate | 100% |
| Execution time | 1.069 seconds |

Source: [test_last_item.py](../backend/orders/test_last_item.py)

## 4. Last Item Test Cases

| ID | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| ST-01 | Add the last available item | HTTP 201; stock remains 1 | HTTP 201; stock remains 1 | PASS |
| ST-02 | Request quantity above available stock | HTTP 400; stock unchanged; no cart item | All assertions passed | PASS |
| ST-03 | Purchase the last available item | Stock becomes 0; one sale movement recorded | All assertions passed | PASS |
| ST-04 | Add a product after sellout | HTTP 400; stock remains 0 | HTTP 400; stock remains 0 | PASS |
| ST-05 | Two customers attempt to purchase one item sequentially | First succeeds; second rejected; only one order created | All assertions passed | PASS |
| ST-06 | Checkout after stock becomes unavailable | HTTP 400; no new order; cart preserved | All assertions passed | PASS |
| ST-07 | Cancel an order containing the last item | Stock restored to 1; product available again | All assertions passed | PASS |
| ST-08 | Repeat order cancellation | Stock remains 1; only one return movement | All assertions passed | PASS |

## 5. Algorithm Review

The existing inventory algorithm uses conditional
database updates to reduce stock only when the
requested quantity is available.

Order creation and inventory operations use
database transactions to protect data consistency.

The regression tests confirmed that the existing
algorithm behaves correctly in the tested scenarios.

No unnecessary modification of the stock deduction
algorithm was introduced.

## 6. Full Backend Regression Testing

After adding the eight new tests, the complete
backend test suite was executed.

| Metric | Result |
|---|---:|
| Existing tests | 108 |
| New tests | 8 |
| Total tests | 116 |
| Passed | 116 |
| Failed | 0 |
| Pass rate | 100% |
| Execution time | 24.565 seconds |
| Django system check issues | 0 |

## 7. How to Run the Tests

Activate the configured Python virtual environment
and install the backend dependencies.

Run the following commands from the project root:

```bash
cd backend
python manage.py check
python manage.py test orders.test_last_item -v 2
python manage.py test
```

Django creates an isolated test database and
destroys it after the test run.

## 8. Limitations

The two-customer test verifies sequential checkout
requests competing for the same available item.

Truly simultaneous checkout requests have not
yet been tested.

SQLite concurrency and database locking behavior
require separate verification.

Passing these tests does not guarantee the absence
of every possible inventory or concurrency defect.

## 9. Conclusion

All eight new last-item regression tests passed.

The complete backend suite also passed all
116 tests without failures.

The tested inventory operations, checkout rejection,
cart preservation and cancellation behavior
worked as expected.

