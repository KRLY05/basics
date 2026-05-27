import sqlite3
import duckdb
from fastapi import FastAPI, HTTPException, Depends
from basics.schemas import MessageData
import basics.services as services
from basics.dependencies import get_sqlite_conn, get_duckdb_conn

app = FastAPI(title="Basics API", docs_url="/docs", openapi_url="/openapi.json")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/messages")
def create_message(
    data: MessageData, conn: sqlite3.Connection = Depends(get_sqlite_conn)
):
    try:
        saved_data = services.save_message(data, conn)
        return {"status": "success", "message": "Message saved", "data": saved_data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/analytics")
def get_analytics(duck_conn: duckdb.DuckDBPyConnection = Depends(get_duckdb_conn)):
    try:
        df = services.get_hourly_analytics(duck_conn)
        return {"data": df.to_dicts()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
