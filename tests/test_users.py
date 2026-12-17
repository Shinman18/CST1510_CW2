
import pytest
import sqlite3

from app_model.schema import create_table
from app_model.users import register_user, login_user


@pytest.fixture
def conn():
    # Create a temporary database for testing
    connection = sqlite3.connect(":memory:")
    create_table(connection)

    yield connection

    connection.close()


def test_register_user(conn):
    result, message = register_user(conn, "Alex", "Password123")
    assert result == True


def test_empty_username(conn):
    result, message = register_user(conn, "", "Password123")
    assert result == False


def test_short_password(conn):
    result, message = register_user(conn, "Alex", "123")
    assert result == False


def test_duplicate_username(conn):
    register_user(conn, "Alex", "Password123")

    result, message = register_user(conn, "Alex", "Another123")
    assert result == False


def test_correct_login(conn):
    register_user(conn, "Alex", "Password123")

    result, message = login_user(conn, "Alex", "Password123")
    assert result == True


def test_incorrect_password(conn):
    register_user(conn, "Alex", "Password123")

    result, message = login_user(conn, "Alex", "WrongPassword")
    assert result == False


def test_nonexistent_user(conn):
    result, message = login_user(conn, "Nobody", "Password123")
    assert result == False


def test_username_with_colon(conn):
    result, message = register_user(conn, "Alex:123", "Password123")
    assert result == False
