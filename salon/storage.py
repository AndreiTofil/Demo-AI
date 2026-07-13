"""Persistență simplă a programărilor într-un fișier JSON.

Nu folosim o bază de date pentru a păstra demo-ul ușor de rulat. Fișierul
`bookings.json` este ignorat de git (date de test generate local).
"""

import json
import os
import threading
import uuid

from services import get_service, to_minutes, intervals_overlap

DATA_FILE = os.path.join(os.path.dirname(__file__), "bookings.json")

# Un singur specialist => serializăm scrierile ca să evităm două programări
# suprapuse create „în același timp".
_lock = threading.Lock()


def _load():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def _save(bookings):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(bookings, f, ensure_ascii=False, indent=2)


def all_bookings():
    """Toate programările, ordonate cronologic (dată + oră)."""
    with _lock:
        bookings = _load()
    return sorted(bookings, key=lambda b: (b["date"], b["time"]))


def find_conflict(bookings, date, time, duration, ignore_id=None):
    """Găsește prima programare care se suprapune, sau None."""
    start = to_minutes(time)
    for other in bookings:
        if other["id"] == ignore_id or other["date"] != date:
            continue
        if intervals_overlap(start, duration, to_minutes(other["time"]),
                             other["duration"]):
            return other
    return None


def add_booking(name, service_id, date, time):
    """Adaugă o programare, verificând suprapunerea atomic (sub lock).

    Returnează (booking, None) la succes sau (None, conflict) dacă intervalul
    se suprapune cu o programare existentă.
    """
    service = get_service(service_id)
    duration = service["duration"]
    with _lock:
        bookings = _load()
        conflict = find_conflict(bookings, date, time, duration)
        if conflict:
            return None, conflict
        booking = {
            "id": uuid.uuid4().hex[:8],
            "name": name,
            "service_id": service_id,
            "service_name": service["name"],
            "duration": duration,
            "price": service["price"],
            "date": date,
            "time": time,
        }
        bookings.append(booking)
        _save(bookings)
        return booking, None


def delete_booking(booking_id):
    """Șterge o programare după id. Returnează True dacă a existat."""
    with _lock:
        bookings = _load()
        remaining = [b for b in bookings if b["id"] != booking_id]
        if len(remaining) == len(bookings):
            return False
        _save(remaining)
        return True
