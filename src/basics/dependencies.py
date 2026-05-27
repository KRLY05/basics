import sqlite3
import duckdb
from typing import Generator
import basics.services as services


def get_sqlite_conn() -> Generator[sqlite3.Connection, None, None]:
    conn = sqlite3.connect(services.DATA_FILE)
    try:
        yield conn
    finally:
        conn.close()


def get_duckdb_conn() -> Generator[duckdb.DuckDBPyConnection, None, None]:
    conn = duckdb.connect()
    conn.execute("LOAD sqlite")
    try:
        yield conn
    finally:
        conn.close()
