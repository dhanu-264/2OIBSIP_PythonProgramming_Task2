import sqlite3
from datetime import datetime

DB_NAME = "bmi_data.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            weight REAL,
            height REAL,
            bmi REAL,
            category TEXT,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_record(name, weight, height, bmi, category):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO bmi_records (name, weight, height, bmi, category, date)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, weight, height, bmi, category,
          datetime.now().strftime("%Y-%m-%d %H:%M")))

    conn.commit()
    conn.close()


def fetch_records():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT name, bmi, category, date FROM bmi_records ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows
