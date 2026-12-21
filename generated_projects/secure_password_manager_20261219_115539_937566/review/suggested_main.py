import sys
from typing import Optional
from password_manager.manager import PasswordManager
from password_manager.crypto import check_password_strength


def print_menu() -> None:
    """Prints the main menu options to the console."""
    print("\n=== SECURE PASSWORD MANAGER ===")
    print("1. View Vault Entries")
    print("2. Search Vault Entries")
    print("3. Add New Entry")
    print("4. Update Entry")
    print("5. Delete Entry")
    print("6. Check Password Strength")
    print("7. Exit")


def main() -> None:
    """Main entry point for the Secure Password Manager CLI application."""
    manager = PasswordManager()

    print("Welcome to Secure Password Manager!")
    try:
        if not manager.is_initialized():
            print("Vault is not initialized.")
            master_pass = input("Create a Master Password: ").strip()
            if len(master_pass) < 8:
                print("Master password is too short (min 8 characters). Exiting.")
                return
            manager.initialize_vault(master_pass)
            print("Vault initialized successfully!")

        # Unlock loop
        unlocked = False
        attempts = 3
        while attempts > 0 and not unlocked:
            master_pass = input("Enter Master Password to unlock vault: ").strip()
            if manager.unlock_vault(master_pass):
                unlocked = True
                print("Vault unlocked successfully!")
            else:
                attempts -= 1
                print(f"Incorrect password. Attempts remaining: {attempts}")

        if not unlocked:
            print("Vault remains locked. Exiting.")
            sys.exit(1)

        while True:
            print_menu()
            choice = input("Choose an option (1-7): ").strip()

            if choice == "1":
                entries = manager.view_entries()
                if not entries:
                    print("No entries found in vault.")
                else:
                    print("\n--- Vault Entries ---")
                    for e in entries:
                        print(f"ID: {e['id']} | Service: {e['service']} | Username: {e['username']} | Password: {e['password']}")

            elif choice == "2":
                query = input("Enter search query (service or username): ").strip()
                if not query:
                    print("Search query cannot be empty.")
                    continue
                entries = manager.search_entries(query)
                if not entries:
                    print("No matching entries found.")
                else:
                    print(f"\n--- Search Results ({len(entries)}) ---")
                    for e in entries:
                        print(f"ID: {e['id']} | Service: {e['service']} | Username: {e['username']} | Password: {e['password']}")

            elif choice == "3":
                service = input("Enter service name: ").strip()
                username = input("Enter username/email: ").strip()
                password = input("Enter password: ").strip()
                
                if not service or not username or not password:
                    print("Validation Error: Service, username, and password cannot be empty.")
                    continue

                if manager.add_entry(service, username, password):
                    print("Entry added successfully!")
                else:
                    print("Failed to add entry.")

            elif choice == "4":
                try:
                    entry_id_input = input("Enter entry ID to update: ").strip()
                    if not entry_id_input:
                        print("Invalid ID.")
                        continue
                    entry_id = int(entry_id_input)
                except ValueError:
                    print("Invalid ID format. Must be an integer.")
                    continue

                service = input("Enter new service name: ").strip()
                username = input("Enter new username/email: ").strip()
                password = input("Enter new password: ").strip()

                if not service or not username or not password:
                    print("Validation Error: Service, username, and password cannot be empty.")
                    continue

                if manager.update_entry(entry_id, service, username, password):
                    print("Entry updated successfully!")
                else:
                    print("Failed to update entry. Check ID.")

            elif choice == "5":
                try:
                    entry_id_input = input("Enter entry ID to delete: ").strip()
                    if not entry_id_input:
                        print("Invalid ID.")
                        continue
                    entry_id = int(entry_id_input)
                except ValueError:
                    print("Invalid ID format. Must be an integer.")
                    continue

                if manager.delete_entry(entry_id):
                    print("Entry deleted successfully!")
                else:
                    print("Failed to delete entry. Check ID.")

            elif choice == "6":
                pwd = input("Enter password to evaluate: ").strip()
                if not pwd:
                    print("Password cannot be empty.")
                    continue
                res = check_password_strength(pwd)
                print(f"Strength Score: {res['score']}/5")
                if res['feedback']:
                    print("Feedback:")
                    for fb in res['feedback']:
                        print(f" - {fb}")

            elif choice == "7":
                print("Exiting Password Manager. Stay secure!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")

    except (KeyboardInterrupt, EOFError):
        print("\nOperation cancelled. Exiting Password Manager safely.")
        sys.exit(0)


if __name__ == "__main__":
    main()