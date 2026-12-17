"""Module containing the SALE class for the sports store system."""


class Sale:
    """Shows one sale of the sports item."""
    # Saves the price when the sale happens,
    # so future price changes not affect old sales

    def __init__(self, sale_id, item_id, quantity, unit_price, date,
                 discount_percent=0):
        """Create a new sales record
        Args:
            sale_id: unique code for the sale, eg. "SA001"
            item_id: ID of the item that was sold, eg. "P001"
            quantity: number of items sold
            unit_price: price of one item at the time of sale
            date: date of the sale as text, eg. "2026-12-16"
            discount_percent: discount given, from 0 to 100 (default 0).
        """
        self.sale_id = sale_id
        self.item_id = item_id
        self.quantity = quantity
        self.unit_price = unit_price
        self.date = date
        self.discount_percent = discount_percent

    def apply_discount(self, percent):
        """Set the discount for this sale

        Raises:
            ValueError: if the percent is below 0 and 100.
        """
        if percent < 0 or percent > 100:
            raise ValueError("Discount must be between 0 and 100")
        self.discount_percent = percent
    # Rounds the total to 2 decimal places to avoid a long decimal number

    def calculate_total(self):
        """Returns the total value after discount."""
        full_price = self.unit_price * self.quantity
        discount_amount = full_price * self.discount_percent / 100
        return round(full_price - discount_amount, 2)

    def get_summary(self):
        """Returns a one line summary of the sale."""
        return (f"{self.sale_id} | {self.date} | {self.item_id} | "
                f"{self.quantity} x EUR {self.unit_price:.2f} | "
                f"Discount: {self.discount_percent}% | "
                f"Total: EUR {self.calculate_total():.2f}")

    def to_csv_row(self):
        """Returns the sales data as a list for the CSV file."""
        return [self.sale_id, self.item_id, self.quantity,
                self.unit_price, self.date, self.discount_percent]

    def __str__(self):
        """shows the same readable summary when the sale is printed."""
        return self.get_summary()
