
import tkinter as tk
from tkinter import ttk, messagebox

from contact_manager import ContactManager


# ================= MAIN WINDOW =================

root = tk.Tk()

root.title("Contact Book Application")
root.geometry("900x650")
root.configure(bg="#f2f4f7")

# Create ContactManager object
manager = ContactManager()


# ================= HEADER =================

header = tk.Frame(root, bg="#2c3e50", height=70)
header.pack(fill="x")

title = tk.Label(
    header,
    text="CONTACT BOOK APPLICATION",
    font=("Arial", 20, "bold"),
    bg="#2c3e50",
    fg="white"
)
title.pack(pady=18)


# ================= INPUT FRAME =================

input_frame = tk.LabelFrame(
    root,
    text="Contact Details",
    font=("Arial", 12, "bold"),
    bg="white",
    padx=20,
    pady=15
)
input_frame.pack(fill="x", padx=20, pady=15)


# Name
tk.Label(
    input_frame,
    text="Name:",
    bg="white"
).grid(row=0, column=0, sticky="w", pady=8)

name_entry = tk.Entry(input_frame, width=35)
name_entry.grid(row=0, column=1, padx=10)


# Phone
tk.Label(
    input_frame,
    text="Phone:",
    bg="white"
).grid(row=0, column=2, sticky="w", pady=8)

phone_entry = tk.Entry(input_frame, width=35)
phone_entry.grid(row=0, column=3, padx=10)


# Email
tk.Label(
    input_frame,
    text="Email:",
    bg="white"
).grid(row=1, column=0, sticky="w", pady=8)

email_entry = tk.Entry(input_frame, width=35)
email_entry.grid(row=1, column=1, padx=10)


# Address
tk.Label(
    input_frame,
    text="Address:",
    bg="white"
).grid(row=1, column=2, sticky="w", pady=8)

address_entry = tk.Entry(input_frame, width=35)
address_entry.grid(row=1, column=3, padx=10)


# ================= HELPER FUNCTIONS =================

def clear_fields():

    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

    contact_table.selection_remove(contact_table.selection())


def refresh_table():

    # Remove old table records
    for item in contact_table.get_children():
        contact_table.delete(item)

    # Get contacts from JSON
    success, result = manager.view_contacts()

    if success:
        for contact in result:
            contact_table.insert(
                "",
                tk.END,
                values=(
                    contact["name"],
                    contact["phone"],
                    contact["email"],
                    contact["address"]
                )
            )


# ================= ADD CONTACT =================

def add_contact_gui():

    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()

    success, result = manager.add_contact(
        name, phone, email, address
    )

    if success:
        messagebox.showinfo("Success", result)

        clear_fields()
        refresh_table()

    else:
        messagebox.showerror("Error", result)


# ================= VIEW CONTACTS =================

def view_contacts_gui():

    refresh_table()


# ================= SEARCH CONTACT =================

def search_contact_gui():

    keyword = search_entry.get().strip()

    if not keyword:
        messagebox.showwarning(
            "Warning",
            "Please enter a name or phone number"
        )
        return

    success, result = manager.search_contact(keyword)

    # Clear existing table
    for item in contact_table.get_children():
        contact_table.delete(item)

    if success:
        for contact in result:
            contact_table.insert(
                "",
                tk.END,
                values=(
                    contact["name"],
                    contact["phone"],
                    contact["email"],
                    contact["address"]
                )
            )
    else:
        messagebox.showinfo("Search Result", result)


# ================= SELECT CONTACT =================

def select_contact(event):

    selected_item = contact_table.selection()

    if not selected_item:
        return

    values = contact_table.item(
        selected_item[0],
        "values"
    )

    clear_fields()

    name_entry.insert(0, values[0])
    phone_entry.insert(0, values[1])
    email_entry.insert(0, values[2])
    address_entry.insert(0, values[3])


# ================= UPDATE CONTACT =================

def update_contact_gui():

    phone = phone_entry.get().strip()

    updated_details = {
        "name": name_entry.get().strip(),
        "email": email_entry.get().strip(),
        "address": address_entry.get().strip()
    }

    if not all(updated_details.values()) or not phone:
        messagebox.showwarning(
            "Warning",
            "Please fill all fields"
        )
        return

    success, result = manager.update_contact(
        phone, updated_details
    )

    if success:
        messagebox.showinfo("Success", result)

        clear_fields()
        refresh_table()

    else:
        messagebox.showerror("Error", result)


# ================= DELETE CONTACT =================

def delete_contact_gui():

    phone = phone_entry.get().strip()

    if not phone:
        messagebox.showwarning(
            "Warning",
            "Please select a contact first"
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this contact?"
    )

    if confirm:
        success, result = manager.delete_contact(phone)

        if success:
            messagebox.showinfo("Success", result)

            clear_fields()
            refresh_table()

        else:
            messagebox.showerror("Error", result)


# ================= BUTTON FRAME =================

button_frame = tk.Frame(root, bg="#f2f4f7")
button_frame.pack(pady=10)


tk.Button(
    button_frame,
    text="Add Contact",
    width=15,
    command=add_contact_gui
).grid(row=0, column=0, padx=8)


tk.Button(
    button_frame,
    text="Update",
    width=15,
    command=update_contact_gui
).grid(row=0, column=1, padx=8)


tk.Button(
    button_frame,
    text="Delete",
    width=15,
    command=delete_contact_gui
).grid(row=0, column=2, padx=8)


tk.Button(
    button_frame,
    text="Clear",
    width=15,
    command=clear_fields
).grid(row=0, column=3, padx=8)


tk.Button(
    button_frame,
    text="View All",
    width=15,
    command=view_contacts_gui
).grid(row=0, column=4, padx=8)


# ================= SEARCH FRAME =================

search_frame = tk.Frame(root, bg="#f2f4f7")
search_frame.pack(fill="x", padx=20, pady=10)


tk.Label(
    search_frame,
    text="Search Contact:",
    bg="#f2f4f7",
    font=("Arial", 11)
).pack(side="left")


search_entry = tk.Entry(search_frame, width=40)
search_entry.pack(side="left", padx=10)


tk.Button(
    search_frame,
    text="Search",
    command=search_contact_gui
).pack(side="left")


# ================= CONTACT TABLE =================

table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)


columns = ("Name", "Phone", "Email", "Address")


contact_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)


for column in columns:

    contact_table.heading(
        column,
        text=column
    )

    contact_table.column(
        column,
        width=180
    )


contact_table.pack(fill="both", expand=True)

# Select a row to load its details into the input fields
contact_table.bind(
    "<<TreeviewSelect>>",
    select_contact
)


# Display saved contacts when application starts
refresh_table()


# ================= RUN APPLICATION =================

root.mainloop()
