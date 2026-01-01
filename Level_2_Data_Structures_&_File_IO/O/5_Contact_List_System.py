import json
import os

# Define the filename for data persistence
DB_FILE = "contacts.json"

def load_contacts():
    # Attempt to load existing data from the file
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            # Return empty dict if file is corrupted or empty
            return {}
    return {}

def save_contacts(contacts):
    # Write the current dictionary state to the file
    try:
        with open(DB_FILE, "w") as file:
            json.dump(contacts, file, indent=4)
        print("System: Data saved successfully.")
    except IOError:
        print("Error: Could not write to disk.")

def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    if name in contacts:
        print("Error: Contact already exists.")
        return

    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    
    # Store details in a dictionary
    contacts[name] = {
        "phone": phone,
        "email": email
    }
    save_contacts(contacts)
    print(f"Contact '{name}' added.")

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Contact List ---")
    for name, info in contacts.items():
        print(f"Name: {name} | Phone: {info['phone']} | Email: {info['email']}")
    print("--------------------")

def delete_contact(contacts):
    name = input("Enter name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print(f"Contact '{name}' deleted.")
    else:
        print("Error: Contact not found.")

def main():
    # Load data into memory at startup
    my_contacts = load_contacts()
    
    while True:
        print("\n=== Contact Management System ===")
        print("1. View Contacts")
        print("2. Add Contact")
        print("3. Delete Contact")
        print("4. Exit")
        
        choice = input("Select an option: ")
        
        if choice == '1':
            view_contacts(my_contacts)
        elif choice == '2':
            add_contact(my_contacts)
        elif choice == '3':
            delete_contact(my_contacts)
        elif choice == '4':
            print("Exiting system.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()