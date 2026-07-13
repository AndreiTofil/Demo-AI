"""Persistarea lead-urilor colectate din chat.

Când chatbot-ul nu găsește un răspuns în FAQ, colectează numele și emailul
vizitatorului. Le salvăm într-un fișier JSON local (`leads.json`), simplu,
fără bază de date — suficient pentru follow-up manual.
"""

import json
import re
from datetime import datetime
from pathlib import Path

LEADS_FILE = Path(__file__).with_name("leads.json")

# Validare simplă de email (nu exhaustivă, dar prinde greșelile evidente).
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_valid_email(email):
    """True dacă emailul are o formă plauzibilă."""
    return bool(_EMAIL_RE.match((email or "").strip()))


def _load():
    """Citește lead-urile existente; listă goală dacă fișierul lipsește."""
    if not LEADS_FILE.exists():
        return []
    try:
        with LEADS_FILE.open(encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_lead(name, email, question=""):
    """Salvează un lead nou și îl întoarce ca dict.

    Ridică ValueError dacă numele lipsește sau emailul e invalid.
    """
    name = (name or "").strip()
    email = (email or "").strip()

    if not name:
        raise ValueError("Numele este obligatoriu.")
    if not is_valid_email(email):
        raise ValueError("Emailul nu pare valid.")

    lead = {
        "name": name,
        "email": email,
        "question": (question or "").strip(),
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }

    leads = _load()
    leads.append(lead)
    with LEADS_FILE.open("w", encoding="utf-8") as f:
        json.dump(leads, f, ensure_ascii=False, indent=2)

    return lead
