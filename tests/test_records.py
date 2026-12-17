
import pytest
import sqlite3

from app_model.records import load_data, get_all_records


@pytest.fixture
def conn():
    # Create a temporary database for testing
    connection = sqlite3.connect(":memory:")

    yield connection

    connection.close()


def test_load_data(conn):
    load_data(conn)

    df = get_all_records(conn)

    assert len(df) > 0


def test_get_all_records(conn):
    load_data(conn)

    df = get_all_records(conn)

    assert not df.empty


def test_records_columns(conn):
    load_data(conn)

    df = get_all_records(conn)

    assert list(df.columns) == [
        "country",
        "continent",
        "cases",
        "deaths",
        "population"
    ]
