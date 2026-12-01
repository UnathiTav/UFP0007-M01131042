# Test Plan - Lab Equipment Loans

Tests are run with: `py -m unittest -v`
Result of final run: 14 tests ran, all passed (OK).

| # | Type | Input | Expected result | Actual result | Pass/Fail |
|---|------|-------|-----------------|---------------|-----------|
| 1 | Normal | Lend a Laptop to "Asha" on 1 Dec 2026 | Due date is 8 Dec 2026 | Due date was 8 Dec 2026 | Pass |
| 2 | Normal | Check loan periods of Laptop, ArduinoKit, Camera | 7, 14 and 3 days | 7, 14 and 3 days | Pass |
| 3 | Normal | Lend a Laptop, then return it | Borrower is cleared (None) | Borrower was None | Pass |
| 4 | Boundary | Camera lent 1 Dec, checked on 4 Dec (the due date) | Not overdue | Not overdue (test was first named wrongly as a copy of test 5; renamed and fixed) | Pass |
| 5 | Boundary | Camera lent 1 Dec, checked on 5 Dec (day after due date) | Overdue | Overdue | Pass |
| 6 | Invalid | Lend with borrower name "   " (spaces only) | ValueError raised | ValueError raised | Pass |
| 7 | Invalid | Lend an item that is already on loan | ValueError raised | ValueError raised | Pass |
| 8 | Invalid | Create a Laptop with an empty name | ValueError raised | ValueError raised | Pass |
| 9 | Boundary | Check an item that is not on loan, in year 2030 | Not overdue | Not overdue | Pass |
| 10 | Normal | Save 2 items to CSV, then load them back | 2 items, loan details kept | 2 items loaded, borrower and due date kept | Pass |
| 11 | Boundary | Load from a file that does not exist | Empty dictionary, no crash | Empty dictionary returned | Pass |
| 12 | Invalid | Load a CSV with an unknown kind ("Toaster") | Bad row skipped, valid row loaded | Warning shown, only L1 loaded (first run failed because of a misspelled CSV header in the test; fixed) | Pass |
| 13 | Normal | Search "dell" when an item is named "Dell XPS" | 1 match (not case sensitive) | 1 match (first run failed: `search_items` called `view_items()` instead of `items.values()` in main.py; fixed) | Pass |
| 14 | Normal | Overdue list with one old loan and one new loan | Only the old loan is listed | Only the old loan listed | Pass |

## Bugs found and fixed

- **Test 13:** `search_items` in `main.py` raised `TypeError: view_items() missing 1 required positional argument`. The cause was calling `view_items()` instead of `items.values()`. Fixed and all tests re-run.
- **Test 12:** the CSV header written in the test was misspelled, so rows were skipped. Corrected the header to `kind,asset_id,name,borrower,due_date`.
- **Test 4:** the test was a duplicate of test 5 and had the wrong name. Replaced it with the correct boundary test.