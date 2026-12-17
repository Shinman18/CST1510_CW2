
import sqlite3
import bcrypt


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

def add_user(conn, user_name, password_hash):
    curr = conn.cursor()
    curr.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (user_name, generate_hash(password_hash)))
    conn.commit()

def register_user(conn, username, password):
    """Register a new user by storing their username and hashed password."""
    username = username.strip()
    if username == "" or ":" in username:
        return False, "Invalid username, cannot be empty or contain a colon."
    if len(password) < 8:
        return False, "Password must be at least 8 characters long." 

    add_user(conn, username, password) # add user to the database
    return True, "User registered successfully."

def get_user(conn, username):
    """Retrieve a user's information from the database."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    return cursor.fetchone()

def login_user(conn, username, password):
    """check a username and password. returns (True or false, message)."""
    _, username, stored_hashed_password = get_user(conn, username)
    if username.lower() == username.strip().lower():
        if is_valid_hash(password, stored_hashed_password):
            return True, "Login successful."
    return False, "Invalid username or password."