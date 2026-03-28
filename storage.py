import json
import os

def load_passwords():
    if not os.path.exists("passwords.json"):
        return {}
    with open("passwords.json", "r") as f:
        return json.load(f)

def save_passwords(data):
    with open("passwords.json", "w") as f:
        json.dump(data, f, indent = 4)