import json
import os
from cryptography.fernet import Fernet

DATA_FILE = "passwords.json"
KEY_FILE = "key.key"

# -------------------------------
# Generate encryption key
# -------------------------------
def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)

# -------------------------------
# Load encryption key
# -------------------------------
def load_key():
    if not os.path.exists(KEY_FILE):
        generate_key()
    return open(KEY_FILE, "rb").read()

key = load_key()
cipher = Fernet(key)

# -------------------------------
# Load stored passwords
# -------------------------------
def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return {}

# -------------------------------
# Save passwords
# -------------------------------
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# -------------------------------
# Add password
# -------------------------------
def add_password():
    site = input("Enter website: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    encrypted = cipher.encrypt(password.encode()).decode()

    data = load_data()
    data[site] = {
        "username": username,
        "password": encrypted
    }

    save_data(data)
    print("Password saved successfully.\n")

# -------------------------------
# View passwords
# -------------------------------
def view_passwords():
    data = load_data()

    if not data:
        print("No passwords stored.\n")
        return

    for site, info in data.items():
        decrypted = cipher.decrypt(info["password"].encode()).decode()

        print(f"Site: {site}")
        print(f"Username: {info['username']}")
        print(f"Password: {decrypted}")
        print("---------------------")

# -------------------------------
# Search password
# -------------------------------
def search_password():
    site = input("Enter website to search: ")

    data = load_data()

    if site in data:
        decrypted = cipher.decrypt(data[site]["password"].encode()).decode()

        print("\nFound:")
        print("Username:", data[site]["username"])
        print("Password:", decrypted)
        print()
    else:
        print("Website not found.\n")

# -------------------------------
# Delete password
# -------------------------------
def delete_password():
    site = input("Enter website to delete: ")

    data = load_data()

    if site in data:
        del data[site]
        save_data(data)
        print("Password deleted.\n")
    else:
        print("Website not found.\n")

# -------------------------------
# Master Password
# -------------------------------
MASTER_PASSWORD = "admin123"

entered = input("Enter Master Password: ")

if entered != MASTER_PASSWORD:
    print("Access Denied")
    exit()

# -------------------------------
# Main Menu
# -------------------------------
while True:

    print("\nPassword Manager")
    print("1 Add Password")
    print("2 View Passwords")
    print("3 Search Password")
    print("4 Delete Password")
    print("5 Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_password()

    elif choice == "2":
        view_passwords()

    elif choice == "3":
        search_password()

    elif choice == "4":
        delete_password()

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid option\n")