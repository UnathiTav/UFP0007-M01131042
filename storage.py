"""Saving and loading equipment to/form a CSV file."""
import csv
from datetime import date
from models import Laptop, ArduinoKit, Camera

# Maps the text stored in the CSV to the class that should be created.
CLASS_MAP = {"Laptop": Laptop, "ArduinoKit": ArduinoKit, "camera": Camera}
FIELDS = ["kind", "asset_id", "name", "borrower", "due_date"]

def save_items(items, filename):
    """Write every item in the dictionary to a CSV file."""
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS)
        for item in items.values():
            due = item.due_date.isoformat() if item.due_date else ""
            writer.writerow([item.kind(), item.asset_id, item.name, 
                             item.borrower or "", due])



def row_to_item(row):
    """Turn one CSV row (a dict) into an object. Raises ValueError if bad."""
    cls = CLASS_MAP.get(row["kind"])
    if cls is None:
        raise ValueError(f"Unknown kind: {row['kind']}") 
    item = cls(row["asset_id"], row["name"]) 
    if row["borrower"]:
        item.restore_loan(row["borrower"], date.fromisoformat(row["due_date"])) 
        return item


def row_to_item(row):
    cls = CLASS_MAP.get(row["kind"])
    if cls is None:
        raise ValueError(f"Unknown kind: {row['kind']}")
    item = cls(row["asset_id"], row["name"]) 
    if row["borrower"]:
        item.restore_loan(row["borrower"], date.fromisoformat(row["due_date"]))
    return item

def load_items(filename):
    """Read the CSV and return a dict {asset_id: item}.
      A missing file gives an empty dict; bad rows are skipped with a warning."""
    items = {}
    try:
        with open(filename, newline="") as f:
            for line_no, row in enumerate(csv.DictReader(f), start=2):
                try:
                    item = row_to_item(row)
                    items[item.asset_id] = item
                except (ValueError, KeyError, TypeError) as err:
                    print(f"Warning: skipped line {line_no} ({err})")
    except FileNotFoundError:
        pass
    return items
                



