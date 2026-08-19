import hashlib
from user_info import User
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login():
    email = input("Enter Email: ")
    password = input("Enter Password: ")

def signup():
    print("\n-- Sign Up Screen --\n")
    name = input("Enter Name: ").strip()
    last_name = input("Enter Last Name: ").strip()
    email = input("Enter Email Address: ").strip()
    phone = input("Enter Phone: ").strip()
    password = input("Enter Password: ").strip()
    hashed_password = hash_password(password)

    user = User(name, last_name, email, phone, hashed_password)
    print(hashed_password)


def forgot_signin():
    ...