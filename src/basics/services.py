import sqlite3
import duckdb
import polars as pl
from pathlib import Path
from datetime import datetime, timezone
from basics.schemas import MessageData

DATA_DIR = Path("data")
DATA_FILE = DATA_DIR / "messages.sqlite"


def init_db():
    DATA_DIR.mkdir(exist_ok=True)
    with sqlite3.connect(DATA_FILE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                user TEXT,
                message TEXT,
                timestamp DATETIME
            )
        """)


def save_message(
    data: MessageData, conn: sqlite3.Connection | None = None
) -> MessageData:
    init_db()
    if data.timestamp is None:
        data.timestamp = datetime.now(timezone.utc)

    if conn is None:
        with sqlite3.connect(DATA_FILE) as local_conn:
            local_conn.execute(
                "INSERT INTO messages (user, message, timestamp) VALUES (?, ?, ?)",
                (data.user, data.message, data.timestamp.isoformat()),
            )
    else:
        with conn:
            conn.execute(
                "INSERT INTO messages (user, message, timestamp) VALUES (?, ?, ?)",
                (data.user, data.message, data.timestamp.isoformat()),
            )
    return data


def get_hourly_analytics(
    duck_conn: duckdb.DuckDBPyConnection | None = None,
) -> pl.DataFrame:
    if not DATA_FILE.exists():
        return pl.DataFrame(schema={"hour": pl.String, "count": pl.Int64})

    if duck_conn is None:
        conn = duckdb.connect()
        conn.execute("LOAD sqlite")
    else:
        conn = duck_conn

    try:
        query = """
            SELECT strftime(date_trunc('hour', CAST(timestamp AS TIMESTAMP)), '%Y-%m-%d %H:00') AS hour, COUNT(*) AS count
            FROM sqlite_scan(?, 'messages')
            GROUP BY hour
            ORDER BY hour
        """
        return conn.execute(query, [str(DATA_FILE)]).pl()
    except Exception as e:
        raise RuntimeError(f"Error generating analytics: {e}")
    finally:
        if duck_conn is None:
            conn.close()
