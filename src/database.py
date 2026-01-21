import sqlite3
from datetime import datetime

DB_PATH = "data/app.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Historique émotions
    cur.execute("""
    CREATE TABLE IF NOT EXISTS emotion_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        ts TEXT NOT NULL,
        emotion TEXT NOT NULL,
        score REAL NOT NULL,
        message TEXT NOT NULL
    )
    """)

    # Mémoire conversation
    cur.execute("""
    CREATE TABLE IF NOT EXISTS chat_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        ts TEXT NOT NULL,
        role TEXT NOT NULL,
        content TEXT NOT NULL
    )
    """)

    # État dernier email (anti-spam)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS email_state (
        user_id TEXT PRIMARY KEY,
        last_sent_ts TEXT
    )
    """)

    conn.commit()
    conn.close()


# ---------- LOGS EMOTIONS ----------

def add_log(user_id: str, emotion: str, score: float, message: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO emotion_logs (user_id, ts, emotion, score, message) VALUES (?, ?, ?, ?, ?)",
        (user_id, datetime.now().isoformat(timespec="seconds"), emotion, score, message)
    )
    conn.commit()
    conn.close()


def get_logs(user_id: str, limit: int = 30):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "SELECT ts, emotion, score, message FROM emotion_logs WHERE user_id=? ORDER BY id DESC LIMIT ?",
        (user_id, limit)
    )
    rows = cur.fetchall()
    conn.close()
    return rows


# ---------- MEMOIRE CONVERSATION ----------

def add_chat_message(user_id: str, role: str, content: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO chat_history (user_id, ts, role, content) VALUES (?, ?, ?, ?)",
        (user_id, datetime.now().isoformat(timespec="seconds"), role, content)
    )
    conn.commit()
    conn.close()


def get_recent_chat(user_id: str, limit: int = 8):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "SELECT role, content FROM chat_history WHERE user_id=? ORDER BY id DESC LIMIT ?",
        (user_id, limit)
    )
    rows = cur.fetchall()
    conn.close()
    return list(reversed(rows))


def clear_chat(user_id: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM chat_history WHERE user_id=?", (user_id,))
    conn.commit()
    conn.close()


# ---------- EMAIL STATE ----------

def get_last_email_ts(user_id: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT last_sent_ts FROM email_state WHERE user_id=?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None


def set_last_email_ts(user_id: str, ts: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO email_state (user_id, last_sent_ts)
    VALUES (?, ?)
    ON CONFLICT(user_id) DO UPDATE SET last_sent_ts=excluded.last_sent_ts
    """, (user_id, ts))
    conn.commit()
    conn.close()
