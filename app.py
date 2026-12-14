"""PauseBuy: see what a purchase costs in days of saving, then decide."""
import math
import os
import sqlite3

from flask import Flask, jsonify, request, send_file

app = Flask(__name__)
DB = os.environ.get("DB_PATH", "events.db")
EVENTS = {"visit", "checked", "skip", "wait", "buy"}


def db():
    con = sqlite3.connect(DB)
    con.execute(
        "CREATE TABLE IF NOT EXISTS events ("
        "session TEXT, name TEXT, variant TEXT, "
        "UNIQUE(session, name))"
    )
    return con


def body():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


@app.get("/")
def home():
    return send_file("index.html")


@app.post("/api/check")
def check():
    try:
        price = float(body()["price"])
        savings = float(body()["monthly_savings"])
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Enter both numbers."), 400
    if not (0 < price <= 1e9 and 0 < savings <= 1e9):
        return jsonify(error="Numbers must be greater than zero."), 400
    return jsonify(days=math.ceil(price * 30 / savings))


@app.post("/api/event")
def event():
    d = body()
    session, name, variant = d.get("session"), d.get("name"), d.get("variant")
    if (not isinstance(session, str) or not 0 < len(session) <= 64
            or name not in list(EVENTS) or variant not in ("A", "B")):
        return jsonify(error="Bad event"), 400
    con = db()
    with con:
        con.execute("INSERT OR IGNORE INTO events VALUES (?, ?, ?)",
                    (session, name, variant))
    con.close()
    return "", 204


@app.get("/api/funnel")
def funnel():
    con = db()
    rows = con.execute(
        "SELECT variant, name, COUNT(*) FROM events GROUP BY variant, name"
    ).fetchall()
    con.close()
    result = {v: {e: 0 for e in sorted(EVENTS)} for v in "AB"}
    for variant, name, count in rows:
        result[variant][name] = count
    return jsonify(result)


if __name__ == "__main__":
    app.run()
