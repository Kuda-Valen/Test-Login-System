import requests

API_URL = "http://127.0.0.1:8000"
    


def login():
    print("\n-- Login Screen --\n")
    email = input("Enter Email: ").strip()
    password = input("Enter Password: ").strip()

    payload = {
        "email": email,
        "password": password
    }
    try:
        response = requests.post(f"{API_URL}/login/", json=payload)
        if response.status_code == 200:
            data = response.json()
            token = data['access_token']
            print(f"\nLogin Successful!")
            print(f"Logged in as: {data['email']} |User ID: ({data['user_id']})")
            print(f"JWT Access Token: {token[:20]}...")

            return token
        
        else:
            error_detail = response.json().get("detail", "Login failed.")
            print(f"\nError ({response.status_code}): {error_detail}")

    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect to backend server. Make sure Uvicorn is running.")

def signup():
    print("\n-- Sign Up Screen --\n")
    first_name = input("Enter Name: ").strip()
    last_name = input("Enter Last Name: ").strip()
    email = input("Enter Email Address: ").strip()
    phone = input("Enter Phone: ").strip()
    password = input("Enter Password: ").strip()

    payload = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone,
        "password": password
    }

    try:
        response = requests.post(f"{API_URL}/signup/", json=payload)
        if response.status_code == 200:
            data = response.json()
            print(f"\nAccount created successfully! Welcome, {data['first_name']} (User ID: {data['user_id']})")

        else:
            error_detail = response.json().get("detail", "Signup failed")
            print(f"\nError ({response.status_code}): {error_detail}")

    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect to backend server. Make sure Uvicorn is running.")

def forgot_signin():
    print("\nForgot password feature comming soon...")