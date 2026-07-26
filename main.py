from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import random
import string
import sqlite3

conn = sqlite3.connect("shortener.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS urls (
        code TEXT PRIMARY KEY,
        long_url TEXT NOT NULL
    )
""")
conn.execute("""
    CREATE TABLE IF NOT EXISTS clicks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT NOT NULL,
        clicked_at TEXT NOT NULL
    )
""")
conn.commit()
conn.close()

app = FastAPI()

class ShortenRequest(BaseModel):
    url: str


@app.post("/shorten")
def shorten_url(request: ShortenRequest):
    code = "".join(random.choices(string.ascii_letters + string.digits, k=6))

    conn = sqlite3.connect("shortener.db")
    conn.execute("INSERT INTO urls (code, long_url) VALUES (?, ?)", (code, request.url))
    conn.commit()
    conn.close()

    return {"code": code}


@app.get("/stats/{code}")
def get_stats(code: str):
    conn = sqlite3.connect("shortener.db")
    count = conn.execute("SELECT COUNT(*) FROM clicks WHERE code = ?", (code,)).fetchone()[0]
    conn.close()
    return {"code": code, "total_clicks": count}


@app.get("/go/{code}")
def redirect_to_url(code: str):
    conn = sqlite3.connect("shortener.db")
    row = conn.execute("SELECT long_url FROM urls WHERE code = ?", (code,)).fetchone()
    conn.execute("INSERT INTO clicks (code, clicked_at) VALUES (?, ?)", (code, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

    long_url = row[0]
    return RedirectResponse(url=long_url)


app.mount("/", StaticFiles(directory="static", html=True), name="static")
