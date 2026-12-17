import bcrypt
from pathlib import Path

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"

def hash_password(password):
    password_bytes = password.encode('utf-8')
    generate_salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, generate_salt)
    return f"hashed_{password}"

def register_user(username, password):
    with open(USERS_FILE, "a") as f:
        f.write(f"{username},{hash_password(password)}\n")
    print(f"User '{username}' registered successfully.")


if __name__ == "__main__":
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    register_user(username, password)
