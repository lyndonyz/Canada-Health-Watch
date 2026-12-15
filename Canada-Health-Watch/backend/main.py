import os
from contextlib import asynccontextmanager

import psycopg
from fastapi import FastAPI

DATABASE_URL = os.environ["DATABASE_URL"]


def get_conn():
    return psycopg.connect(DATABASE_URL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Runs once when the backend starts
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS health_stats (
                id serial PRIMARY KEY,
                region text NOT NULL,
                indicator text NOT NULL,
                value numeric NOT NULL
            )
            """
        )
        count = conn.execute("SELECT count(*) FROM health_stats").fetchone()[0]
        if count == 0:
            conn.execute(
                """
                INSERT INTO health_stats (region, indicator, value) VALUES
                ('Ontario', 'sample indicator', 10.5),
                ('Quebec', 'sample indicator', 8.2),
                ('British Columbia', 'sample indicator', 12.1)
                """
            )
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/hello")
def hello():
    return {"message": "hello from the backend"}


@app.get("/api/stats")
def stats():
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT region, indicator, value FROM health_stats ORDER BY id"
        ).fetchall()
    return [{"region": r[0], "indicator": r[1], "value": float(r[2])} for r in rows]