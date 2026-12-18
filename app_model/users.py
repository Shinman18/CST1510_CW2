
import sqlite3
import bcrypt


class User:
    """Represent a registered user."""

    def __init__(self, username, password_hash):
        self.username = username
        self.password_hash = password_hash

    def check_password(self, password):
        """Check whether the password matches the stored hash."""
        return is_valid_hash(password, self.password_hash)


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


def add_user(conn, user_name, password):
    curr = conn.cursor()
    curr.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (user_name, generate_hash(password))
    )
    conn.commit()


def register_user(conn, username, password):
    """Register a new user by storing their username and hashed password."""
    username = username.strip()

    if username == "" or ":" in username:
        return False, "Invalid username, cannot be empty or contain a colon."

    if len(password) < 8:
        return False, "Password must be at least 8 characters long."

    try:
        add_user(conn, username, password)
    except sqlite3.IntegrityError:
        return False, "Username already exists."

    return True, "User registered successfully."


def get_user(conn, username):
    """Retrieve a user's information from the database."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    return cursor.fetchone()


def login_user(conn, username, password):
    """Check a username and password."""
    user_data = get_user(conn, username.strip())

    if user_data is None:
        return False, "Invalid username or password."

    user = User(user_data[1], user_data[2])

    if user.check_password(password):
        return True, "Login successful."

    return False, "Invalid username or password."
