import bcrypt
from pathlib import Path

USER_PATH = Path(__file__).parent / "DATA" / "users.txt"

def generate_hash(password: str) -> str:
    """Generate a hashed password using bcrypt."""
    salt = bcrypt.gensalt()
    binary_password = password.encode('utf-8')
    hashed_password = bcrypt.hashpw(binary_password, salt)
    return hashed_password.decode('utf-8')

def is_valid_hash(password: str, hashed_password: str) -> bool:
    """Check if the provided password matches the hashed password."""
    binary_password = password.encode('utf-8')
    binary_hashed = hashed_password.encode('utf-8')
    return bcrypt.checkpw(binary_password, binary_hashed)

def register_user(username, password, path=USER_PATH):
    """Register a new user by storing their username and hashed password."""
    hashed_password = generate_hash(password)
    with open(path, 'a') as f:
        f.write(f"{username}:{hashed_password}\n")
        return True, f"User '{username}' registered successfully."

def login_user(username, password, path=USER_PATH):
    """Login a user by verifying their username and password."""
    if not path.exists():
        return False, "No users registered yet."
    
    with open(path, 'r') as f:
        for line in f:
            stored_username, stored_hashed_password = line.strip().split(':')
            if stored_username == username:
                if is_valid_hash(password, stored_hashed_password):
                    return True, "Login successful."
                else:
                    return False, "Incorrect password."
    return False, "Username not found."

if __name__ == "__main__":

    while True:
        choice = input("Choose an option: [1] Register, [2] Login, [3] Exit: ")
        if choice == '1':
            username = input("Enter a username: ")
            password = input("Enter a password: ")
            success, message = register_user(username, password)
            print(message)
        elif choice == '2':
            username = input("Enter a username: ")
            password = input("Enter a password: ")
            success, message = login_user(username, password)
            print(message)
        elif choice == '3':
            print("Exiting...")
            break