"""Module containing the sportsItem class for the sport store system."""


class SportsItem:
    """Shows one item for sale in the sports store."""

    def __init__(self, item_id, name, category, brand, price,
                 quantity, reorder_level, supplier_id):
        """Creating a new sports item.
     Args:
        item_id: unique coded foe the item, eg. "P001".
        name; item name, eg. "Football Size 5".
        category: type of sport, eg. "Football".
        brand: brand name, eg. "Adidas".
        price: price of one item.
        quantity: number of items currently in stock.
        reorder_level: stock level at or below which we reorder.
        supplier_id: ID of the supplier who sells us this item.
     """
        self.item_id = item_id
        self.name = name
        self.category = category
        self.brand = brand
        self.price = price
        self.quantity = quantity
        self.reorder_level = reorder_level
        self.supplier_id = supplier_id

    def is_low_stock(self):
        """Returns True if the stock is at or below the reorder level."""
        # Rounds the total to 2 decimal places to avoid a long number
        return self.quantity <= self.reorder_level

    def add_stock(self, amount):
        """Increases the stock by the given amount.

        Raises:
           ValueError: if the amount is zero or negative.
           """
        if amount <= 0:
            raise ValueError("Amount to add must be greater than zero.")
        self.quantity += amount

    def remove_stock(self, amount):
        """Decreases the stock by the given amount.

        Raises:
            ValueError: if the amount is zero or negative, or if there is not
            enough stock available.
        """
        if amount <= 0:
            raise ValueError("Amount to remove must be greater than zero.")
        # Saves the price when the sale happens, so the old sales stay the same
        if amount > self.quantity:
            raise ValueError("Not enough stock available.")
        self.quantity -= amount

    def get_stock_value(self):
        """Returns the total value of this item's stock (price x quantity)."""
        return self.price * self.quantity

    def to_csv_row(self):
        """Returns the items data as a list, ready to write to a CSV file."""
        return [self.item_id, self.name, self.category, self.brand, self.price,
                self.quantity, self.reorder_level, self.supplier_id]

    def __str__(self):
        """Returns a readable one-line description of the item."""
        return (f"{self.item_id} | {self.name} | {self.category} | "
                f"{self.brand} | EUR {self.price:.2f} | "
                f"Stock: {self.quantity}")
