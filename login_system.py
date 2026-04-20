import json
import bcrypt

FILE = "login_system.json"

def main():
    while True:
        print("1. Register\n2. Login\n3. Exit\n")
        choice = int(input("Enter your choice: "))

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
    username = input("Enter username: ")
    data = load()
    if data:
        if data["username"] == username:
            print("Username taken")
            return
    password = input("Enter password: ").encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password, salt).decode('utf-8')

    data.append({"username":username, "password":hashed_password})
    save(data)

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    data = load()
    for item in data:
        if item["username"] != username:
            print("Invalid username")
            return
        else:
            password = password.encode('utf-8')
            if not bcrypt.checkpw(password, item["password"].encode('utf-8')):
                print("Invalid password")
                return
    
    print("\nLogin successfully\n")
main()