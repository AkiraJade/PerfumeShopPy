import datetime
import json
import os
import sys

DATA_FILE = "inventory.json"
CATEGORIES = ["Men", "Women", "Unisex", "Luxury", "Perfume Oils"]
WIDTH = 140


# ==================== UI Utilities ==================== #
def clear_screen():
    """Clear the terminal screen for Windows and Unix/Linux/Mac."""
    os.system('cls' if os.name == 'nt' else 'clear')


def border(width=WIDTH):
    """Print a top/bottom border line."""
    print("+" + "-" * (width - 2) + "+")


def center_with_border(text, width=WIDTH):
    """Print centered text inside borders."""
    if len(text) >= width - 4:
        print("| " + text + " |")
        return
    total_padding = width - 2 - len(text)
    left_padding = total_padding // 2
    right_padding = total_padding - left_padding
    left_spaces = " " * left_padding
    right_spaces = " " * right_padding
    print("|" + left_spaces + text + right_spaces + "|")


def show_banner():
    """Display the top banner."""
    clear_screen()
    border(WIDTH)
    center_with_border(" ___  ___ ___  ___ _  _ __  __ ___   ___ _  _  ___  ___ ", WIDTH)
    center_with_border("| _ \\/ _ \\ _ \\/ F || ||  \\/  | __| / __| || |/ _ \\| _ \\", WIDTH)
    center_with_border("|  _/ ___/   /| _ || || |\\/| | _|  \\__ \\ __ | (_) |  _/", WIDTH)
    center_with_border("|_|  |_| |_|_\\|_||_||_||_|  |_|___| |___/_||_\\___/|_|  ", WIDTH)
    center_with_border("", WIDTH)
    center_with_border("WELCOME TO PERFUME SHOP MANAGEMENT & SHOPPING SYSTEM", WIDTH)
    center_with_border("PREMIUM FRAGRANCE COLLECTION", WIDTH)
    border(WIDTH)


# ==================== Data Utilities ==================== #
def load_inventory():
    """Load inventory from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading inventory file: {e}")
        return []


def save_inventory(inventory):
    """Save inventory to JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(inventory, f, indent=4)
    except Exception as e:
        print(f"Error saving inventory file: {e}")


def generate_id(inventory):
    """Generate a unique numeric ID."""
    if not inventory:
        return 1
    return max(item.get("id", 0) for item in inventory) + 1


def select_category():
    """Prompt user to select a category within bordered UI style."""
    border(WIDTH)
    center_with_border("SELECT CATEGORY", WIDTH)
    border(WIDTH)
    for idx, cat in enumerate(CATEGORIES, 1):
        center_with_border(f"{idx}. {cat}", WIDTH)
    border(WIDTH)
    
    while True:
        choice = input("Enter category number (1-5): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Invalid category selection. Please try again.")


# ==================== Inventory Features ==================== #
def add_item(inventory):
    """Add a new perfume item."""
    clear_screen()
    border(WIDTH)
    center_with_border("ADD NEW PERFUME", WIDTH)
    border(WIDTH)

    name = input("Enter Perfume Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        input("\nPress Enter to continue...")
        return

    brand = input("Enter Brand Name: ").strip()
    category = select_category()
    
    while True:
        try:
            price = float(input("Enter Price ($): ").strip())
            if price < 0:
                print("Price cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid price input. Please enter a valid number.")

    while True:
        try:
            quantity = int(input("Enter Quantity in Stock: ").strip())
            if quantity < 0:
                print("Quantity cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid quantity input. Please enter a valid integer.")

    new_item = {
        "id": generate_id(inventory),
        "name": name,
        "brand": brand,
        "category": category,
        "price": price,
        "quantity": quantity
    }
    
    inventory.append(new_item)
    save_inventory(inventory)

    border(WIDTH)
    center_with_border(f"SUCCESS: '{name}' (ID: {new_item['id']}) ADDED SUCCESSFULLY!", WIDTH)
    border(WIDTH)
    input("\nPress Enter to continue...")


def view_items(inventory):
    """View all items or filter by category."""
    clear_screen()
    border(WIDTH)
    center_with_border("VIEW INVENTORY", WIDTH)
    border(WIDTH)
    if not inventory:
        center_with_border("Inventory is currently empty.", WIDTH)
        border(WIDTH)
        input("\nPress Enter to continue...")
        return

    center_with_border("1. View All Items", WIDTH)
    center_with_border("2. Filter by Category", WIDTH)
    border(WIDTH)
    choice = input("Choose option: ").strip()

    items_to_display = inventory
    category_title = "ALL ITEMS"

    if choice == "2":
        selected_cat = select_category()
        items_to_display = [item for item in inventory if item.get("category") == selected_cat]
        category_title = f"ITEMS IN CATEGORY: {selected_cat.upper()}"

    clear_screen()
    border(WIDTH)
    center_with_border(category_title, WIDTH)
    border(WIDTH)

    if not items_to_display:
        center_with_border("No items found.", WIDTH)
        border(WIDTH)
        input("\nPress Enter to continue...")
        return

    header = f"{'ID':<5} | {'Name':<28} | {'Brand':<22} | {'Category':<15} | {'Price ($)':<12} | {'Stock':<8}"
    center_with_border(header, WIDTH)
    border(WIDTH)

    for item in items_to_display:
        row = f"{item['id']:<5} | {item['name']:<28} | {item['brand']:<22} | {item['category']:<15} | ${item['price']:<11.2f} | {item['quantity']:<8}"
        center_with_border(row, WIDTH)

    border(WIDTH)
    input("\nPress Enter to continue...")


def update_item(inventory):
    """Update an existing perfume item."""
    clear_screen()
    border(WIDTH)
    center_with_border("UPDATE PERFUME ITEM", WIDTH)
    border(WIDTH)
    if not inventory:
        center_with_border("Inventory is empty.", WIDTH)
        border(WIDTH)
        input("\nPress Enter to continue...")
        return

    try:
        item_id = int(input("Enter Item ID to update: ").strip())
    except ValueError:
        print("Invalid ID format.")
        input("\nPress Enter to continue...")
        return

    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        print(f"No item found with ID {item_id}.")
        input("\nPress Enter to continue...")
        return

    clear_screen()
    border(WIDTH)
    center_with_border(f"UPDATING: {item['name']} (ID: {item['id']})", WIDTH)
    center_with_border("Press ENTER on any field to keep the current value", WIDTH)
    border(WIDTH)

    new_name = input(f"New Name [{item['name']}]: ").strip()
    if new_name:
        item["name"] = new_name

    new_brand = input(f"New Brand [{item['brand']}]: ").strip()
    if new_brand:
        item["brand"] = new_brand

    change_cat = input(f"Change Category from '{item['category']}'? (y/N): ").strip().lower()
    if change_cat == 'y':
        item["category"] = select_category()

    new_price_str = input(f"New Price [${item['price']:.2f}]: ").strip()
    if new_price_str:
        try:
            val = float(new_price_str)
            if val >= 0:
                item["price"] = val
            else:
                print("Invalid price. Keeping original.")
        except ValueError:
            print("Invalid price input. Keeping original.")

    new_qty_str = input(f"New Quantity [{item['quantity']}]: ").strip()
    if new_qty_str:
        try:
            val = int(new_qty_str)
            if val >= 0:
                item["quantity"] = val
            else:
                print("Invalid quantity. Keeping original.")
        except ValueError:
            print("Invalid quantity input. Keeping original.")

    save_inventory(inventory)
    border(WIDTH)
    center_with_border(f"SUCCESS: ITEM ID {item_id} UPDATED SUCCESSFULLY!", WIDTH)
    border(WIDTH)
    input("\nPress Enter to continue...")


def delete_item(inventory):
    """Delete an item from inventory."""
    clear_screen()
    border(WIDTH)
    center_with_border("DELETE PERFUME ITEM", WIDTH)
    border(WIDTH)
    if not inventory:
        center_with_border("Inventory is empty.", WIDTH)
        border(WIDTH)
        input("\nPress Enter to continue...")
        return

    try:
        item_id = int(input("Enter Item ID to delete: ").strip())
    except ValueError:
        print("Invalid ID format.")
        input("\nPress Enter to continue...")
        return

    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        print(f"No item found with ID {item_id}.")
        input("\nPress Enter to continue...")
        return

    confirm = input(f"Are you sure you want to delete '{item['name']}'? (y/N): ").strip().lower()
    if confirm == 'y':
        inventory.remove(item)
        save_inventory(inventory)
        border(WIDTH)
        center_with_border(f"ITEM ID {item_id} HAS BEEN DELETED", WIDTH)
        border(WIDTH)
    else:
        print("Deletion canceled.")
    
    input("\nPress Enter to continue...")


def inventory_menu(inventory):
    """Inventory Management sub-menu."""
    while True:
        clear_screen()
        border(WIDTH)
        center_with_border("INVENTORY MANAGEMENT", WIDTH)
        border(WIDTH)
        center_with_border("1. Add Item", WIDTH)
        center_with_border("2. View Items", WIDTH)
        center_with_border("3. Update Item", WIDTH)
        center_with_border("4. Delete Item", WIDTH)
        center_with_border("5. Back to Main Menu", WIDTH)
        border(WIDTH)

        choice = input("Choose option: ").strip()

        if choice == "1":
            add_item(inventory)
        elif choice == "2":
            view_items(inventory)
        elif choice == "3":
            update_item(inventory)
        elif choice == "4":
            delete_item(inventory)
        elif choice == "5":
            break
        else:
            print("Invalid choice, try again.")


# ==================== Shop & Cart Features ==================== #
def add_to_cart(inventory, cart):
    """Add items from available inventory into shopping cart."""
    clear_screen()
    border(WIDTH)
    center_with_border("AVAILABLE PRODUCTS FOR SHOPPING", WIDTH)
    border(WIDTH)

    available_items = [i for i in inventory if i.get("quantity", 0) > 0]
    if not available_items:
        center_with_border("Sorry, no products are currently in stock.", WIDTH)
        border(WIDTH)
        input("\nPress Enter to return...")
        return

    header = f"{'ID':<5} | {'Name':<28} | {'Brand':<22} | {'Category':<15} | {'Price ($)':<12} | {'In Stock':<8}"
    center_with_border(header, WIDTH)
    border(WIDTH)

    for item in available_items:
        row = f"{item['id']:<5} | {item['name']:<28} | {item['brand']:<22} | {item['category']:<15} | ${item['price']:<11.2f} | {item['quantity']:<8}"
        center_with_border(row, WIDTH)
    border(WIDTH)

    try:
        item_id = int(input("\nEnter Item ID to add to cart (or 0 to cancel): ").strip())
        if item_id == 0:
            return
    except ValueError:
        print("Invalid Item ID.")
        input("\nPress Enter to continue...")
        return

    item = next((i for i in available_items if i["id"] == item_id), None)
    if not item:
        print(f"No available product found with ID {item_id}.")
        input("\nPress Enter to continue...")
        return

    # Check existing quantity in cart
    existing_cart_item = next((c for c in cart if c["id"] == item_id), None)
    current_cart_qty = existing_cart_item["quantity"] if existing_cart_item else 0
    max_available = item["quantity"] - current_cart_qty

    if max_available <= 0:
        print("You already have the maximum available stock of this item in your cart!")
        input("\nPress Enter to continue...")
        return

    try:
        qty = int(input(f"Enter quantity for '{item['name']}' (Available: {max_available}): ").strip())
        if qty <= 0:
            print("Quantity must be greater than 0.")
            input("\nPress Enter to continue...")
            return
        if qty > max_available:
            print(f"Cannot add {qty}. Only {max_available} available.")
            input("\nPress Enter to continue...")
            return
    except ValueError:
        print("Invalid quantity input.")
        input("\nPress Enter to continue...")
        return

    if existing_cart_item:
        existing_cart_item["quantity"] += qty
    else:
        cart.append({
            "id": item["id"],
            "name": item["name"],
            "brand": item["brand"],
            "category": item["category"],
            "price": item["price"],
            "quantity": qty
        })

    border(WIDTH)
    center_with_border(f"ADDED: {qty}x '{item['name']}' to cart successfully!", WIDTH)
    border(WIDTH)
    input("\nPress Enter to continue...")


def view_cart(cart):
    """View items in cart and total price."""
    clear_screen()
    border(WIDTH)
    center_with_border("YOUR SHOPPING CART", WIDTH)
    border(WIDTH)

    if not cart:
        center_with_border("Your cart is empty.", WIDTH)
        border(WIDTH)
        input("\nPress Enter to return...")
        return

    header = f"{'ID':<5} | {'Name':<30} | {'Price ($)':<12} | {'Qty':<8} | {'Subtotal ($)':<15}"
    center_with_border(header, WIDTH)
    border(WIDTH)

    total_amount = 0.0
    for item in cart:
        subtotal = item["price"] * item["quantity"]
        total_amount += subtotal
        row = f"{item['id']:<5} | {item['name']:<30} | ${item['price']:<11.2f} | {item['quantity']:<8} | ${subtotal:<14.2f}"
        center_with_border(row, WIDTH)

    border(WIDTH)
    center_with_border(f"TOTAL AMOUNT: ${total_amount:.2f}", WIDTH)
    border(WIDTH)

    print("\nOptions: [1] Remove Item from Cart | [2] Clear Cart | [3] Back to Shop")
    choice = input("Choose option: ").strip()

    if choice == "1":
        try:
            rem_id = int(input("Enter Item ID to remove: ").strip())
            cart_item = next((c for c in cart if c["id"] == rem_id), None)
            if cart_item:
                cart.remove(cart_item)
                print(f"Removed '{cart_item['name']}' from cart.")
            else:
                print(f"Item ID {rem_id} not found in cart.")
        except ValueError:
            print("Invalid ID.")
        input("\nPress Enter to continue...")
    elif choice == "2":
        cart.clear()
        print("Shopping cart cleared!")
        input("\nPress Enter to continue...")


def checkout(inventory, cart):
    """Checkout cart items, prompt payment, update inventory stock, and print receipt with change."""
    clear_screen()
    border(WIDTH)
    center_with_border("CHECKOUT & RECEIPT GENERATION", WIDTH)
    border(WIDTH)

    if not cart:
        center_with_border("Your cart is empty. Add items before checking out.", WIDTH)
        border(WIDTH)
        input("\nPress Enter to return...")
        return

    total_amount = 0.0
    header = f"{'ID':<5} | {'Name':<30} | {'Price ($)':<12} | {'Qty':<8} | {'Subtotal ($)':<15}"
    center_with_border(header, WIDTH)
    border(WIDTH)

    for item in cart:
        subtotal = item["price"] * item["quantity"]
        total_amount += subtotal
        row = f"{item['id']:<5} | {item['name']:<30} | ${item['price']:<11.2f} | {item['quantity']:<8} | ${subtotal:<14.2f}"
        center_with_border(row, WIDTH)

    border(WIDTH)
    center_with_border(f"TOTAL PAYABLE AMOUNT: ${total_amount:.2f}", WIDTH)
    border(WIDTH)

    # Prompt user to enter payment amount
    while True:
        try:
            payment_input = input("\nEnter payment amount ($): ").strip()
            payment = float(payment_input)
            if payment < 0:
                print("Payment amount cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number for payment.")

    # Check if money is enough
    if payment < total_amount:
        border(WIDTH)
        center_with_border("CHECKOUT CANNOT BE PROCESSED: INSUFFICIENT BALANCE", WIDTH)
        border(WIDTH)
        input("\nPress Enter to return...")
        return

    change = payment - total_amount

    # Verify inventory availability before finalizing
    for cart_item in cart:
        inv_item = next((i for i in inventory if i["id"] == cart_item["id"]), None)
        if not inv_item or inv_item["quantity"] < cart_item["quantity"]:
            print(f"\nError: Stock insufficient for '{cart_item['name']}'. Checkout failed.")
            input("\nPress Enter to return...")
            return

    # Deduct stock & save
    for cart_item in cart:
        inv_item = next(i for i in inventory if i["id"] == cart_item["id"])
        inv_item["quantity"] -= cart_item["quantity"]

    save_inventory(inventory)

    # Print Official Receipt
    clear_screen()
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    border(WIDTH)
    center_with_border("PERFUME SHOP - OFFICIAL PURCHASE RECEIPT", WIDTH)
    center_with_border(f"Date & Time: {now_str}", WIDTH)
    border(WIDTH)
    center_with_border(header, WIDTH)
    border(WIDTH)

    receipt_total = 0.0
    for item in cart:
        subtotal = item["price"] * item["quantity"]
        receipt_total += subtotal
        row = f"{item['id']:<5} | {item['name']:<30} | ${item['price']:<11.2f} | {item['quantity']:<8} | ${subtotal:<14.2f}"
        center_with_border(row, WIDTH)

    border(WIDTH)
    center_with_border(f"TOTAL AMOUNT: ${receipt_total:.2f}", WIDTH)
    center_with_border(f"PAYMENT RECEIVED: ${payment:.2f}", WIDTH)
    center_with_border(f"CHANGE RETURNED: ${change:.2f}", WIDTH)
    border(WIDTH)
    center_with_border("THANK YOU FOR YOUR PURCHASE! PLEASE COME AGAIN!", WIDTH)
    border(WIDTH)

    cart.clear()
    input("\nPress Enter to return to Shop Menu...")


def shop_menu(inventory):
    """Shop sub-menu."""
    cart = []
    while True:
        clear_screen()
        border(WIDTH)
        center_with_border("PERFUME SHOP", WIDTH)
        border(WIDTH)
        center_with_border("1. Add to Cart", WIDTH)
        center_with_border("2. View Cart", WIDTH)
        center_with_border("3. Checkout", WIDTH)
        center_with_border("4. Back to Main Menu", WIDTH)
        border(WIDTH)

        choice = input("Choose option: ").strip()

        if choice == "1":
            add_to_cart(inventory, cart)
        elif choice == "2":
            view_cart(cart)
        elif choice == "3":
            checkout(inventory, cart)
        elif choice == "4":
            if cart:
                confirm = input("You have items in your cart. Leaving will discard your cart. Continue? (y/N): ").strip().lower()
                if confirm == 'y':
                    break
            else:
                break
        else:
            print("Invalid choice, try again.")


# ==================== Main Program Loop ==================== #
def main():
    """Main program execution loop."""
    inventory = load_inventory()

    while True:
        show_banner()
        center_with_border("MAIN MENU", WIDTH)
        border(WIDTH)
        center_with_border("1. Shop", WIDTH)
        center_with_border("2. Inventory", WIDTH)
        center_with_border("3. Exit", WIDTH)
        border(WIDTH)

        choice = input("Choose option: ").strip()

        if choice == "1":
            shop_menu(inventory)
        elif choice == "2":
            inventory_menu(inventory)
        elif choice == "3":
            border(WIDTH)
            center_with_border("Thank you for visiting Perfume Shop! Goodbye.", WIDTH)
            border(WIDTH)
            sys.exit(0)
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()

