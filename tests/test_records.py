
import pytest
import sqlite3

from app_model.records import (
    load_data,
    get_all_records,
    initialize_records,
    add_record,
    update_record,
    delete_record
)


@pytest.fixture
def conn():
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
        "country", "continent", "cases", "deaths", "population"
    ]


def test_initialize_records_creates_missing_table_and_preserves_existing_data(conn):
    initialize_records(conn)
    add_record(conn, "Test Country", "Europe", 1000, 50, 50000)

    initialize_records(conn)

    df = get_all_records(conn)
    assert "Test Country" in df["country"].values


def test_add_record(conn):
    load_data(conn)
    result = add_record(conn, "Test Country", "Europe", 1000, 50, 50000)
    assert result is True


def test_update_record(conn):
    load_data(conn)
    add_record(conn, "Test Country", "Europe", 1000, 50, 50000)

    result = update_record(conn, "Test Country", "Asia", 2000, 100, 60000)
    assert result is True


def test_delete_record(conn):
    load_data(conn)
    add_record(conn, "Test Country", "Europe", 1000, 50, 50000)

    result = delete_record(conn, "Test Country")
    assert result is True
