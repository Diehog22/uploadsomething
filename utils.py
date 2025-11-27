import sqlite3
from pathlib import Path
from typing import Optional, List, Dict

DB_PATH = Path("data/comments.db")
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

CREATE_SQL = """
CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    message TEXT NOT NULL,
    image_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    conn.execute(CREATE_SQL)
    conn.commit()
    conn.close()

def add_comment(username: Optional[str], message: str, image_path: Optional[str]):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO comments (username, message, image_path) VALUES (?, ?, ?)",
        (username, message, image_path),
    )
    conn.commit()
    conn.close()

def list_comments(limit: int = 100) -> List[Dict]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM comments ORDER BY id DESC LIMIT ?", (limit,))
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]
