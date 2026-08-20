information about the database

**Postgres pgAdmin4**
Database: Test_login_system
Host name/address: localhost
Username: postgres
Password: ********
Port: 5433

Tables: Users; 

**Installing FastAPI, Pydantic**
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic typer requests
pip install pyjwt                   ---> To install JWT

**Starting the Apps**
uvicorn Backend.main:app --reload   ---> (This is for starting the backend server)
python Frontend/main.py             --->(this is for the front end appliation)
