"""Export automat al lead-urilor într-un fișier Excel local (`leads.xlsx`).

La fiecare lead nou, aplicația apelează `append_lead` care adaugă un rând în
registrul Excel (creându-l cu antet dacă nu există). Astfel, pe lângă baza de
date SQLite, echipa de vânzări are și un fișier Excel deschizabil direct.
"""

from pathlib import Path

from openpyxl import Workbook, load_workbook

# Fișierul Excel local, alături de acest modul.
XLSX_PATH = Path(__file__).with_name("leads.xlsx")

HEADERS = ["ID", "Nume", "Email", "Telefon", "Mesaj", "Data captării"]


def _create_workbook():
    """Creează un registru nou cu antetul coloanelor."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Lead-uri"
    ws.append(HEADERS)
    return wb


def append_lead(lead):
    """Adaugă un lead ca rând nou în `leads.xlsx` (creează fișierul dacă lipsește)."""
    if XLSX_PATH.exists():
        wb = load_workbook(XLSX_PATH)
        ws = wb.active
    else:
        wb = _create_workbook()
        ws = wb.active

    ws.append(
        [
            lead["id"],
            lead["name"],
            lead["email"],
            lead["phone"],
            lead["message"],
            lead["created_at"],
        ]
    )
    wb.save(XLSX_PATH)
    return XLSX_PATH


def rebuild_from_leads(leads):
    """Reconstruiește complet fișierul Excel dintr-o listă de lead-uri.

    Utilă pentru sincronizare/reparare dacă fișierul Excel a fost șters, dar
    baza de date SQLite încă are datele.
    """
    wb = _create_workbook()
    ws = wb.active
    for lead in leads:
        ws.append(
            [
                lead["id"],
                lead["name"],
                lead["email"],
                lead["phone"],
                lead["message"],
                lead["created_at"],
            ]
        )
    wb.save(XLSX_PATH)
    return XLSX_PATH
