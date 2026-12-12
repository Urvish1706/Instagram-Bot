import sqlite3
from config import DB_PATH

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS activity (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                action TEXT NOT NULL,
                details TEXT,
                created_at DATETIME
                DEFAULT CURRENT_TIMESTAMP
            )
        """)

def add_activity(action, details=""):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO activity (action, details) VALUES (?, ?)",
            (action, details)
        )

def get_activity():
    with sqlite3.connect(DB_PATH) as conn:
        return conn.execute(
            "SELECT * FROM activity ORDER BY id DESC"
        ).fetchall()