import sqlite3
import os
from utils.logger import setup_logger

logger = setup_logger()

DB_PATH = "data/news.db"


def get_connection():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            link TEXT UNIQUE,
            source TEXT,
            platform TEXT,
            image TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_news_link ON news(link)
    """)

    #Migraciones (ALTER TABLE)
    columns = [
        ("source", "TEXT"),
        ("platform", "TEXT"),
        ("image", "TEXT")
    ]

    for col_name, col_type in columns:
        try:
            cursor.execute(f"ALTER TABLE news ADD COLUMN {col_name} {col_type}")
            logger.info(f"Columna agregada: {col_name}")
        except Exception:
            # ya existe → ignorar
            pass

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS keywords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT UNIQUE
        )
    """)

    conn.commit()
    conn.close()


def is_news_saved(link):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM news WHERE link = ?", (link,))
    result = cursor.fetchone()

    conn.close()
    return result is not None


def save_news(news):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # cursor.execute(
        #     "INSERT INTO news (title, link) VALUES (?, ?)",
        #     (title, link)
        # )
        cursor.execute("""
            INSERT INTO news (title, link, source, platform, image)
            VALUES (?, ?, ?, ?, ?)
            """, (
            news["title"],
            news["link"],
            news["source"],
            news["platform"],
            news["image"]
        ))
        conn.commit()
    except sqlite3.IntegrityError:
        pass  # ya existe

    conn.close()

def get_keywords():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT keyword FROM keywords")
    rows = cursor.fetchall()

    conn.close()
    return [r[0] for r in rows]


def add_keyword(keyword):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO keywords (keyword) VALUES (?)",
            (keyword.lower(),)
        )
        logger.info(f"Keyword agregada: {keyword}")
        conn.commit()
        return True
    except Exception as e:
        logger.error(f"Error al agregar keyword: {e}")
        return False
    finally:
        conn.close()


def remove_keyword(keyword):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM keywords WHERE keyword = ?",
        (keyword.lower(),)
    )
    conn.commit()

    deleted = cursor.rowcount > 0
    conn.close()

    return deleted