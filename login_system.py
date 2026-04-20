import json
import bcrypt

FILE = "login_system.json"

def main():
    while True:
        print("\n1. Register\n2. Login\n3. Exit\n")
        choice = input("Enter your choice: ").strip()
        if not choice.isdigit():
            print("Invalid input")
            continue
        choice = int(choice)
        match choice:
            case 1:
                register()
            case 2:
                login()
            case 3:
                print("Exiting...")
                break
            case _:
                print("Invalid choice")

def save(data):
    with open(FILE, "w") as file:
        json.dump(data, file, indent=4)
        

def load():
    try:
        with open(FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    

def register():
    username = input("Enter username: ").strip()
    if not username:
        print("Username cannot be empty")
        return
    data = load()
    if any(item["username"] == username for item in data):
        print("Username taken")
        return
    password = input("Enter password: ").encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password, salt).decode('utf-8')

    data.append({"username": username, "password": hashed_password})
    save(data)

def login():
    attempts = 3
    data = load()
    while attempts > 0:
        username = input("\nEnter username: ").strip()
        password = input("Enter password: ").encode('utf-8')

        user = next((u for u in data if u["username"] == username), None)
        if user and bcrypt.checkpw(password, user["password"].encode('utf-8')):
            print("\nLogin successful\n")
            return
        attempts -= 1
        print("\nInvalid details")
        print(f"{attempts} login attempt(s) remaining\n")

    print("Too many failed attempts.")

main()