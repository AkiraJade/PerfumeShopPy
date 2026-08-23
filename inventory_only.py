import os
import sys

# Tuple for immutable categories
CATEGORIES = ("Men", "Women", "Unisex", "Luxury", "Perfume Oils")

# Tuple for UI configuration (WIDTH, BANNER_TITLE, SUBTITLE)
UI_CONFIG = (140, "WELCOME TO PERFUME SHOP INVENTORY SYSTEM", "PREMIUM FRAGRANCE COLLECTION")


# ==================== UI Utilities ==================== #
def clear_screen():
    """Clear terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def border(width=UI_CONFIG[0]):
    """Print top or bottom border line."""
    print("+" + "-" * (width - 2) + "+")


def center_with_border(text, width=UI_CONFIG[0]):
    """Print centered text inside side borders."""
    if len(text) >= width - 4:
        print("| " + text + " |")
        return
    total_padding = width - 2 - len(text)
    left = total_padding // 2
    right = total_padding - left
    print("|" + " " * left + text + " " * right + "|")


def show_banner():
    """Display top ASCII Art banner."""
    clear_screen()
    width = UI_CONFIG[0]
    border(width)
    center_with_border(" ____            __                      ____  _                 ", width)
    center_with_border("|  _ \\ ___ _ __ / _|_   _ _ __ ___   ___/ ___|| |__   ___  _ __  ", width)
    center_with_border("| |_) / _ \\ '__| |_| | | | '_ ` _ \\ / _ \\___ \\| '_ \\ / _ \\| '_ \\ ", width)
    center_with_border("|  __/  __/ |  |  _| |_| | | | | | |  __/___) | | | | (_) | |_) |", width)
    center_with_border("|_|   \\___|_|  |_|  \\__,_|_| |_| |_|\\___|____/|_| |_|\\___/| .__/ ", width)
    center_with_border("                                                           |_|    ", width)
    center_with_border("", width)
    center_with_border(UI_CONFIG[1], width)
    center_with_border(UI_CONFIG[2], width)
    border(width)


def pause():
    """Pause screen before clearing."""
    input("\nPress Enter to continue...")


# ==================== Data Utilities ==================== #
def get_initial_inventory():
    """
    Initialize starting inventory in memory using List of Dictionaries.
    Each item is a dictionary representing perfume details.
    """
    return [
        {"id": 1, "name": "Bleu de Chanel", "brand": "Chanel", "category": CATEGORIES[0], "price": 140.00, "quantity": 10},
        {"id": 2, "name": "Sauvage Elixir", "brand": "Dior", "category": CATEGORIES[0], "price": 160.00, "quantity": 5},
        {"id": 3, "name": "Baccarat Rouge 540", "brand": "MFK", "category": CATEGORIES[2], "price": 325.00, "quantity": 3},
        {"id": 4, "name": "Black Opium", "brand": "YSL", "category": CATEGORIES[1], "price": 130.00, "quantity": 0},
        {"id": 5, "name": "Royal Oud", "brand": "Creed", "category": CATEGORIES[3], "price": 445.00, "quantity": 4},
        {"id": 6, "name": "Arabian Amber Oil", "brand": "Attar", "category": CATEGORIES[4], "price": 85.00, "quantity": 12}
    ]


def get_next_id(inventory):
    """Dynamically get next available ID from the inventory list."""
    return max([item["id"] for item in inventory], default=0) + 1


def get_float(prompt):
    """Safely get a non-negative float input."""
    while True:
        try:
            val = float(input(prompt).strip())
            if val >= 0:
                return val
            print("Amount cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_int(prompt):
    """Safely get a non-negative integer input."""
    while True:
        try:
            val = int(input(prompt).strip())
            if val >= 0:
                return val
            print("Number cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter an integer.")


def get_yes_no(prompt):
    """Safely get y/n input, looping until a valid choice is entered."""
    while True:
        val = input(prompt).strip().lower()
        if val in ('y', 'yes'):
            return True
        if val in ('n', 'no', ''):
            return False
        print("Invalid input. Please enter 'y' or 'n'.")


def select_category():
    """Prompt user to choose a category dynamically from CATEGORIES tuple."""
    border()
    center_with_border("SELECT CATEGORY")
    border()
    for idx, cat in enumerate(CATEGORIES, 1):
        center_with_border(f"{idx}. {cat}")
    border()
    
    while True:
        choice = input(f"Choose category (1-{len(CATEGORIES)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Invalid choice. Try again.")


def display_menu(title, options):
    """Generic reusable function to display any bordered menu from a tuple/list of options."""
    clear_screen()
    border()
    center_with_border(title)
    border()
    for idx, option in enumerate(options, 1):
        center_with_border(f"{idx}. {option}")
    border()


# ==================== Inventory Functions ==================== #
def display_inventory_list(inventory):
    """Display all items in a formatted table inside borders."""
    header = f"{'ID':<4} | {'Name':<22} | {'Brand':<18} | {'Category':<14} | {'Price ($)':<10} | {'Stock Status':<14}"
    center_with_border(header)
    border()

    for i in inventory:
        qty = i.get("quantity", 0)
        stock_str = "OUT OF STOCK" if qty == 0 else str(qty)
        row = f"{i['id']:<4} | {i['name']:<22} | {i['brand']:<18} | {i['category']:<14} | ${i['price']:<9.2f} | {stock_str:<14}"
        center_with_border(row)


def add_item(inventory):
    """Add a new perfume item (Dictionary) into inventory (List)."""
    clear_screen()
    border()
    center_with_border("ADD NEW PERFUME")
    border()

    name = input("Enter Perfume Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        pause()
        return

    brand = input("Enter Brand Name: ").strip()
    category = select_category()
    price = get_float("Enter Price ($): ")
    quantity = get_int("Enter Quantity in Stock: ")

    new_item = {
        "id": get_next_id(inventory),
        "name": name,
        "brand": brand,
        "category": category,
        "price": price,
        "quantity": quantity
    }
    
    inventory.append(new_item)

    border()
    center_with_border(f"SUCCESS: '{name}' (ID: {new_item['id']}) Added!")
    border()
    pause()


def view_items(inventory):
    """View inventory items dynamically."""
    clear_screen()
    border()
    center_with_border("VIEW INVENTORY")
    border()

    if not inventory:
        center_with_border("Inventory is empty.")
        border()
        pause()
        return

    view_options = ("View All Items", "Filter by Category")
    for idx, opt in enumerate(view_options, 1):
        center_with_border(f"{idx}. {opt}")
    border()
    choice = input("Choose option: ").strip()

    items = inventory
    title = "ALL ITEMS"

    if choice == "2":
        selected_cat = select_category()
        items = [i for i in inventory if i.get("category") == selected_cat]
        title = f"CATEGORY: {selected_cat.upper()}"

    clear_screen()
    border()
    center_with_border(title)
    border()

    if not items:
        center_with_border("No items found.")
        border()
        pause()
        return

    display_inventory_list(items)
    border()
    pause()


def restock_item(inventory):
    """Restock an existing perfume item stock in dictionary."""
    while True:
        clear_screen()
        border()
        center_with_border("RESTOCK PERFUME ITEM")
        border()

        if not inventory:
            center_with_border("Inventory is empty.")
            border()
            pause()
            return

        display_inventory_list(inventory)
        border()

        item_id = get_int("Enter Item ID to restock (0 to return to menu): ")
        if item_id == 0:
            return

        item = next((i for i in inventory if i["id"] == item_id), None)

        if not item:
            print(f"No item found with ID {item_id}.")
            pause()
            continue

        current_qty = item.get("quantity", 0)
        print(f"\nItem: '{item['name']}' | Current Stock: {'OUT OF STOCK' if current_qty == 0 else current_qty}")
        added_qty = get_int("Enter quantity to add to stock (0 to cancel this item): ")

        if added_qty == 0:
            continue
        if added_qty < 0:
            print("Quantity to add must be positive.")
            pause()
            continue

        item["quantity"] = current_qty + added_qty

        border()
        center_with_border(f"SUCCESS: Restocked '{item['name']}'! New Stock: {item['quantity']}")
        border()
        pause()


def update_item(inventory):
    """Update existing perfume details inside dictionary."""
    while True:
        clear_screen()
        border()
        center_with_border("UPDATE PERFUME ITEM")
        border()

        if not inventory:
            center_with_border("Inventory is empty.")
            border()
            pause()
            return

        display_inventory_list(inventory)
        border()

        item_id = get_int("Enter Item ID to update (0 to return to menu): ")
        if item_id == 0:
            return

        item = next((i for i in inventory if i["id"] == item_id), None)

        if not item:
            print(f"No item found with ID {item_id}.")
            pause()
            continue

        border()
        center_with_border(f"UPDATING: {item['name']} (ID: {item['id']})")
        center_with_border("Press ENTER to keep current value")
        border()

        new_name = input(f"New Name [{item['name']}]: ").strip()
        if new_name:
            item["name"] = new_name

        new_brand = input(f"New Brand [{item['brand']}]: ").strip()
        if new_brand:
            item["brand"] = new_brand

        if get_yes_no(f"Change Category from '{item['category']}'? (y/N): "):
            item["category"] = select_category()

        while True:
            price_input = input(f"New Price [${item['price']:.2f}]: ").strip()
            if not price_input:
                break
            try:
                val = float(price_input)
                if val >= 0:
                    item["price"] = val
                    break
                print("Price cannot be negative.")
            except ValueError:
                print("Invalid price. Please enter a positive number.")

        while True:
            qty_input = input(f"New Quantity [{item['quantity']}]: ").strip()
            if not qty_input:
                break
            try:
                val = int(qty_input)
                if val >= 0:
                    item["quantity"] = val
                    break
                print("Quantity cannot be negative.")
            except ValueError:
                print("Invalid quantity. Please enter a positive integer.")

        border()
        center_with_border(f"SUCCESS: Item ID {item_id} updated!")
        border()
        pause()


def delete_item(inventory):
    """Delete a perfume item from inventory list."""
    clear_screen()
    border()
    center_with_border("DELETE PERFUME ITEM")
    border()

    if not inventory:
        center_with_border("Inventory is empty.")
        border()
        pause()
        return

    display_inventory_list(inventory)
    border()

    item_id = get_int("Enter Item ID to delete (0 to cancel): ")
    if item_id == 0:
        return

    item = next((i for i in inventory if i["id"] == item_id), None)

    if not item:
        print(f"No item found with ID {item_id}.")
        pause()
        return

    if get_yes_no(f"Are you sure you want to delete '{item['name']}'? (y/N): "):
        inventory.remove(item)
        border()
        center_with_border(f"Item ID {item_id} deleted successfully.")
        border()
    else:
        print("Deletion canceled.")

    pause()


# ==================== Main Program Loop ==================== #
def main():
    """Main application loop."""
    inventory = get_initial_inventory()
    options = (
        "Add Item",
        "View Items",
        "Restock Item",
        "Update Item Details",
        "Delete Item",
        "Exit"
    )

    while True:
        show_banner()
        border()
        center_with_border("INVENTORY MANAGEMENT")
        border()
        for idx, opt in enumerate(options, 1):
            center_with_border(f"{idx}. {opt}")
        border()

        choice = input(f"Choose option (1-{len(options)}): ").strip()
        if choice == "1":
            add_item(inventory)
        elif choice == "2":
            view_items(inventory)
        elif choice == "3":
            restock_item(inventory)
        elif choice == "4":
            update_item(inventory)
        elif choice == "5":
            delete_item(inventory)
        elif choice == "6":
            border()
            center_with_border("Thank you! Goodbye.")
            border()
            sys.exit(0)


if __name__ == "__main__":
    main()
