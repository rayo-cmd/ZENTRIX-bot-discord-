import sqlite3

DB_NAME = "zyther.db"


def connect():
    return sqlite3.connect(DB_NAME)


def initialize():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                xp INTEGER DEFAULT 0
            )
        """)


def get_xp(user_id):
    with connect() as db:
        result = db.execute(
            "SELECT xp FROM users WHERE user_id = ?",
            (user_id,)
        ).fetchone()

        return result[0] if result else 0


def add_xp(user_id, amount):
    with connect() as db:
        db.execute("""
            INSERT INTO users (user_id, xp)
            VALUES (?, ?)
            ON CONFLICT(user_id)
            DO UPDATE SET xp = xp + ?
        """, (user_id, amount, amount))


def get_level(user_id):
    xp = get_xp(user_id)
    return (xp // 100) + 1
