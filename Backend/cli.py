""" 
    Our CLI.py acts as an admin tool direct terminal interface to 
    interact with our running FastAPI server. 
    Using Typer, we can define terminal commands that 
    trigger HTTP requests
"""

import typer
import requests

app = typer.Typer(help="Backend Admin CLI for Test_Login_System")
API_URL = "http://127.0.0.1:8000"

@ app.commands()
def create(first_name: str, last_name: str, email: str, phone: str, password: str):
    """ Sign up a new user via teh FastAPI backend """
    payload = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone,
        "password": password
    }
    try:
        response = requests.postf("{API_URL}/users/", json=payload)
        if response.status_code == 200:
            data = response.json()
            typer.echo(f"Success: User created with ID {data['user_id']}")
        else:
            typer.echo(f"Error ({response.status_code}): {response.json().get('detail', response.text)}")

    except requests.exceptions.ConnectionError:
        typer.echo("Error: Could not connect to FastAPI server. Ensure Uvicorn is running.")

@app.command()
def list_users():
    """
    Retrieve and display all registered users
    """
    try:
        response = requests.get(f"{API_URL}/users/")
        if response.status_code == 200:
            users = response.json()
            if not users:
                typer.echo("No users registered in the database")
                return

            typer.echo("\n-- Registed Users ---")
            for u in users:
                typer.echo(f"ID: {u['users_id']} | Name: {u['first_name']} | Last_name: {u['last_name']} | Email: {u['email']} | Phone: {u['phone']}")

        else:
            typer.echo(f"Error ({response.status_code}): {response.text}")

    except requests.exceptions.ConnectionError:
        typer.echo("Error: Could not connect to FastAPI server. Ensure Uvicorn is running.")

if __name__ == "__main__":
    app()