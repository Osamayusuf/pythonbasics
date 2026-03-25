import json
from datetime import datetime

contacts = []

# ─────────────────────────────────────────
#  MENU
# ─────────────────────────────────────────

def show_menu():
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
    print("6. Update Contact")
    print("7. Birthdays This Month")
    print("========================")

# ─────────────────────────────────────────
#  CRUD OPERATIONS
# ─────────────────────────────────────────

def add_contact():
    global contacts
    name = input("enter name: ")

    # block duplicates
    for contact in contacts:
        if name.lower() == contact["name"].lower():
            print(f"❌ {name} already exists!")
            return

    phone = input("enter phone: ")

    # phone must be digits only
    if not phone.isdigit():
        print("❌ invalid phone number! numbers only!")
        return

    # phone must be at least 10 digits
    if len(phone) < 10:
        print("❌ phone must be at least 10 digits!")
        return

    email = input("enter email: ")
    birthday = input("enter birthday (DD-MM): ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "birthday": birthday
    }

    contacts.append(contact)
    print(f"{name} added successfully!")


def view_contacts():
    global contacts
    if len(contacts) == 0:
        print("no contacts yet!")
    else:
        print("\n===== ALL CONTACTS =====")
        for i, contact in enumerate(contacts, 1):
            print(f"{i}. {contact['name']} | {contact['phone']} | {contact['email']}")
        print(f"\nTotal contacts: {len(contacts)}")


def search_contact():
    name = input("enter name to search: ")
    found = False
    for contact in contacts:
        if name.lower() in contact["name"].lower():
            print(f"Found: {contact['name']} | {contact['phone']} | {contact['email']}")
            found = True
    if not found:
        print("contact not found!")


def update_contact():
    global contacts
    name = input("enter name to update: ")
    for contact in contacts:
        if name.lower() == contact["name"].lower():
            print(f"Updating {name}... (press Enter to keep current value)")
            new_name  = input(f"new name  ({contact['name']}): ")
            new_phone = input(f"new phone ({contact['phone']}): ")
            new_email = input(f"new email ({contact['email']}): ")
            if new_name:  contact["name"]  = new_name
            if new_phone: contact["phone"] = new_phone
            if new_email: contact["email"] = new_email
            print("contact updated successfully!")
            return
    print("contact not found!")


def delete_contact():
    global contacts
    name = input("enter name to delete: ")
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            print(f"{name} deleted!")
            return
    print("contact not found!")

# ─────────────────────────────────────────
#  BIRTHDAY CHECKER
# ─────────────────────────────────────────

def birthday_this_month():
    global contacts
    current_month = datetime.now().month
    found = False
    print("\n===== BIRTHDAYS THIS MONTH =====")
    for contact in contacts:
        if contact.get("birthday"):
            day, month = contact["birthday"].split("-")
            if int(month) == current_month:
                print(f"🎂 {contact['name']} | Birthday: {contact['birthday']}")
                found = True
    if not found:
        print("no birthdays this month!")

# ─────────────────────────────────────────
#  SAVE / LOAD
# ─────────────────────────────────────────

def save_contacts():
    with open("contacts.json", "w") as f:
        json.dump(contacts, f)
    print("contacts saved!")


def load_contacts():
    global contacts
    try:
        with open("contacts.json", "r") as f:
            contacts = json.load(f)
    except FileNotFoundError:
        contacts = []

# ─────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────

load_contacts()

while True:
    show_menu()
    choice = input("enter choice (1-7): ")

    if choice == "1":
        add_contact()
        save_contacts()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
        save_contacts()
    elif choice == "5":
        save_contacts()
        print("goodbye!")
        break
    elif choice == "6":
        update_contact()
        save_contacts()
    elif choice == "7":
        birthday_this_month()
    else:
        print("invalid choice! enter 1-7")   