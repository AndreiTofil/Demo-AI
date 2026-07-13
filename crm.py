"""CRM simplu bazat pe SQLite — stochează submisiile din formularul de contact.

Fiecare trimitere din formularul landing page-ului este salvată automat aici,
într-un fișier SQLite local (``crm.db``). Modulul expune funcții mici și clare:
inițializarea bazei, salvarea unei submisii și listarea tuturor submisiilor
pentru mini-dashboard-ul de admin.
"""

import os
import sqlite3
from datetime import datetime

# Calea către baza de date SQLite (lângă acest fișier, indiferent de cwd).
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crm.db")

# Serviciile pe care le poate alege un vizitator în formular. Sunt afișate și
# în landing page (secțiunea „Servicii") — o singură sursă de adevăr.
SERVICES = [
    "Consultanță IT",
    "Dezvoltare software",
    "Design & Branding",
    "Marketing digital",
    "Mentenanță & Suport",
    "Altceva",
]


def _connect():
    """Deschide o conexiune SQLite cu rânduri accesibile după nume de coloană."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Creează tabela ``submissions`` dacă nu există deja."""
    with _connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS submissions (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                name       TEXT NOT NULL,
                email      TEXT NOT NULL,
                phone      TEXT,
                service    TEXT,
                message    TEXT,
                created_at TEXT NOT NULL
            )
            """
        )


def save_submission(name, email, phone="", service="", message=""):
    """Salvează o submisie și returnează id-ul rândului creat.

    Câmpurile sunt curățate de spații; ``name`` și ``email`` sunt obligatorii
    (validarea de prezență se face în stratul de rute).
    """
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with _connect() as conn:
        cursor = conn.execute(
            """
            INSERT INTO submissions (name, email, phone, service, message, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                name.strip(),
                email.strip(),
                phone.strip(),
                service.strip(),
                message.strip(),
                created_at,
            ),
        )
        return cursor.lastrowid


def list_submissions():
    """Returnează toate submisiile, cele mai recente primele (listă de dict-uri)."""
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM submissions ORDER BY id DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def count_submissions():
    """Returnează numărul total de submisii înregistrate."""
    with _connect() as conn:
        (total,) = conn.execute("SELECT COUNT(*) FROM submissions").fetchone()
    return total
