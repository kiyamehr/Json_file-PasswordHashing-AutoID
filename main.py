import hashlib
import json
import os


def ask_information():
    user_name = input("Enter Your Name: ")
    user_age = input("Enter Your Age: ")
    user_age = int(user_age)
    user_pass = input("Enter Your Password: ")

    return user_name, user_age, user_pass


def hasher(password):
    # hashing the password:
    s = "5gz"
    pass_salt = password + s
    hashed_pass = hashlib.sha256(pass_salt.encode())
    print(hashed_pass.hexdigest())


def save_user(name, age, password):
    
    # loading the users_list
    if os.path.exists("users.json"):
        with open("users.json", "r") as read_file:
            users = json.load(read_file)
    else:
        users = []

    # for getting a Id
    with open("last_id.json", "r") as read_last_id:
        last_id = json.load(read_last_id)
        
    new_id = last_id + 1

    user = {
        "id": new_id,
        "Name": name,
        "Age": age,
        "Password": password,
    }

    users.append(user)

    with open("users.json", "w") as save_file:
        json.dump(users, save_file, indent=4)

    with open("last_id.json", "w") as save_id:
        json.dump(new_id, save_id)


name, age, password = ask_information()
hashed_pass = hash(password)
print(hashed_pass)

save_user(name, age, password)
