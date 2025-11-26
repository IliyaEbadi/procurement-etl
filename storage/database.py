import sqlite3

DB_NAME = "breweries.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS breweries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            brewery_type TEXT,
            city TEXT,
            state TEXT,
            country TEXT,
            website TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_item(data):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO breweries (name, brewery_type, city, state, country, website)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["name"],
        data["brewery_type"],
        data["city"],
        data["state"],
        data["country"],
        data["website"]
    ))

    conn.commit()
    conn.close()


def count_items():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM breweries")
    count = cur.fetchone()[0]

    conn.close()
    return count
