contacts = []

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts.append({"name": name, "phone": phone})
    print("Contact added successfully!")

def view_contacts():
    if not contacts:
        print("No contacts found.")
    else:
        for i, c in enumerate(contacts, 1):
            print(f"{i}. {c['name']} - {c['phone']}")

def search_contact():
    name = input("Enter name to search: ")
    for c in contacts:
        if c["name"].lower() == name.lower():
            print(f"Found: {c['name']} - {c['phone']}")
            return
    print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ")
    for c in contacts:
        if c["name"].lower() == name.lower():
            contacts.remove(c)
            print("Contact deleted successfully!")
            return
    print("Contact not found.")

while True:
    print("\n1. Add | 2. View | 3. Search | 4. Delete | 5. Exit")
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        break
    else:
        print("Invalid option!")
