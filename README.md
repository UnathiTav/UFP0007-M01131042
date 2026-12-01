# UFP0007 Software Development Project

**Student number:** M01131042
**Option chosen:** Option B - Lab Equipment Loans

## What the program does

A menu-driven Python program that tracks lab equipment that students borrow
(laptops, Arduino kits and cameras). You can lend and return items and see
which loans are overdue. Data is saved to a CSV file and loaded again when the
program starts. All data in the program is made up.

## How to run it

1. Install Python 3.
2. Open a terminal in the project folder.
3. Run: `py main.py` (or `python main.py`)
4. Choose an option from the menu (1 to 8). Option 8 saves and exits.

## How to run the tests

Run: `py -m unittest -v`

The test plan and results are in `TEST_PLAN.md`.

## Files

| File | Purpose |
|------|---------|
| `models.py` | Classes: `Equipment` (parent) and `Laptop`, `ArduinoKit`, `Camera` (children) |
| `storage.py` | Saves and loads equipment to `equipment.csv` |
| `main.py` | Menu and user input |
| `test_equipment.py` | 14 unit tests |
| `TEST_PLAN.md` | Test plan with expected and actual results |

## Object-oriented design

- **Inheritance:** `Laptop`, `ArduinoKit` and `Camera` inherit from `Equipment`.
- **Polymorphism:** each child class overrides `loan_period_days()` (7, 14 and 3 days).
- **Encapsulation:** attributes are private (for example `_borrower`) and are
  changed only through methods that check the value.