import datetime
import os
import sys

# Tuple for immutable categories
CATEGORIES = ("Men", "Women", "Unisex", "Luxury", "Perfume Oils")

# Tuple for UI configuration (WIDTH, BANNER_TITLE, SUBTITLE)
UI_CONFIG = (140, "WELCOME TO PERFUME SHOP MANAGEMENT SYSTEM", "PREMIUM FRAGRANCE COLLECTION")


# ANSI Color Codes
COLOR_RESET = "\033[0m"
COLOR_MAIN = "\033[38;2;146;131;116m"     # Gruvbox Warm Sand/Muted Brown for borders (low-strain, distinct)
COLOR_SUCCESS = "\033[38;2;184;187;38m"   # Gruvbox Soft Lime Green for success
COLOR_ERROR = "\033[38;2;251;73;52m"      # Gruvbox Warm Coral Red for errors
COLOR_QUOTE = "\033[38;2;211;134;155m"     # Gruvbox Faded Lavender/Purple for quotes & prompts
COLOR_YELLOW = "\033[38;2;250;189;47m"     # Gruvbox Warm Golden Amber for headers & banners (stands out!)


# ==================== UI Utilities ==================== #
def clear_screen():
    """Clear terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def border(width=UI_CONFIG[0], color=COLOR_MAIN):
    """Print top or bottom border line."""
    print(f"{color}+{'-' * (width - 2)}+{COLOR_RESET}")


def center_with_border(text, width=UI_CONFIG[0], text_color="", border_color=COLOR_MAIN):
    """Print centered text inside side borders with optional color."""
    if len(text) >= width - 4:
        content = text_color + text + COLOR_RESET if text_color else text
        print(f"{border_color}|{COLOR_RESET} {content} {border_color}|{COLOR_RESET}")
        return
    total_padding = width - 2 - len(text)
    left = total_padding // 2
    right = total_padding - left
    content = text_color + text + COLOR_RESET if text_color else text
    print(f"{border_color}|{COLOR_RESET}" + " " * left + content + " " * right + f"{border_color}|{COLOR_RESET}")


def print_success(msg):
    """Print formatted success message with green color."""
    print(f"{COLOR_SUCCESS}{msg}{COLOR_RESET}")


def print_error(msg):
    """Print formatted error message with red color."""
    print(f"{COLOR_ERROR}{msg}{COLOR_RESET}")


def print_main(msg):
    """Print formatted main message with quote/frost teal color."""
    print(f"{COLOR_QUOTE}{msg}{COLOR_RESET}")


def show_banner():
    """Display top ASCII Art banner."""
    clear_screen()
    width = UI_CONFIG[0]
    border(width, COLOR_MAIN)
    center_with_border("      ( )                                                                                ", width, COLOR_YELLOW)
    center_with_border("     (   )                                                                               ", width, COLOR_YELLOW)
    center_with_border("    [=====]                                                                              ", width, COLOR_YELLOW)
    center_with_border("    /  _  \\     _                      __   ____             __                           ", width, COLOR_YELLOW)
    center_with_border("   /  / \\  \\   | |   _   _ _ __ ___   /_/  |  _ \\ __ _ _ __ / _|_   _ _ __ ___  ___       ", width, COLOR_YELLOW)
    center_with_border("  |  |   |  |  | |  | | | | '_ ` _ \\ / _ \\ | |_) / _` | '__| |_| | | | '_ ` _ \\/ __|      ", width, COLOR_YELLOW)
    center_with_border("  |  |___|  |  | |__| |_| | | | | | |  __/ |  __/ (_| | |  |  _| |_| | | | | | \\__ \\      ", width, COLOR_YELLOW)
    center_with_border("  |         |  |_____\\__,_|_| |_| |_|\\___| |_|   \\__,_|_|  |_|  \\__,_|_| |_| |_|___/      ", width, COLOR_YELLOW)
    center_with_border(" \\_________/                                                                            ", width, COLOR_YELLOW)
    center_with_border("", width)
    center_with_border(UI_CONFIG[1], width, COLOR_YELLOW)
    center_with_border(UI_CONFIG[2], width, COLOR_YELLOW)
    center_with_border("", width)
    center_with_border('"Perfume is the indispensable complement to the personality of women and men, the finishing touch on a dress." — Christian Dior', width, COLOR_QUOTE)
    border(width, COLOR_MAIN)


def pause():
    """Pause screen before clearing."""
    input(f"\n{COLOR_QUOTE}Press Enter to continue...{COLOR_RESET}")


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


def show_add_item_header(width=UI_CONFIG[0]):
    """Display the add perfume ASCII banner/header (Add a Scent)."""
    border(width)
    center_with_border(r"    _       _     _           ____                 _   ", width, COLOR_YELLOW)
    center_with_border(r"   / \   __| | __| |   __ _  / ___|  ___ ___ _ __ | |_ ", width, COLOR_YELLOW)
    center_with_border(r"  / _ \ / _` |/ _` |  / _` | \___ \ / __/ _ \ '_ \| __|", width, COLOR_YELLOW)
    center_with_border(r" / ___ \ (_| | (_| | | (_| |  ___) | (_|  __/ | | | |_ ", width, COLOR_YELLOW)
    center_with_border(r"/_/   \_\__,_|\__,_|  \__,_| |____/ \___\___|_| |_|\__|", width, COLOR_YELLOW)
    border(width)


def add_item(inventory):
    """Add a new perfume item (Dictionary) into inventory (List)."""
    while True:
        clear_screen()
        width = UI_CONFIG[0]
        show_add_item_header(width)
        center_with_border("CURRENT INVENTORY", width, COLOR_YELLOW)
        border(width)

        if not inventory:
            center_with_border("Inventory is empty.", width)
            border(width)
        else:
            display_inventory_list(inventory)
            border(width)

        center_with_border("ADD NEW PERFUME", width, COLOR_YELLOW)
        border(width)

        name = input("Enter Perfume Name (0 to cancel): ").strip()
        if name == '0':
            return
        if not name:
            print_error("Name cannot be empty.")
            pause()
            continue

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
        center_with_border(f"SUCCESS: '{name}' (ID: {new_item['id']}) Added!", text_color=COLOR_SUCCESS)
        border()
        pause()
        return


def show_view_header(width=UI_CONFIG[0]):
    """Display the view inventory ASCII banner/header (Scent & See)."""
    border(width)
    center_with_border(r" ____                 _      ___     ____            ", width, COLOR_YELLOW)
    center_with_border(r"/ ___|  ___ ___ _ __ | |_   ( _ )   / ___|  ___  ___ ", width, COLOR_YELLOW)
    center_with_border(r"\___ \ / __/ _ \ '_ \| __|  / _ \/\ \___ \ / _ \/ _ " + "\\", width, COLOR_YELLOW)
    center_with_border(r" ___) | (_|  __/ | | | |_  | (_>  <  ___) |  __/  __/", width, COLOR_YELLOW)
    center_with_border(r"|____/ \___\___|_| |_|\__|  \___/\/ |____/ \___|\___|", width, COLOR_YELLOW)
    border(width)


def view_items(inventory):
    """View inventory items dynamically."""
    while True:
        clear_screen()
        width = UI_CONFIG[0]
        show_view_header(width)
        center_with_border("VIEW INVENTORY", width, COLOR_YELLOW)
        border(width)

        if not inventory:
            center_with_border("Inventory is empty.", width)
            border(width)
            pause()
            return

        view_options = ("View All Items", "Filter by Category")
        for idx, opt in enumerate(view_options, 1):
            center_with_border(f"{idx}. {opt}", width)
        center_with_border("0. Back to Menu", width)
        border(width)
        
        choice = input("Choose option (0 to back): ").strip()
        if choice == '0':
            return
        if not choice:
            print_error("Option cannot be empty.")
            pause()
            continue
        if choice not in ("1", "2"):
            print_error("Invalid option. Please try again.")
            pause()
            continue

        items = inventory
        title = "ALL ITEMS"

        if choice == "2":
            selected_cat = select_category()
            items = [i for i in inventory if i.get("category") == selected_cat]
            title = f"CATEGORY: {selected_cat.upper()}"

        clear_screen()
        show_view_header(width)
        center_with_border(title, width, COLOR_YELLOW)
        border(width)

        if not items:
            center_with_border("No items found.", width)
            border(width)
            pause()
            continue

        display_inventory_list(items)
        border(width)
        pause()


def show_restock_header(width=UI_CONFIG[0]):
    """Display the restock perfume ASCII banner/header (Re-Scent)."""
    border(width)
    center_with_border(r" ____           ____                 _   ", width, COLOR_YELLOW)
    center_with_border(r"|  _ \ ___     / ___|  ___ ___ _ __ | |_ ", width, COLOR_YELLOW)
    center_with_border(r"| |_) / _ \____\___ \ / __/ _ \ '_ \| __|", width, COLOR_YELLOW)
    center_with_border(r"|  _ <  __/_____|__) | (_|  __/ | | | |_ ", width, COLOR_YELLOW)
    center_with_border(r"|_| \_\___|    |____/ \___\___|_| |_|\__|", width, COLOR_YELLOW)
    border(width)


def restock_item(inventory):
    """Restock an existing perfume item stock in dictionary."""
    while True:
        clear_screen()
        width = UI_CONFIG[0]
        show_restock_header(width)
        center_with_border("RESTOCK PERFUME ITEM", width, COLOR_YELLOW)
        border(width)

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
        center_with_border(f"SUCCESS: Restocked '{item['name']}'! New Stock: {item['quantity']}", text_color=COLOR_SUCCESS)
        border()
        pause()


def show_update_header(width=UI_CONFIG[0]):
    """Display the update perfume ASCII banner/header (Scent Refresh)."""
    border(width)
    center_with_border(r" ____                 _     ____       __               _     ", width, COLOR_YELLOW)
    center_with_border(r"/ ___|  ___ ___ _ __ | |_  |  _ \ ___ / _|_ __ ___  ___| |__  ", width, COLOR_YELLOW)
    center_with_border(r"\___ \ / __/ _ \ '_ \| __| | |_) / _ \ |_| '__/ _ \/ __| '_ \ ", width, COLOR_YELLOW)
    center_with_border(r" ___) | (_|  __/ | | | |_  |  _ <  __/  _| | |  __/\__ \ | | |", width, COLOR_YELLOW)
    center_with_border(r"|____/ \___\___|_| |_|\__| |_| \_\___|_| |_|  \___||___/_| |_|", width, COLOR_YELLOW)
    border(width)


def update_item(inventory):
    """Update existing perfume details inside dictionary."""
    while True:
        clear_screen()
        width = UI_CONFIG[0]
        show_update_header(width)
        center_with_border("UPDATE PERFUME ITEM", width, COLOR_YELLOW)
        border(width)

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
        center_with_border(f"SUCCESS: Item ID {item_id} updated!", text_color=COLOR_SUCCESS)
        border()
        pause()


def show_delete_header(width=UI_CONFIG[0]):
    """Display the delete perfume ASCII banner/header (De-Scent)."""
    border(width)
    center_with_border(r" ____            ____                 _   ", width, COLOR_YELLOW)
    center_with_border(r"|  _ \  ___     / ___|  ___ ___ _ __ | |_ ", width, COLOR_YELLOW)
    center_with_border(r"| | | |/ _ \____\___ \ / __/ _ \ '_ \| __|", width, COLOR_YELLOW)
    center_with_border(r"| |_| |  __/_____|__) | (_|  __/ | | | |_ ", width, COLOR_YELLOW)
    center_with_border(r"|____/ \___|    |____/ \___\___|_| |_|\__|", width, COLOR_YELLOW)
    border(width)


def delete_item(inventory):
    """Delete a perfume item from inventory list."""
    clear_screen()
    width = UI_CONFIG[0]
    show_delete_header(width)
    center_with_border("DELETE PERFUME ITEM", width, COLOR_YELLOW)
    border(width)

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


def show_inventory_header(width=UI_CONFIG[0]):
    """Display the inventory ASCII banner/header (Scentory)."""
    border(width)
    center_with_border(r" ____                 _                   ", width, COLOR_YELLOW)
    center_with_border(r"/ ___|  ___ ___ _ __ | |_ ___  _ __ _   _ ", width, COLOR_YELLOW)
    center_with_border(r"\___ \ / __/ _ \ '_ \| __/ _ \| '__| | | |", width, COLOR_YELLOW)
    center_with_border(r" ___) | (_|  __/ | | | || (_) | |  | |_| |", width, COLOR_YELLOW)
    center_with_border(r"|____/ \___\___|_| |_|\__\___/|_|   \__, |", width, COLOR_YELLOW)
    center_with_border(r"                                    |___/ ", width, COLOR_YELLOW)
    border(width)


def inventory_menu(inventory):
    """Inventory management menu using tuples for options."""
    options = (
        "Add Item",
        "View Items",
        "Restock Item",
        "Update Item",
        "Delete Item",
        "Back to Main Menu"
    )
    
    while True:
        clear_screen()
        width = UI_CONFIG[0]
        show_inventory_header(width)
        center_with_border("INVENTORY MANAGEMENT", width, COLOR_YELLOW)
        border(width)
        for idx, option in enumerate(options, 1):
            center_with_border(f"{idx}. {option}", width)
        border(width)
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
            break


# ==================== Shopping & Cart ==================== #
def show_shop_header(width=UI_CONFIG[0]):
    """Display the shop ASCII banner/header."""
    border(width)
    center_with_border("  _                      __   ____  _                 ", width, COLOR_YELLOW)
    center_with_border(" | |   _   _ _ __ ___   /_/  / ___|| |__   ___  _ __  ", width, COLOR_YELLOW)
    center_with_border(" | |  | | | | '_ ` _ \\ / _ \\ \\___ \\| '_ \\ / _ \\| '_ \\ ", width, COLOR_YELLOW)
    center_with_border(" | |__| |_| | | | | | |  __/  ___) | | | | (_) | |_) |", width, COLOR_YELLOW)
    center_with_border(" |_____\\__,_|_| |_| |_|\\___| |____/|_| |_|\\___/| .__/ ", width, COLOR_YELLOW)
    center_with_border("                                               |_|    ", width, COLOR_YELLOW)
    border(width)


def show_cart_header(width=UI_CONFIG[0]):
    """Display the cart ASCII banner/header (Scent Stash)."""
    border(width)
    center_with_border(r" ____                 _     ____  _            _     ", width, COLOR_YELLOW)
    center_with_border(r"/ ___|  ___ ___ _ __ | |_  / ___|| |_ __ _ ___| |__  ", width, COLOR_YELLOW)
    center_with_border(r"\___ \ / __/ _ \ '_ \| __| \___ \| __/ _` / __| '_ \ ", width, COLOR_YELLOW)
    center_with_border(r" ___) | (_|  __/ | | | |_   ___) | || (_| \__ \ | | |", width, COLOR_YELLOW)
    center_with_border(r"|____/ \___\___|_| |_|\__| |____/ \__\__,_|___/_| |_|", width, COLOR_YELLOW)
    border(width)


def add_to_cart(inventory, cart):
    """Add item dictionary into cart list."""
    clear_screen()
    show_shop_header()
    center_with_border("AVAILABLE PRODUCTS", UI_CONFIG[0], COLOR_YELLOW)
    border()

    in_stock = [i for i in inventory if i.get("quantity", 0) > 0]
    if not in_stock:
        center_with_border("No products currently in stock.")
        border()
        pause()
        return

    header = f"{'ID':<4} | {'Name':<22} | {'Brand':<18} | {'Category':<14} | {'Price ($)':<10} | {'Stock':<6}"
    center_with_border(header)
    border()

    for i in in_stock:
        row = f"{i['id']:<4} | {i['name']:<22} | {i['brand']:<18} | {i['category']:<14} | ${i['price']:<9.2f} | {i['quantity']:<6}"
        center_with_border(row)
    border()

    item_id = get_int("\nEnter Item ID to add (0 to cancel): ")
    if item_id == 0:
        return

    item = next((i for i in in_stock if i["id"] == item_id), None)
    if not item:
        print("Item not found.")
        pause()
        return

    cart_item = next((c for c in cart if c["id"] == item_id), None)
    in_cart_qty = cart_item["quantity"] if cart_item else 0
    available = item["quantity"] - in_cart_qty

    if available <= 0:
        print("Maximum stock for this item is already in your cart!")
        pause()
        return

    qty = get_int(f"Enter quantity for '{item['name']}' (Available: {available}): ")
    if qty <= 0 or qty > available:
        print("Invalid quantity.")
        pause()
        return

    if cart_item:
        cart_item["quantity"] += qty
    else:
        cart.append({
            "id": item["id"],
            "name": item["name"],
            "price": item["price"],
            "quantity": qty
        })

    border()
    center_with_border(f"Added {qty}x '{item['name']}' to cart!")
    border()
    pause()


def view_cart(cart):
    """View shopping cart content."""
    while True:
        clear_screen()
        show_cart_header()
        center_with_border("YOUR SHOPPING CART", UI_CONFIG[0], COLOR_YELLOW)
        border()

        if not cart:
            center_with_border("Your cart is empty.")
            border()
            pause()
            return

        header = f"{'ID':<4} | {'Name':<26} | {'Price ($)':<10} | {'Qty':<5} | {'Subtotal ($)':<12}"
        center_with_border(header)
        border()

        total = 0.0
        for item in cart:
            subtotal = item["price"] * item["quantity"]
            total += subtotal
            row = f"{item['id']:<4} | {item['name']:<26} | ${item['price']:<9.2f} | {item['quantity']:<5} | ${subtotal:<11.2f}"
            center_with_border(row)

        border()
        center_with_border(f"TOTAL AMOUNT: ${total:.2f}")
        border()

        print("\nOptions: [1] Remove Item | [2] Clear Cart | [3] Back")
        choice = input("Choose option: ").strip()

        if choice == "1":
            rem_id = get_int("Enter Item ID to remove: ")
            item = next((c for c in cart if c["id"] == rem_id), None)
            if item:
                cart.remove(item)
                print(f"Removed '{item['name']}'.")
            else:
                print("Item not found in cart.")
            pause()
            continue
        elif choice == "2":
            cart.clear()
            print("Cart cleared!")
            pause()
            continue
        elif choice == "3" or not choice:
            return
        else:
            print("Invalid option.")
            pause()
            continue


def checkout(inventory, cart):
    """Process payment checkout and print receipt using tuples and dicts."""
    clear_screen()
    show_shop_header()
    center_with_border("CHECKOUT", UI_CONFIG[0], COLOR_YELLOW)
    border()

    if not cart:
        center_with_border("Your cart is empty.")
        border()
        pause()
        return

    # Validate inventory availability and stock
    invalid_items = []
    for cart_item in cart:
        inv_item = next((i for i in inventory if i["id"] == cart_item["id"]), None)
        if not inv_item:
            invalid_items.append(f"'{cart_item['name']}' (No longer exists in inventory)")
        elif inv_item["quantity"] < cart_item["quantity"]:
            invalid_items.append(f"'{cart_item['name']}' (Only {inv_item['quantity']} available, you have {cart_item['quantity']} in cart)")

    if invalid_items:
        center_with_border("CHECKOUT CANNOT BE PROCESSED: STOCK/AVAILABILITY CHANGED")
        border()
        for msg in invalid_items:
            center_with_border(msg)
        border()
        print("\nPlease update your cart or resolve stock conflicts first.")
        pause()
        return

    header = f"{'ID':<4} | {'Name':<26} | {'Price ($)':<10} | {'Qty':<5} | {'Subtotal ($)':<12}"
    center_with_border(header)
    border()

    for item in cart:
        subtotal = item["price"] * item["quantity"]
        row = f"{item['id']:<4} | {item['name']:<26} | ${item['price']:<9.2f} | {item['quantity']:<5} | ${subtotal:<11.2f}"
        center_with_border(row)

    border()
    total = sum(item["price"] * item["quantity"] for item in cart)
    center_with_border(f"TOTAL PAYABLE AMOUNT: ${total:.2f}")
    border()

    payment = get_float("\nEnter payment amount ($): ")

    if payment < total:
        border()
        center_with_border("CHECKOUT CANNOT BE PROCESSED: INSUFFICIENT BALANCE")
        border()
        pause()
        return

    change = payment - total

    # Deduct stock in memory
    for cart_item in cart:
        inv_item = next(i for i in inventory if i["id"] == cart_item["id"])
        inv_item["quantity"] -= cart_item["quantity"]

    # Receipt
    clear_screen()
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    border()
    center_with_border("OFFICIAL RECEIPT")
    center_with_border(f"Date: {now_str}")
    border()

    header = f"{'ID':<4} | {'Name':<26} | {'Price ($)':<10} | {'Qty':<5} | {'Subtotal ($)':<12}"
    center_with_border(header)
    border()

    for item in cart:
        subtotal = item["price"] * item["quantity"]
        row = f"{item['id']:<4} | {item['name']:<26} | ${item['price']:<9.2f} | {item['quantity']:<5} | ${subtotal:<11.2f}"
        center_with_border(row)

    border()
    # Using tuple to format receipt totals cleanly
    receipt_summary = (
        f"TOTAL AMOUNT: ${total:.2f}",
        f"PAYMENT RECEIVED: ${payment:.2f}",
        f"CHANGE RETURNED: ${change:.2f}"
    )
    for line in receipt_summary:
        center_with_border(line)

    border()
    center_with_border("THANK YOU FOR YOUR PURCHASE!")
    border()

    cart.clear()
    pause()


def shop_menu(inventory, cart):
    """Shopping menu using tuple options."""
    options = (
        "Add to Cart",
        "View Cart",
        "Checkout",
        "Back to Main Menu"
    )

    while True:
        clear_screen()
        width = UI_CONFIG[0]
        show_shop_header(width)

        # Immediately display available products
        center_with_border("AVAILABLE PRODUCTS", width, COLOR_YELLOW)
        border(width)
        in_stock = [i for i in inventory if i.get("quantity", 0) > 0]
        if not in_stock:
            center_with_border("No products currently in stock.", width)
        else:
            header = f"{'ID':<4} | {'Name':<22} | {'Brand':<18} | {'Category':<14} | {'Price ($)':<10} | {'Stock':<6}"
            center_with_border(header, width)
            border(width)
            for i in in_stock:
                row = f"{i['id']:<4} | {i['name']:<22} | {i['brand']:<18} | {i['category']:<14} | ${i['price']:<9.2f} | {i['quantity']:<6}"
                center_with_border(row, width)
        border(width)

        # Display menu options
        for idx, option in enumerate(options, 1):
            center_with_border(f"{idx}. {option}", width)
        border(width)
        choice = input(f"Choose option (1-{len(options)}): ").strip()
        
        if choice == "1":
            add_to_cart(inventory, cart)
        elif choice == "2":
            view_cart(cart)
        elif choice == "3":
            checkout(inventory, cart)
        elif choice == "4":
            break


# ==================== User & Authentication ==================== #
def get_initial_users():
    """
    Initialize starting registered users stored dynamically in memory.
    Format: list of dicts with 'username', 'password', and 'role'.
    """
    return [
        {"username": "Admin", "password": "admin123", "role": "admin"},
        {"username": "customer", "password": "123", "role": "customer"}
    ]


def show_register_header(width=UI_CONFIG[0]):
    """Display the registration ASCII banner/header (Scent Me In)."""
    border(width)
    center_with_border(r" ____                 _     __  __        ___       ", width, COLOR_YELLOW)
    center_with_border(r"/ ___|  ___ ___ _ __ | |_  |  \/  | ___  |_ _|_ __  ", width, COLOR_YELLOW)
    center_with_border(r"\___ \ / __/ _ \ '_ \| __| | |\/| |/ _ \  | || '_ \ ", width, COLOR_YELLOW)
    center_with_border(r" ___) | (_|  __/ | | | |_  | |  | |  __/  | || | | |", width, COLOR_YELLOW)
    center_with_border(r"|____/ \___\___|_| |_|\__| |_|  |_|\___| |___|_| |_|", width, COLOR_YELLOW)
    center_with_border("", width)
    center_with_border(r'"Join the circle of scent lovers. Register to curate your personal fragrance collection!"', width, COLOR_QUOTE)
    border(width)


def register_user(users):
    """Register a new customer account dynamically."""
    while True:
        clear_screen()
        show_register_header()
        center_with_border("REGISTER NEW CUSTOMER ACCOUNT", UI_CONFIG[0], COLOR_YELLOW)
        center_with_border("Type '0' at any prompt to cancel and return to menu.", UI_CONFIG[0], COLOR_QUOTE)
        border()

        username = input("Enter Username: ").strip()
        if username == '0':
            return None
        if not username:
            print_error("Username cannot be empty.")
            pause()
            continue

        if any(u["username"].lower() == username.lower() for u in users):
            print_error("Username already exists. Please choose a different one.")
            pause()
            continue

        password = input("Enter Password: ").strip()
        if password == '0':
            return None
        if not password:
            print_error("Password cannot be empty.")
            pause()
            continue

        # New registrations default strictly to "customer" role
        role = "customer"

        new_user = {
            "username": username,
            "password": password,
            "role": role
        }
        users.append(new_user)

        border()
        center_with_border(f"SUCCESS: Customer account created for '{username}'!", text_color=COLOR_SUCCESS)
        border()
        pause()
        return new_user



def show_login_header(width=UI_CONFIG[0]):
    """Display the login ASCII banner/header (Step Into Lume)."""
    border(width)
    center_with_border(r" ____  _               ___       _          _                         ", width, COLOR_YELLOW)
    center_with_border(r"/ ___|| |_ ___ _ __   |_ _|_ __ | |_ ___   | |   _   _ _ __ ___   ___ ", width, COLOR_YELLOW)
    center_with_border(r"\___ \| __/ _ \ '_ \   | || '_ \| __/ _ \  | |  | | | | '_ ` _ \ / _ " + "\\", width, COLOR_YELLOW)
    center_with_border(r" ___) | ||  __/ |_) |  | || | | | || (_) | | |__| |_| | | | | | |  __/", width, COLOR_YELLOW)
    center_with_border(r"|____/ \__\___| .__/  |___|_| |_|\__\___/  |_____\__,_|_| |_| |_|\___|", width, COLOR_YELLOW)
    center_with_border(r"              |_|                                                     ", width, COLOR_YELLOW)
    center_with_border("", width)
    center_with_border(r'"No elegance is possible without perfume. It is the unseen, unforgettable, ultimate accessory." — Coco Chanel', width, COLOR_QUOTE)
    border(width)


def login_user(users):
    """Log in an existing user dynamically."""
    while True:
        clear_screen()
        show_login_header()
        center_with_border("USER LOGIN", UI_CONFIG[0], COLOR_YELLOW)
        center_with_border("Type '0' at any prompt to cancel and return to menu.", UI_CONFIG[0], COLOR_QUOTE)
        border()

        username = input("Enter Username: ").strip()
        if username == '0':
            return None
        if not username:
            print_error("Username cannot be empty.")
            pause()
            continue

        password = input("Enter Password: ").strip()
        if password == '0':
            return None
        if not password:
            print_error("Password cannot be empty.")
            pause()
            continue

        user = next((u for u in users if u["username"].lower() == username.lower() and u["password"] == password), None)

        if user:
            border()
            center_with_border(f"WELCOME BACK, {user['username'].upper()} ({user['role'].upper()})!", text_color=COLOR_SUCCESS)
            border()
            pause()
            return user
        else:
            print_error("Invalid username or password.")
            pause()
            continue


def auth_menu(users):
    """Authentication screen for Login or Register before accessing shop/inventory."""
    auth_options = ("Login", "Register", "Exit")

    while True:
        show_banner()
        border()
        center_with_border("AUTHENTICATION SYSTEM")
        border()
        for idx, opt in enumerate(auth_options, 1):
            center_with_border(f"{idx}. {opt}")
        border()

        choice = input(f"Choose option (1-{len(auth_options)}): ").strip()
        if choice == "1":
            user = login_user(users)
            if user:
                return user
        elif choice == "2":
            register_user(users)
        elif choice == "3":
            border()
            center_with_border("Thank you! Goodbye.")
            border()
            sys.exit(0)


# ==================== Main Program Loop ==================== #
def main():
    """Main application loop."""
    inventory = get_initial_inventory()
    users = get_initial_users()
    cart = []

    while True:
        # Prompt for login/register first
        current_user = auth_menu(users)
        
        # Role-based menu options
        role = current_user["role"]
        
        while True:
            show_banner()
            border()
            center_with_border(f"LOGGED IN AS: {current_user['username'].upper()} [{role.upper()}]", text_color=COLOR_YELLOW)
            border()

            if role == "admin":
                main_options = ("Shop", "Inventory", "Logout")
            else:  # customer role
                main_options = ("Shop", "Logout")

            for idx, opt in enumerate(main_options, 1):
                center_with_border(f"{idx}. {opt}")
            border()

            choice = input(f"Choose option (1-{len(main_options)}): ").strip()

            if choice == "1":
                shop_menu(inventory, cart)
            elif role == "admin" and choice == "2":
                inventory_menu(inventory)
            elif (role == "admin" and choice == "3") or (role == "customer" and choice == "2"):
                border()
                center_with_border(f"Logged out from '{current_user['username']}'.")
                border()
                pause()
                break  # Return to auth_menu for new login/registration
            else:
                print_error("Invalid option. Please try again.")
                pause()


if __name__ == "__main__":
    main()

