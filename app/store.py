# ABOUTME: In-memory SQLite store of fictional services and their owners.
# ABOUTME: UNSAFE ON PURPOSE in this branch: the query is built from user input.
import sqlite3


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:", check_same_thread=False)
    connection.execute("CREATE TABLE services (name TEXT, owner TEXT)")
    connection.executemany(
        "INSERT INTO services VALUES (?, ?)", [("payments", "team-a"), ("search", "team-b")]
    )
    return connection


def owner_of(connection: sqlite3.Connection, name: str) -> str | None:
    row = connection.execute(f"SELECT owner FROM services WHERE name = '{name}'").fetchone()
    return row[0] if row else None
