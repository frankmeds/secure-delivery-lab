# ABOUTME: In-memory SQLite store of fictional services and their owners.
# ABOUTME: Queries use parameters, so user input is never part of the SQL text.
import sqlite3


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:", check_same_thread=False)
    connection.execute("CREATE TABLE services (name TEXT, owner TEXT)")
    connection.executemany(
        "INSERT INTO services VALUES (?, ?)", [("payments", "team-a"), ("search", "team-b")]
    )
    return connection


def owner_of(connection: sqlite3.Connection, name: str) -> str | None:
    row = connection.execute("SELECT owner FROM services WHERE name = ?", (name,)).fetchone()
    return row[0] if row else None
