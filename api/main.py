import os
import psycopg
from fastapi import FastAPI

app = FastAPI()

DSN = (
    f"host={os.environ['DB_HOST']} "
    f"dbname={os.environ['POSTGRES_DB']} "
    f"user={os.environ['POSTGRES_USER']} "
    f"password={os.environ['POSTGRES_PASSWORD']}"
)

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/hello")
def hello(name: str = "world"):
    return {"message": f"Hello, {name}! (from FastAPI)"}

@app.post("/api/visit")
def visit():
    with psycopg.connect(DSN) as conn:
        row = conn.execute(
            "INSERT INTO visits DEFAULT VALUES RETURNING id"
        ).fetchone()
    return {"visitor": row[0]}

@app.get("/api/visits")
def visits():
    with psycopg.connect(DSN) as conn:
        count = conn.execute("SELECT count(*) FROM visits").fetchone()[0]
    return {"total": count}
