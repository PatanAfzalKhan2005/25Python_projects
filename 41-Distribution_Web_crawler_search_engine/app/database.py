import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "crawlix.db"


def get_connection():
    """Create and return a SQLite connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize tables if they do not exist."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                crawled_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()


def save_page(url: str, content: str) -> None:
    """Insert or replace a crawled page."""
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO pages (url, content)
            VALUES (?, ?)
            ON CONFLICT(url) DO UPDATE SET
                content=excluded.content,
                crawled_at=CURRENT_TIMESTAMP
            """,
            (url, content),
        )
        conn.commit()


def search_pages(keyword: str):
    """Search pages by keyword using a simple case-insensitive LIKE query."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT url FROM pages WHERE LOWER(content) LIKE ? ORDER BY crawled_at DESC",
            (f"%{keyword.lower()}%",),
        ).fetchall()
    return [row["url"] for row in rows]


def total_indexed_pages() -> int:
    with get_connection() as conn:
        row = conn.execute("SELECT COUNT(*) AS total FROM pages").fetchone()
    return int(row["total"]) if row else 0
