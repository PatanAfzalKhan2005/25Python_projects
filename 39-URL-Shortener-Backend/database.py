import sqlite3

DB = "data/urls.db"

def init_db():

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS urls(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            long_url TEXT,
            short_code TEXT UNIQUE
        )
    """)

    conn.commit()
    conn.close()


def save_url(long_url, short_code):

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO urls (long_url, short_code) VALUES (?,?)",
        (long_url, short_code)
    )

    conn.commit()
    conn.close()


def get_url(code):

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("SELECT long_url FROM urls WHERE short_code=?", (code,))
    row = cur.fetchone()

    conn.close()

    return row[0] if row else None