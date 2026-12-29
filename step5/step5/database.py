"""SQLite storage for intern profiles and their role matches."""
import json
import sqlite3
from contextlib import closing

from config import Config


def connect():
    conn = sqlite3.connect(Config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    Config.DATABASE_PATH.parent.mkdir(exist_ok=True)
    with closing(connect()) as conn, conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                education TEXT NOT NULL,
                skills TEXT NOT NULL,
                interests TEXT NOT NULL,
                level TEXT NOT NULL,
                matches TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )"""
        )
        conn.execute("CREATE TABLE IF NOT EXISTS current_steps (id INTEGER PRIMARY KEY, steps TEXT NOT NULL)")
        conn.execute(
            """CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                done INTEGER NOT NULL,
                total INTEGER NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )"""
        )


def save_profile(profile, matches):
    with closing(connect()) as conn, conn:
        conn.execute(
            "INSERT INTO profiles (name, education, skills, interests, level, matches) "
            "VALUES (:name, :education, :skills, :interests, :level, :matches)",
            {**profile, "matches": json.dumps(matches)},
        )


def latest_profile():
    with closing(connect()) as conn:
        row = conn.execute("SELECT * FROM profiles ORDER BY id DESC LIMIT 1").fetchone()
    if row is None:
        return None
    return {**dict(row), "matches": json.loads(row["matches"])}


def save_steps(steps):
    """Stores the steps and adds a history entry when the counts change."""
    done, total = sum(s["done"] for s in steps), len(steps)
    with closing(connect()) as conn, conn:
        conn.execute("INSERT OR REPLACE INTO current_steps (id, steps) VALUES (1, ?)", (json.dumps(steps),))
        last = conn.execute("SELECT done, total FROM history ORDER BY id DESC LIMIT 1").fetchone()
        if last is None or (last["done"], last["total"]) != (done, total):
            conn.execute("INSERT INTO history (done, total) VALUES (?, ?)", (done, total))


def get_progress():
    with closing(connect()) as conn:
        row = conn.execute("SELECT steps FROM current_steps WHERE id = 1").fetchone()
        history = conn.execute("SELECT done, total, created_at FROM history ORDER BY id DESC LIMIT 10").fetchall()
    return {
        "steps": json.loads(row["steps"]) if row else None,
        "history": [dict(item) for item in history],
    }
