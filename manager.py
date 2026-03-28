from hashing import hash_password, check_password
from storage import load_passwords, save_passwords

class PasswordManager:
    def __init__(self):
        self.passwords = load_passwords()
    def add_password(self, service, password):
        hashed = hash_password(password)
        self.passwords[service] = hashed.decode('utf-8')
        save_passwords(self.passwords)
        print(f"Password for {service} saved.")
    def get_password(self, service, entered_password):
        if service not in self.passwords:
            print(f"No password found for {service}.")
            return
        stored = self.passwords[service].encode('utf-8')
        if check_password(entered_password, stored):
            print(f"Password for {service} is correct.")
        else:
            print("Wrong password.")
    def list_services(self):
        if not self.passwords:
            print("No passwords saved yet.")
        else:
            print("Saved services: ")
            for service in self.passwords:
                print(f" - {service}")

