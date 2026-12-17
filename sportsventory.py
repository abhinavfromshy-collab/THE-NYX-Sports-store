"""Module containing the sportsventory class for the Nyx sports
store system."""


import csv
from datetime import date

from sales import Sale
from sports_items import SportsItem
from supplier import Supplier

ITEM_HEADER = ["item_id", "name", "category", "brand", "price",
               "quantity", "reorder_level", "supplier_id"]
SUPPLIER_HEADER = ["supplier_id", "name", "phone", "email"]
SALE_HEADER = ["sale_id", "item_id", "quantity",
               "unit_price", "date", "discount_percent"]


class SportsVentory:
    """Manages the items, suppliers and sales of the Nyx sports store."""

    def __init__(self, items_file="data/products.CSV",
                 suppliers_file="data/suppliers.CSV",
                 sales_file="data/sales.CSV"):
        """Create a manager that knows where the data files are.

        Args:
            items_file: path of the CSV file holding the items.
            suppliers_file: path of the CSV file holding the suppliers.
            sales_file: path of the CSV file holding the sales.
            """

        self.items_file = items_file
        self.suppliers_file = suppliers_file
        self.sales_file = sales_file
        # Uses a dictionary to find products quickly with the ID.
        self.items = {}
        self.suppliers = {}
        # Uses a list to store all sales records.
        self.sales = []

    def _read_rows(self, filename):
        """Returns the data rows of a CSV file.

        if the file does not exist,  a note is printed and an empty list
        is returned, so the program can still start."""
        try:
            with open(filename, newline="", encoding="utf-8") as file:
                reader = csv.reader(file)
                next(reader, None)
                return list(reader)
        except FileNotFoundError:
            print(f"Note: {filename} was not found. Starting with no data.")
            return []

    def _write_rows(self, filename, header, rows):
        """Write a header row and then all the data rows to a CSV file."""
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(rows)
    # Skips damaged or incorrect rows, preventing errors

    def load_data(self):
        """Load the items, suppliers and sales from the CSV files

           ROWS that are damaged (missing columns or wrong number types)
           are skipped with a message instead of crashing the program."""

        self.items = {}
        self.suppliers = {}
        self.sales = []

        for row in self._read_rows(self.items_file):
            try:
                item = SportsItem(row[0], row[1], row[2], row[3],
                                  float(row[4]), int(row[5]),
                                  int(row[6]), row[7])
                self.items[item.item_id] = item
            except (ValueError, IndexError):
                print(f"Skipping invalid item row: {row}")

        for row in self._read_rows(self.suppliers_file):
            try:
                supplier = Supplier(row[0], row[1], row[2], row[3])
                self.suppliers[supplier.supplier_id] = supplier
            except IndexError:
                print(f"Skipping invalid supplier row: {row}")

        for row in self._read_rows(self.sales_file):
            try:
                sale = Sale(row[0], row[1], int(row[2]), float(row[3]),
                            row[4], float(row[5]))
                self.sales.append(sale)
            except (ValueError, IndexError):
                print(f"Skipping invalid sale row: {row}")

    def save_data(self):
        """Save items, suppliers and sales back to their CSV files."""
        item_rows = [item.to_csv_row() for item in self.items.values()]
        supplier_rows = [sup.to_csv_row() for sup in self.suppliers.values()]
        sale_rows = [sale.to_csv_row() for sale in self.sales]
        self._write_rows(self.items_file, ITEM_HEADER, item_rows)
        self._write_rows(self.suppliers_file, SUPPLIER_HEADER, supplier_rows)
        self._write_rows(self.sales_file, SALE_HEADER, sale_rows)

    def _find_item(self, item_id):
        """Return the item with the given ID.

        Raises:
            ValueError: if no item has that ID.
        """
        item = self.items.get(item_id.strip().upper())
        if item is None:
            raise ValueError(f"No item found with ID '{item_id}'.")
        return item

    def add_product(self, item_id, name, category, brand, price,
                    quantity, reorder_level, supplier_id):
        """Create a new item and add it to the shop.

        Raises:
            ValueError: if the ID already already exists, supplier is unknown,
                or the price or quantities aren't valid.
        """
        item_id = item_id.strip().upper()
        supplier_id = supplier_id.strip().upper()
        if item_id in self.items:
            raise ValueError(f"Item ID {item_id} already exists.")
        if supplier_id not in self.suppliers:
            raise ValueError(f"Unknown supplier ID {supplier_id}.")
        if price <= 0:
            raise ValueError("Price must be greater than zero.")
        if quantity < 0 or reorder_level < 0:
            raise ValueError(
                "Quantity and reorder level cannot be negative.")
        item = SportsItem(item_id, name, category, brand, price,
                          quantity, reorder_level, supplier_id)
        self.items[item_id] = item
        return item

    def search_product(self, keyword):
        """Return a list of items whose name, category or brand matches.

        the searches ignores capital letters.
        """
        keyword = keyword.strip().lower()
        return [item for item in self.items.values()
                if keyword in item.name.lower()
                or keyword in item.category.lower()
                or keyword in item.brand.lower()]
    # Checks if the discount is valid
    # before calculating the final price

    def sell_product(self, item_id, quantity, discount_percent=0):
        """Sell an item: records the sale and reduces the stock.

        Returns:
            the new Sale object.

        Raises:
            ValueError: if the item does not exist, the discount is not
            between 0 and 100, or there is not enough stock.
        """
        item = self._find_item(item_id)
        sale_id = f"SA{len(self.sales) + 1:03d}"
        sale = Sale(sale_id, item_id, quantity, item.price,
                    date.today().isoformat())
        sale.apply_discount(discount_percent)
        item.remove_stock(quantity)
        self.sales.append(sale)
        return sale

    def restock_product(self, item_id, amount):
        """Add new stock to an item and return the updated item.

        Raises:
            ValueError: if the item does not exist or the amount is
            not greater than zero.
        """
        item = self._find_item(item_id)
        item.add_stock(amount)
        return item

    def low_stock_report(self):
        """Return a list of next lines, one for each low_stock item.

        Each line also shows the contact details of the supplier.
        """
        lines = []
        for item in self.items.values():
            if item.is_low_stock():
                supplier = self.suppliers.get(item.supplier_id)
                if supplier is None:
                    contact = "Supplier not found"
                else:
                    contact = supplier.get_contact_info()
                lines.append(f"{item.name} | Stock: {item.quantity} "
                             f"(reorder at {item.reorder_level}) | "
                             f"{contact}")
        return lines
    # Report title : writes the title of the sales report.
    # Column headings : Writes name of eadch column.
    # Sales details : Writes details of each sale.
    # Total sales : Writes the total amount earned from sales.

    def sales_report(self, filename="reports/sales_report.txt"):
        """Write all the sales to a text file and return the total revenue."""
        total = 0
        for sale in self.sales:
            total += sale.calculate_total()
        with open(filename, "w", encoding="utf-8") as file:
            file.write("NYX SPORTS STORE - SALES REPORT\n")
            file.write(f"Created on {date.today().isoformat()}\n\n")
            for sale in self.sales:
                file.write(sale.get_summary() + "\n")
            file.write(f"\nNumber of sales: {len(self.sales)}\n")
            file.write(f"Total revenue: EUR {total:.2f}\n")
        return round(total, 2)
