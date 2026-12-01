
import sqlite3
import json
from datetime import datetime

DB_NAME = "receipts.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS receipts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            merchant_name TEXT,
            date TEXT,
            total_amount REAL,
            extracted_json TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_receipt(filename, receipt_data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO receipts
        (filename, merchant_name, date, total_amount,
         extracted_json, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        filename,
        receipt_data.get("merchant_name"),
        receipt_data.get("date"),
        receipt_data.get("total_amount"),
        json.dumps(receipt_data),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def get_all_receipts():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM receipts ORDER BY id DESC")
    receipts = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return receipts
