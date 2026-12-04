
import json
from pathlib import Path

from contact_operations import (
    add_contact,
    view_contacts,
    search_contact,
    update_contact,
    delete_contact
)

DATA_FILE = Path(__file__).parent / "data" / "contacts.json"


class ContactManager:

    # 1. Add Contact
    def add_contact(self, name, phone, email, address):
        contacts = self.load_contacts()

        success, result = add_contact(
            contacts, name, phone, email, address
        )

        if success:
            self.save_contacts(contacts)

        return success, result

    # 2. View Contacts
    def view_contacts(self):
        contacts = self.load_contacts()
        return view_contacts(contacts)

    # 3. Search Contact
    def search_contact(self, keyword):
        contacts = self.load_contacts()
        return search_contact(contacts, keyword)

    # 4. Update Contact
    def update_contact(self, phone, updated_details):
        contacts = self.load_contacts()

        success, result = update_contact(
            contacts, phone, updated_details
        )

        if success:
            self.save_contacts(contacts)

        return success, result

    # 5. Delete Contact
    def delete_contact(self, phone):
        contacts = self.load_contacts()

        success, result = delete_contact(contacts, phone)

        if success:
            self.save_contacts(contacts)

        return success, result

    # 6. Load Contacts from JSON
    def load_contacts(self):
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    # 7. Save Contacts to JSON
    def save_contacts(self, contacts):
        with open(DATA_FILE, "w") as file:
            json.dump(contacts, file, indent=4)
