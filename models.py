from datetime import date, timedelta

class Equipment:
    def __init__(self, asset_id, name):
        self._asset_id = asset_id
        self.name = name
        self._borrower = None
        self._due_date = None

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value.strip()

    def loan_period_days(self):
        return 7

    def lend(self, borrower, today):
        if self._borrower is not None:
            raise ValueError("Item is already on loan")
        if not borrower.strip():
            raise ValueError("Borrower name required") 
        self._borrower = borrower.strip()
        self._due_date = today + timedelta(days=self.loan_period_days())

    def return_item(self):
        self._borrower = None
        self._due_date = None

    def is_overdue(self, today):
        return self._due_date is not None and today > self._due_date

    
    def describe(self):
        if self._borrower is None:
            status = "Ävailable"
        else:
            status = f"On loan to {self._borrower} (due {self._due_date})"
        return f"[{self._asset_id}] {self._name} - {status}"

    @property
    def asset_id(self):
        return self._asset_id

    @property
    def borrower(self):
        return self._borrower

    @property
    def due_date(self):
        return self._due_date

    def kind(self):
        return type(self).__name__

    def restore_loan(self, borrower, due_date):
        self._borrower = borrower.strip()
        self._due_date = due_date
    
class Laptop(Equipment):
    def loan_period_days(self):
        return 7

class ArduinoKit(Equipment):
    def loan_period_days(self):
        return 14

class Camera(Equipment):
    def loan_period_days(self):
        return 3                    
