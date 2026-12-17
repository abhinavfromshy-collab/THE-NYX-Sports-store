"""Module containing the supplier section for Nyx sports retail store."""


class Supplier:
    """Represents a company that supplies items to the sports store."""
    # Stores the phone number as text

    def __init__(self, supplier_id, name, phone, email):
        """Create a new supplier-

        Args:
             supplier_id: unique code for the supplier, eg. "S001".
             name: company name.
             phone: contact phone number, stored as text.
             email: contact email address.
        """
        self.supplier_id = supplier_id
        self.name = name
        self.phone = phone
        self.email = email

    def get_contact_info(self):
        """Returns the supplier's name, phone number and email
        as one string."""
        return f"{self.name} | Phone: {self.phone} | Email: {self.email}"

    def update_phone(self, new_phone):
        """changes the supplier's phone number

                Raises:
            ValueError: if the new phone number is empty.
        """
        if new_phone.strip() == "":
            raise ValueError("Phone number cannot be empty.")
        self.phone = new_phone.strip()
    # Checks if the email is correct

    def is_valid_email(self):
        """Returns true if the email looks valid
           for example (has an @ and a dot)."""
        return "@" in self.email and "." in self.email.split("@")[-1]

    def to_csv_row(self):
        """Returns the supplier's date as a list for writing to a CSV file."""
        return [self.supplier_id, self.name, self.phone, self.email]

    def __str__(self):
        """Returns a one-line description of the supplier."""
        return f"{self.supplier_id} | {self.name}"
