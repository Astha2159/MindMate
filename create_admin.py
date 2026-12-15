"""
create_admin.py — one-time helper to seed the first admin_users row.

Run:
    python create_admin.py
Then follow the prompts. Uses the same DB_ENGINE/.env config as app.py.
"""
from getpass import getpass
from werkzeug.security import generate_password_hash
from database.db import query, init_db_if_needed

init_db_if_needed()


def main():
    email = input("Admin email: ").strip().lower()
    password = getpass("Admin password: ")
    confirm = getpass("Confirm password: ")

    if password != confirm:
        print("Passwords do not match.")
        return
    if len(password) < 8:
        print("Password must be at least 8 characters.")
        return

    existing = query("SELECT id FROM admin_users WHERE email = %s OR username = %s", [email, email], fetch="one")
    if existing:
        print("An admin with this email already exists.")
        return

    query("INSERT INTO admin_users (username, email, password_hash) VALUES (%s, %s, %s)",
          [email, email, generate_password_hash(password)], fetch="none")
    print(f"Admin '{email}' created successfully.")


if __name__ == "__main__":
    main()
