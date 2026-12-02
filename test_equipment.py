import os
import tempfile
import unittest
from datetime import date
from models import Laptop, ArduinoKit, Camera
from storage import save_items, load_items
from main import search_items, overdue_items

TODAY = date(2026, 12, 1)


class TestModels(unittest.TestCase):
    def test_01_normal_lend_laptop_due_in_7_days(self):
        laptop = Laptop("L1", "Dell")
        laptop.lend("Asha", TODAY)
        self.assertEqual(laptop.due_date, date(2026, 12, 8))

    def test_02_polymorphism_loan_periods(self):
        periods = [Laptop("X", "n"). loan_period_days(), 
                   ArduinoKit("X", "n").loan_period_days(),
                   Camera("X", "n").loan_period_days()]
        self.assertEqual(periods, [7, 14, 3])

    def tespt_03_normal_return_clears_loan(self):
        laptop = Laptop("L1", "Dell")
        laptop.lend("Asha", TODAY)
        laptop.return_item()
        self.assertIsNone(laptop.borrower)

    def test_04_boundary_on_due_date_not_overdue(self):
        cam = Camera("C1", "Canon")
        cam.lend("Mike", TODAY)
        self.assertFalse(cam.is_overdue(date(2026, 12, 4)))

    def test_05_boundary_day_after_due_is_overdue(self):
        cam = Camera("C1", "Canon")
        cam.lend("Mike", TODAY)
        self.assertTrue(cam.is_overdue(date(2026, 12, 5)))

    def test_06_invalid_empty_borrower(self):
        with self.assertRaises(ValueError):
            Laptop("L1", "Dell").lend("  ", TODAY)

    def test_07_invalid_double_lend(self):
        laptop = Laptop("L1", "Dell")
        laptop.lend("Asha", TODAY)
        with self.assertRaises(ValueError):
            laptop.lend("Mike", TODAY)

    def test_08_invalid_empty_name(self):
        with self.assertRaises(ValueError):
            Laptop("L1", " ")

    def test_09_not_on_loan_never_overdue(self):
        self.assertFalse(Laptop("L1", "Dell").is_overdue(date(2030, 1, 1)))


class TestStorageAndSearch(unittest.TestCase):
    def setUp(self):
        self.path =os.path.join(tempfile.mkdtemp(), "t.csv")

    def test_10_save_and_load_round_trip(self):
        laptop = Laptop("L1", "Dell")
        laptop.lend("Asha", TODAY)
        save_items({"L1": laptop, "A1": ArduinoKit("A1", "Uno kit")}, self.path)
        loaded = load_items(self.path)
        self.assertEqual(len(loaded), 2)
        self.assertEqual(loaded["L1"].borrower, "Asha")
        self.assertEqual(loaded["L1"].due_date, date(2026, 12, 8))
        self.assertIsInstance(loaded["A1"], ArduinoKit)

    def test_11_load_missing_file_gives_empty(self):
        self.assertEqual(load_items(self.path), {})

    def test_12_load_skips_corrupt_row(self):
        with open(self.path, "w") as f:
            f.write("kind,asset_id,name,borrower,due_date\n"
                    "Toaster,T1,Bad,,\n"
                    "Laptop,L1, Dell,,\n")
        self.assertEqual(list(load_items(self.path)), ["L1"])

    def test_13_search_by_name_case_insensitive(self):
        items = {"L1": Laptop("L1", "Dell XPS")}
        self.assertEqual(len(search_items(items, "dell")), 1)

    def test_14_overdue_list(self):
        a = Laptop("L1", "A")
        b = Laptop("L2", "B")
        a.lend("X", date(2026, 11, 1))
        b.lend("Y", TODAY)
        self.assertEqual(overdue_items({"L1": a, "L2": b}, TODAY), [a])


if __name__ == "__main__":
    unittest.main(verbosity=2)

    


    



        

        