"""Configurare servicii salon + utilitare pentru ore și suprapuneri.

Salon fictiv de demonstrație („Salon Serena"). Datele de aici sunt statice
și nu reprezintă un salon real.
"""

# Programul de lucru al salonului (o singură cabină / un singur specialist,
# deci două programări nu se pot suprapune ca interval orar).
WORK_START = "09:00"
WORK_END = "19:00"

# Lista de servicii oferite. `duration` este în minute și determină
# intervalul ocupat de o programare (folosit la validarea suprapunerilor).
SERVICES = [
    {"id": "tuns_dama", "name": "Tunsoare damă", "duration": 45, "price": 80},
    {"id": "tuns_barbati", "name": "Tunsoare bărbați", "duration": 30, "price": 50},
    {"id": "vopsit", "name": "Vopsit păr", "duration": 90, "price": 180},
    {"id": "coafat", "name": "Coafat / styling", "duration": 60, "price": 100},
    {"id": "manichiura", "name": "Manichiură", "duration": 45, "price": 70},
    {"id": "pedichiura", "name": "Pedichiură", "duration": 60, "price": 90},
    {"id": "facial", "name": "Tratament facial", "duration": 60, "price": 120},
]

# Denumiri românești pentru formatarea datelor fără dependență de `locale`.
_ZILE = ["luni", "marți", "miercuri", "joi", "vineri", "sâmbătă", "duminică"]
_LUNI = [
    "ianuarie", "februarie", "martie", "aprilie", "mai", "iunie",
    "iulie", "august", "septembrie", "octombrie", "noiembrie", "decembrie",
]


def get_service(service_id):
    """Returnează dicționarul serviciului după id sau None."""
    for service in SERVICES:
        if service["id"] == service_id:
            return service
    return None


def to_minutes(hhmm):
    """Convertește 'HH:MM' în minute de la miezul nopții."""
    hours, minutes = hhmm.split(":")
    return int(hours) * 60 + int(minutes)


def to_hhmm(minutes):
    """Convertește minute de la miezul nopții în 'HH:MM'."""
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def intervals_overlap(start_a, dur_a, start_b, dur_b):
    """True dacă intervalele [start, start+durată) se suprapun.

    Argumentele start sunt în minute de la miezul nopții.
    """
    end_a = start_a + dur_a
    end_b = start_b + dur_b
    return start_a < end_b and start_b < end_a


def format_date_ro(iso_date):
    """Formatează 'YYYY-MM-DD' ca 'luni, 13 iulie 2026'."""
    from datetime import date

    y, m, d = (int(x) for x in iso_date.split("-"))
    dt = date(y, m, d)
    return f"{_ZILE[dt.weekday()]}, {d} {_LUNI[m - 1]} {y}"
