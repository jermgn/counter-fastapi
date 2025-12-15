from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse
import psycopg2
import os
import time

app = FastAPI()

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "counterdb")
DB_USER = os.getenv("DB_USER", "counter")
DB_PASSWORD = os.getenv("DB_PASSWORD", "counter")

def wait_for_db():
    while True:
        try:
            conn = psycopg2.connect(
                host=DB_HOST,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD
            )
            conn.close()
            break
        except psycopg2.OperationalError:
            print("Waiting for database...")
            time.sleep(2)

def get_conn():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

@app.on_event("startup")
def startup():
    wait_for_db()
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS counter (
            id SERIAL PRIMARY KEY,
            value INTEGER NOT NULL
        )
    """)
    cur.execute("SELECT COUNT(*) FROM counter")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO counter (value) VALUES (0)")
    conn.commit()
    cur.close()
    conn.close()

@app.get("/", response_class=HTMLResponse)
def index():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT value FROM counter LIMIT 1")
    value = cur.fetchone()[0]
    cur.close()
    conn.close()

    return f"""
    <h1>Compteur : {value}</h1>
    <form action="/inc" method="post">
        <button>+</button>
    </form>
    <form action="/dec" method="post">
        <button>-</button>
    </form>
    """

@app.post("/inc")
def inc():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE counter SET value = value + 1")
    conn.commit()
    cur.close()
    conn.close()
    return RedirectResponse("/", status_code=303)

@app.post("/dec")
def dec():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE counter SET value = value - 1")
    conn.commit()
    cur.close()
    conn.close()
    return RedirectResponse("/", status_code=303)
