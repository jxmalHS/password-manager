from manager import PasswordManager

def main():
    pm = PasswordManager()

    while True:
        print("\n--- Password Manager ---")
        print("1. Add password")
        print("2. Check password")
        print("3. List services")
        print("4. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            service = input("Enter service name: ")
            password = input("Enter password: ")
            pm.add_password(service, password)

        elif choice == "2":
            service = input("Enter service name: ")
            password = input("Enter password to check: ")
            pm.get_password(service, password)

        elif choice == "3":
            pm.list_services()

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()