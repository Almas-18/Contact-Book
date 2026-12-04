
# 1. Add Contact
def add_contact(contacts, name, phone, email, address):

    if not name or not phone or not email or not address:
        return False, "All fields are required"

    for contact in contacts:
        if contact["phone"] == phone:
            return False, "Phone number already exists"

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)

    return True, "Contact added successfully"


# 2. View Contacts
def view_contacts(contacts):

    if not contacts:
        return False, "No contacts found"

    return True, contacts


# 3. Search Contact
def search_contact(contacts, keyword):

    results = []

    for contact in contacts:
        if (
            keyword.lower() in contact["name"].lower()
            or keyword in contact["phone"]
        ):
            results.append(contact)

    if not results:
        return False, "Contact not found"

    return True, results


# 4. Update Contact
def update_contact(contacts, phone, updated_details):

    for contact in contacts:

        if contact["phone"] == phone:

            contact.update(updated_details)

            return True, "Contact updated successfully"

    return False, "Contact not found"


# 5. Delete Contact
def delete_contact(contacts, phone):

    for contact in contacts:

        if contact["phone"] == phone:

            contacts.remove(contact)

            return True, "Contact deleted successfully"

    return False, "Contact not found"
