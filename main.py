"""Lab Equipment Loans - menu and user input."""
from datetime import date
from models import Laptop, ArduinoKit, Camera
from storage import load_items, save_items

DATA_FILE = "equipment.csv"
KINDS = {"1": Laptop, "2": ArduinoKit, "3": Camera}


def get_text(prompt):
    """keep asking until the user types something non-empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter something.")


def get_choice(prompt, valid):
    """keep askng until the answer is one of the valis options."""
    while True:
        value = input(prompt).strip()
        if value in valid:
            return value
        print(f"please chosose one of: {', '.join(valid)}") 


def find_item(items, asset_id):
    """return the item with this id, or None."""
    return items.get(asset_id)     


def search_items(items, text):
    """return a list of items whose name or borrower contains the text."""
    text = text.lower()
    return [i for i in items.values()
            if text in i.name.lower() or text in (i.borrower or "").lower()]


def overdue_items(items, today):
    """return a list of items that are overdue on the given date."""
    return [i for i in items.values() if i.is_overdue(today)]


def add_item(items):
    print("Type: 1) Laptop 2) Arduino kit 3) Camera")
    cls = KINDS[get_choice("Choose type: ", KINDS)]
    asset_id = get_text("Asset ID: ")
    if asset_id in items:
        print("That ID already exists.")
        return
    try:
        items[asset_id] = cls(asset_id, get_text("Name: "))
        print("Item added.")
    except ValueError as err:
        print("Error:", err)


def view_items(items):
    if not items:
        print("No equipment yet.")
    for item in items.values():
        print(item.describe())

def lend_item(items):
    item = find_item(items, get_text("Asset ID to Lend: "))
    if item is None:
        print("No such item.")
        return

    try:
        item.lend(get_text("Borrower name: "), date.today())
        print (f"Lent. Due back {item.due_date}.")
    except ValueError as err:
        print("Error:", err)


def return_item(items):
    item = find_item(items, get_text("Asset ID to return: "))
    if item is  None:
        print("No such item.")
    elif item.borrower is None:
        print("That item is not on loan.")
    else:
        item.return_item()
        print("Returned.")


def update_item(items):
    item = find_item(items, get_text("Asset ID to rename: "))
    if item is None:
        print("No such item.")
        return
    try:
        item.name = get_text("New name: ")
        print("Updated.")
    except ValueError as err:
        print("Error:", err)


def show_search(items):
    results = search_items(items, get_text("Search text: "))
    if not results:
        print("No matches.")
    for item in results:
        print(item.describe())


def show_overdue(items):
    results = overdue_items(items, date.today())
    if not results:
        print("No overdue loans.")
    for item in results:
        print(item.describe())


MENU = """
--- Lab Equipment Loans ---
1) Add item      5) Lend item
2) View all      6) Return item
3) Search        7) Show overdue
4) Rename item   8) Save and exit"""


def main():
    items = load_items(DATA_FILE)
    actions = {"1": add_item, "2": view_items, "3": show_search, "4": update_item,
               "5": lend_item, "6": return_item, "7": show_overdue}
    while True:
        print(MENU)
        choice = get_choice("Choose 1-8: ", [str(n) for n in range(1, 9)])
        if choice == "8":
            save_items(items, DATA_FILE)
            print("Saved. Goodbye!")
            break
        actions[choice](items)
        save_items(items, DATA_FILE)


if __name__ == "__main__":
    main()
