import bcrypt
from user_info import User

    
def bcrypt_password(password):
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password_bytes, salt)
    hashed_password_str = hashed_password.decode('utf-8')
    return hashed_password_str

def decrypt_password(password, hashed_password_str):
    is_match = bcrypt.checkpw(
        password.encode('utf-8'),
        hashed_password_str.encode('utf-8')
    )
    return is_match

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
    hashed_password = bcrypt_password(password)


def forgot_signin():
    ...