"""main program menu for the the Nyx sports store."""

from sportsventory import SportsVentory


def show_menu():
    """Print the menu options on the screen."""
    print()
    print("=_=_= NYX 🎾SpOrTs🎾 ST0RE =_=_=")
    print("1. View all products")
    print("2. Add a product")
    print("3. Search products")
    print("4. Record a sale")
    print("5. Restock the sports products")
    print("6. Low_stock report")
    print("7. save sales report to a file")
    print("8. Save and exit")


def view_products(shop):
    """Print every item in the shop."""
    print("\n ---All products ---")
    for item in shop.items.values():
        print(item)


def add_new_product(shop):
    """Ask for the details of a new item and add it to the shop."""
    print("\n ---Add a product ---")
    item_id = input("Item ID (for example P001):")
    name = input("Name: ")
    if item_id.strip() == "" or name.strip() == "":
        print("The item ID and the name cannot be empty.")
        return
    category = input("category:")
    brand = input("Brand: ")
    supplier_id = input("Supplier ID (for example S001): ")
    # Handles errors when the user enters letters instead of numbers
    try:
        price = float(input("Price in EUR: "))
        quantity = int(input("Quantity in stock: "))
        reorder_level = int(input("Reorder level: "))
    except ValueError:
        print("price must be a number and the quantites, whole numbers.")
        return
    # Handles errors when the user enters letters instead of numbers
    try:
        item = shop.add_products(item_id, name, category, brand, price,
                                 quantity, reorder_level, supplier_id)
        print("Added:", item)
    except ValueError as error:
        print("Could not add the product:", error)


def search_products(shop):
    """Ask for a search word and print the matching items."""
    print("\n--- Search products ---")
    keyword = input("Search word (name, category or brand): ")
    results = shop.search_product(keyword)
    if len(results) == 0:
        print("No matching products found.")
    for item in results:
        print(item)


def record_sale(shop):
    """Ask for the sale details and record the sale."""
    print("\n ---Record the sale ---")
    item_id = input("Item ID to sell: ")
    # Handles errors when the user enters letters instead of numbers
    try:
        quantity = int(input("Quantity: "))
        discount = float(input("Discount percent(0 for none): "))
    except ValueError:
        print("Quantity must be a whole number and the discount a number.")
        return
    # Handles errors when the user enters letters instead of numbers
    try:
        sale = shop.sell_product(item_id, quantity, discount)
        print("Sale recorded")
        print(sale)
    except ValueError as error:
        print("Sale not recorded:", error)


def restock_item(shop):
    """Asks which item to restock and how many items arrived."""
    print("\n--- Restock a product ---")
    item_id = input("Item ID to restock: ")
    # Handles errors when the user enters letters instead of numbers
    try:
        amount = int(input("Number of items received: "))
    except ValueError:
        print("The number of items must be a whole number.")
        return
    # Handles errors when the user enters letters instead of numbers
    try:
        item = shop.restock_product(item_id, amount)
        print("Updated:", item)
    except ValueError as error:
        print("Could not restock:", error)


def show_low_stock(shop):
    """Print the items that need reordering and who supplies them."""
    print("\n--- low stock report ---")
    lines = shop.low_stock_report()
    if len(lines) == 0:
        print("No items are low on stock.")
    for line in lines:
        print(line)


def save_sales_report(shop):
    """Write the sales report file and show the total revenue."""
    # Handles errors when the user enters letters instead of numbers
    try:
        total = shop.sales_report()
        print("Report saved to reports/sales_report.txt")
        print(f"Total revenue: EUR {total:.2f}")
    except FileNotFoundError:
        print("Could not save the report. Does the reports folder exist?")


def main():
    """load the data and runs the menu until the user chooses to exit."""
    shop = SportsVentory()
    shop.load_data()

    running = True
    # keeps the menu runnning until user chooses option 8.
    while running:
        show_menu()
        choice = input("choose an option (1-8): ").strip()
        if choice == "1":
            view_products(shop)
        elif choice == "2":
            add_new_product(shop)
        elif choice == "3":
            search_products(shop)
        elif choice == "4":
            record_sale(shop)
        elif choice == "5":
            restock_item(shop)
        elif choice == "6":
            show_low_stock(shop)
        elif choice == "7":
            save_sales_report(shop)
        elif choice == "8":
            shop.save_data()
            print("Data saved. THANKS FOR YOUR SERVICE WITH NYX SPORTS STORE🎾")
            running = False
        else:
            print("Invalid choice. Please type a number from 1 to 8.")


main()
