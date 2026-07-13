"""Stratul de persistență pentru lead-uri: SQLite ca sursă principală de adevăr.

Un lead trimis din formular este salvat aici. Modulul expune funcții simple
pentru inserare și listare (sortabilă după dată), folosite atât de aplicația
web cât și de exportul Excel.
"""

import sqlite3
from datetime import datetime
from pathlib import Path

# Baza de date locală, alături de acest fișier.
DB_PATH = Path(__file__).with_name("leads.db")


def get_connection():
    """Returnează o conexiune SQLite cu rânduri accesibile după nume de coloană."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Creează tabela `leads` dacă nu există deja."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS leads (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                name       TEXT NOT NULL,
                email      TEXT NOT NULL,
                phone      TEXT,
                message    TEXT,
                created_at TEXT NOT NULL
            )
            """
        )


def add_lead(name, email, phone, message):
    """Inserează un lead nou și returnează dict-ul complet (inclusiv id + dată)."""
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO leads (name, email, phone, message, created_at) "
            "VALUES (?, ?, ?, ?, ?)",
            (name, email, phone, message, created_at),
        )
        lead_id = cursor.lastrowid
    return {
        "id": lead_id,
        "name": name,
        "email": email,
        "phone": phone,
        "message": message,
        "created_at": created_at,
    }


def get_leads(sort="desc"):
    """Returnează toate lead-urile sortate după dată (`desc` = cele mai noi întâi)."""
    order = "DESC" if sort.lower() == "desc" else "ASC"
    with get_connection() as conn:
        rows = conn.execute(
            f"SELECT * FROM leads ORDER BY datetime(created_at) {order}, id {order}"
        ).fetchall()
    return [dict(row) for row in rows]


def count_leads():
    """Numărul total de lead-uri capturate."""
    with get_connection() as conn:
        return conn.execute("SELECT COUNT(*) FROM leads").fetchone()[0]
